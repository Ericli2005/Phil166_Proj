"""Run the December flagship experiment; preserve paid requests across recoverable failures."""
import argparse
import hashlib
import json
import re
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from debate import __main__ as debate

MODELS = {"astra": "openai/gpt-6.2-astra", "fable": "anthropic/claude-fable-5-2"}
local = threading.local()
provider_generate = debate.generate
providers_ready = threading.Event()

def signature(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True).encode()).hexdigest()

def request(**kwargs):
    usage = kwargs.pop("usage")
    key = signature(kwargs)
    message = json.loads(kwargs["message"])
    turn = signature([kwargs["system"], message["claim_and_reasoning"], message["arguments"]])
    local.turn = turn
    cached = local.cache.get(key)
    if cached is None:
        for attempt in range(5):
            reported = []
            try:
                reply = provider_generate(**kwargs, usage=reported)
                break
            except (RuntimeError, ValueError) as error:
                code = getattr(error.__cause__, "code", None)
                if code in (400, 401, 403, 404, 402) or "finish reason" in str(error) or attempt == 4:
                    if code:
                        try:
                            detail = json.loads(error.__cause__.read()).get("error", {})
                            reason = re.sub(r"(sk-|Bearer )[A-Za-z0-9_\-]+", "[redacted]", str(detail.get("message", "")))
                            print(f"Provider diagnostic: {detail.get('type')} {reason[:350]}", flush=True)
                        except (ValueError, TypeError):
                            pass
                    raise
                time.sleep(min(45, 3 * 2**attempt))
        cached = {"key": key, "turn": turn, "reply": reply, "usage": reported}
        with local.journal.open("a", encoding="utf-8") as out:
            print(json.dumps(cached, ensure_ascii=False), file=out, flush=True)
        local.cache[key] = cached
    usage.extend(cached["usage"])
    providers_ready.set()
    return cached["reply"]

def run_topic(topic):
    parent = None
    for iteration in (1, 2, 3):
        folder = WORK / topic.stem
        folder.mkdir(exist_ok=True, parents=True)
        marker = folder / f"iteration-{iteration}.txt"
        if marker.is_file():
            parent = ROOT / marker.read_text().strip()
            assert parent.is_file()
            if iteration == 1:
                providers_ready.set()
            continue
        local.journal = folder / f"requests-{iteration}.jsonl"
        local.cache = {}
        if local.journal.is_file():
            for line in local.journal.read_text(encoding="utf-8").splitlines():
                entry = json.loads(line)
                if "discard" in entry:
                    local.cache = {k:v for k,v in local.cache.items() if v["turn"] != entry["discard"]}
                else:
                    local.cache[entry["key"]] = entry
        args = argparse.Namespace(live=True, from_run=parent, topic=topic, format="moderated",
                                  model=MODEL, rounds=5, max_words=300,
                                  advocate_words=None, critic_words=None, judge_words=None,
                                  max_output_tokens=4096, effort="medium")
        for attempt in range(3):
            try:
                parent = debate.run(args, iteration)
                break
            except ValueError as error:
                if "failed in round" not in str(error) or attempt == 2:
                    raise
                with local.journal.open("a", encoding="utf-8") as out:
                    print(json.dumps({"discard": local.turn}), file=out)
                local.cache = {k:v for k,v in local.cache.items() if v["turn"] != local.turn}
        marker.write_text(parent.relative_to(ROOT).as_posix(), encoding="utf-8")
        print(f"{topic.stem} iteration {iteration} complete", flush=True)
    return topic.stem

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("arm", choices=MODELS.keys())
    parser.add_argument("--topic")
    opts = parser.parse_args()
    arm = opts.arm
    MODEL = MODELS[arm]
    WORK = Path(__file__).resolve().parent / arm
    debate.generate = request
    topics = sorted((ROOT / "topics").glob("*.json"))
    if opts.topic:
        topics = [t for t in topics if t.stem == opts.topic]
        if not topics:
            parser.error("Unknown topic")
    first = next((t for t in topics if t.stem == "ai_belief"), topics[0])
    with ThreadPoolExecutor(max_workers=10) as pool:
        pilot = pool.submit(run_topic, first)
        while not providers_ready.wait(1):
            if pilot.done():
                pilot.result()
        futures = {pilot: first}
        futures.update({pool.submit(run_topic,t):t for t in topics if t != first})
        failures = []
        for future in as_completed(futures):
            try:
                future.result()
            except Exception as error:
                failures.append(futures[future].stem)
                print(f"Unfinished {futures[future].stem}: {error}", flush=True)
        sys.exit(bool(failures))
