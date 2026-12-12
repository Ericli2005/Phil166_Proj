"""Local web demo: type a claim, pick a model and structure, watch the debate stream.

Run from the repository root with `python -m debate.web`, then open http://127.0.0.1:8000.
Uses only the standard library and the same runner as the command line.
"""
import argparse
import json
import os
import re
import threading
from argparse import Namespace
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from .__main__ import FORMATS, ROOT, WORD_LIMIT, read_json, run, slug
from .api import KEY_NAMES, load_keys

PAGE = Path(__file__).with_name("web.html")
DEFAULT_MODEL = "openai/gpt-4o-mini"
MAX_ROUNDS = 5
MAX_ITERATIONS = 5
# Only these formats end in a proposition that can seed the next debate.
ITERABLE = ("moderated", "premise-conclusion")
MODELS = [
    {"id": "openai/gpt-4o-mini", "label": "GPT-4o mini", "provider": "openai"},
    {"id": "openai/gpt-6.2-astra", "label": "GPT-6.2 Astra", "provider": "openai"},
    {"id": "anthropic/claude-haiku-5-5", "label": "Claude Haiku 5.5", "provider": "anthropic"},
    {"id": "anthropic/claude-sonnet-5-5", "label": "Claude Sonnet 5.5", "provider": "anthropic"},
    {"id": "anthropic/claude-opus-5-5", "label": "Claude Opus 5.5", "provider": "anthropic"},
    {"id": "anthropic/claude-fable-5-2", "label": "Claude Fable 5.2", "provider": "anthropic"},
]
STRUCTURES = {
    "sequential": "The advocate argues, the critic replies to that case, and the judge revises the claim each round.",
    "independent": "The advocate and critic argue without seeing each other; the judge revises the claim each round.",
    "final-summary": "Advocate and critic alternate with the full dialogue visible; the judge summarizes once at the end.",
    "moderated": "Like final-summary, but the judge may steer between exchanges and closes with a one-sentence answer.",
    "premise-conclusion": "Both speakers give numbered premises and a conclusion. The judge may intervene in prose and closes with an argument of its own.",
}
# Serialize live runs so a double click cannot start two paid debates at once.
RUN_LOCK = threading.Lock()


def presets():
    items = []
    for path in sorted((ROOT / "topics").glob("*.json")):
        try:
            topic = read_json(path)
        except (OSError, ValueError):
            continue
        if isinstance(topic.get("claim"), str):
            items.append({"name": path.stem, "claim": topic["claim"],
                          "question": topic.get("question", ""), "context": topic.get("context", "")})
    return items


def options():
    load_keys(ROOT / ".env")
    keys = {provider: bool(os.environ.get(name)) for provider, name in KEY_NAMES.items()}
    return {"models": MODELS, "default_model": DEFAULT_MODEL, "keys": keys, "presets": presets(), "max_rounds": MAX_ROUNDS,
            "max_iterations": MAX_ITERATIONS, "iterable": list(ITERABLE),
            "default_words": WORD_LIMIT,
            "structures": [{"id": name, "description": STRUCTURES.get(name, "")} for name in FORMATS]}


def build_args(body, on_turn):
    claim = str(body.get("claim", "")).strip()
    if not claim:
        raise ValueError("Enter a claim to debate.")
    if len(claim) > 2000 or len(str(body.get("context", ""))) > 4000:
        raise ValueError("Keep the claim under 2,000 characters and the context under 4,000.")
    structure = body.get("format")
    if structure not in FORMATS:
        raise ValueError("Choose a debate structure.")
    model = body.get("model", DEFAULT_MODEL)
    if not re.fullmatch(r"(openai|anthropic)/[^/\s]+", str(model)):
        raise ValueError("Choose a model.")
    try:
        rounds = int(body.get("rounds", 2))
        iterations = int(body.get("iterations", 1))
        words = int(body.get("words", WORD_LIMIT))
    except (TypeError, ValueError):
        raise ValueError("Rounds and word limit must be whole numbers.") from None
    if not 1 <= rounds <= MAX_ROUNDS:
        raise ValueError(f"Choose between 1 and {MAX_ROUNDS} rounds.")
    if not 1 <= iterations <= MAX_ITERATIONS:
        raise ValueError(f"Choose between 1 and {MAX_ITERATIONS} iterations.")
    if iterations > 1 and structure not in ITERABLE:
        raise ValueError("Multiple iterations need the moderated or premise-conclusion structure.")
    if not 30 <= words <= 600:
        raise ValueError("Choose a word limit between 30 and 600.")
    topic = {"claim": claim, "context": str(body.get("context", "")).strip()}
    question = str(body.get("question", "")).strip()
    if question:
        topic["question"] = question
    return Namespace(
        format=structure, topic=None, from_run=None, rounds=rounds, iterations=iterations,
        max_words=words,
        advocate_words=None, critic_words=None, judge_words=None, live=True,
        model=model, max_output_tokens=None, effort=None,
        topic_data=topic, topic_name="web-" + slug(" ".join(claim.split()[:6])), on_turn=on_turn)


class Handler(BaseHTTPRequestHandler):
    server_version = "DebateDemo/1.0"

    def log_message(self, fmt, *args):
        if not self.path.startswith("/api/options"):
            super().log_message(fmt, *args)

    def send_json(self, status, data):
        body = json.dumps(data).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_HEAD(self):
        # Browsers and tools probe with HEAD; answer like GET without a body.
        self.send_response(200 if self.path in ("/", "/index.html") else 404)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers()

    def do_GET(self):
        if self.path in ("/", "/index.html"):
            body = PAGE.read_bytes()
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
        elif self.path == "/favicon.ico":
            self.send_response(204)
            self.end_headers()
        elif self.path == "/api/options":
            self.send_json(200, options())
        else:
            self.send_json(404, {"error": "Not found"})

    def do_POST(self):
        if self.path != "/api/debate":
            return self.send_json(404, {"error": "Not found"})
        try:
            length = int(self.headers.get("Content-Length", 0))
            body = json.loads(self.rfile.read(min(length, 20000)) or b"{}")
        except ValueError:
            return self.send_json(400, {"error": "Malformed request."})

        def emit(event):
            # A closed browser tab raises here, which stops the run before more paid calls.
            self.wfile.write((json.dumps(event, ensure_ascii=False) + "\n").encode())
            self.wfile.flush()

        current = {"iteration": 1}

        def on_turn(number, turn):
            emit({"type": "turn", "iteration": current["iteration"], "round": number,
                  "role": turn["role"], "output": turn["output"], "words": len(turn["output"].split()),
                  "attempts": len(turn.get("usage_by_attempt", [])) or 1})

        try:
            args = build_args(body, on_turn)
        except ValueError as error:
            return self.send_json(400, {"error": str(error)})
        if not RUN_LOCK.acquire(blocking=False):
            return self.send_json(409, {"error": "A debate is already running. Wait for it to finish."})
        try:
            self.send_response(200)
            self.send_header("Content-Type", "application/x-ndjson; charset=utf-8")
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            emit({"type": "start", "mode": "live", "format": args.format,
                  "model": args.model, "rounds": args.rounds,
                  "iterations": args.iterations})
            try:
                claim = args.topic_data["claim"]
                chain = []
                # Same chaining as the CLI: each iteration debates the previous judge's
                # proposition with fresh dialogue and the original question and context.
                for iteration in range(1, args.iterations + 1):
                    current["iteration"] = iteration
                    emit({"type": "iteration", "iteration": iteration, "claim": claim})
                    path = run(args, iteration)
                    args.from_run = path
                    record = read_json(path)
                    claim = record.get("revised_proposition")
                    chain.append(str(path.relative_to(ROOT)))
                    emit({"type": "iteration_done", "iteration": iteration,
                          "transcript": chain[-1], "revised_proposition": claim,
                          "final_summary": record.get("final_summary"),
                          "final_revision": record.get("final_revision")})
                emit({"type": "done", "transcripts": chain})
            except (BrokenPipeError, ConnectionResetError):
                self.log_message("Browser disconnected; debate stopped.")
            except (ValueError, RuntimeError, OSError, KeyError, IndexError) as error:
                try:
                    emit({"type": "error", "message": str(error)})
                except OSError:
                    pass
        finally:
            RUN_LOCK.release()


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--port", type=int, default=8000)
    args = parser.parse_args()
    # Bind to this machine only: the page can spend the keys in .env.
    server = ThreadingHTTPServer(("127.0.0.1", args.port), Handler)
    print(f"Debate demo running at http://127.0.0.1:{args.port}  (Ctrl+C to stop)", flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
