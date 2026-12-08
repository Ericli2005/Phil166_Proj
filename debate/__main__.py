import argparse
import json
import os
import re
from pathlib import Path
from datetime import datetime, timezone

from .api import KEY_NAMES, generate, load_keys
from .formats import final_summary, independent, moderated, premise_conclusion, sequential
from .render import render

ROOT = Path(__file__).resolve().parents[1]
FORMATS = {"sequential": sequential.run_round, "independent": independent.run_round,
           "final-summary": final_summary.run_exchange, "moderated": moderated.run_exchange,
           "premise-conclusion": premise_conclusion.run_round}
WORD_LIMIT = 300


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def topic_question(topic):
    question = topic.get("question")
    if question is None:
        claim = topic["claim"].strip()
        return claim if claim.endswith("?") else f"Is the following claim true? {claim}"
    if not isinstance(question, str) or not question.strip():
        raise ValueError("The topic question must be nonempty text.")
    return question.strip()


def original_run_question(path, record):
    # Older child records stored only the revised claim and a link to the parent.
    seen = set()
    while "original_question" not in record and record.get("source_run"):
        path = path.resolve()
        if path in seen:
            raise ValueError("Cycle in the run's parent history.")
        seen.add(path)
        path = path.parent / record["source_run"]
        record = read_json(path)
    if "original_question" in record:
        return record["original_question"]
    return topic_question(record["topic"])


def slug(value):
    return re.sub(r"[^a-zA-Z0-9._-]+", "-", value).strip(".-")[:48].rstrip(".") or "topic"


def transcript_stem(started, topic_name, record):
    limits = record["word_limits"]
    models = list(dict.fromkeys(p["model"] for p in record["profiles"].values()))
    # Full topic text and per-role provider/model mappings live in the JSON.
    return (f"{started:%Y-%m-%d_%H-%M-%SZ}_{slug(topic_name)}_{record['format']}_"
            f"{record['mode']}_{slug('+'.join(models))}_r{len(record['rounds'])}_"
            f"i{record['iteration']:02d}_a{limits['advocate']}_c{limits['critic']}_j{limits['judge']}")


def judge_format_error(role, reply):
    if role not in ("judge_feedback", "judge_proposition"):
        return
    if role == "judge_feedback" and reply == "PASS":
        return
    # Ask for plain punctuation so sentence boundaries can be checked locally.
    sentence = re.fullmatch(r"[^.!?\r\n]+[.]", reply)
    if role == "judge_feedback":
        if not (sentence and len(reply.split()) <= 35
                and re.match(r"^(Advocate|Critic|Both), ", reply)):
            return ("Edit your draft to exactly PASS or one plain-text instruction. Aim for "
                    "15 words. Start with Advocate, Critic, or Both, followed by a comma "
                    "and an imperative. Use just one period, at the very end.")
    elif not sentence:
        return "Answer original_question directly in one declarative sentence ending with a period. Spell out abbreviations and omit headings and explanations."


def run(args, iteration=1):
    started = datetime.now(timezone.utc)
    if args.live:
        load_keys(ROOT / ".env")
    if args.from_run:
        previous = read_json(args.from_run)
        if not previous.get("revised_proposition"):
            raise ValueError("The selected run has no recorded revised proposition.")
        topic = {**previous["topic"], "claim": previous["revised_proposition"]}
        original_question = original_run_question(args.from_run, previous)
        topic_name = previous.get("topic_name") or previous["topic"]["claim"]
        iteration = previous.get("iteration", iteration - 1) + 1
    elif getattr(args, "topic_data", None):
        # Callers such as the web demo supply a topic without a file.
        topic = args.topic_data
        topic_name = args.topic_name
    else:
        topic = read_json(args.topic)
        topic_name = args.topic.stem
    claim = topic["claim"]
    context = topic.get("context", "")
    if not isinstance(claim, str) or not claim.strip() or not isinstance(context, str):
        raise ValueError("Topic requires a nonempty claim and optional text context.")
    if not args.from_run:
        original_question = topic_question(topic)
    profiles = {}
    limits = {role: getattr(args, role + "_words") or args.max_words
              for role in ("advocate", "critic", "judge")}
    structured = args.format == "premise-conclusion"
    if structured and min(limits.values()) < 4:
        raise ValueError("Premise-conclusion turns need at least four words, counting both labels.")
    summarize_at_end = args.format in ("final-summary", "moderated") or structured
    roles = ["advocate", "critic", "judge"]
    if args.format == "moderated" or structured:
        roles.append("judge_feedback")
    if args.format == "moderated":
        roles.append("judge_proposition")
    for role in roles:
        folder = ROOT / "debaters" / ("judge" if role.startswith("judge_") else role)
        config = read_json(folder / "config.json")
        model = config["model"]
        provider = config.get("provider", "openai")
        if args.model:
            provider, model = args.model.split("/", 1)
        if provider not in KEY_NAMES:
            raise ValueError(f"Choose openai or anthropic as provider for {role}.")
        filename = "summary.md" if summarize_at_end and role == "judge" else "system.md"
        if role == "judge_feedback":
            filename = "feedback.md"
        if role == "judge_proposition":
            filename = "proposition.md"
        structured_argument = structured and role in ("advocate", "critic", "judge")
        if structured_argument:
            filename = "premise-conclusion.md"
        prompt = (folder / filename).read_text(encoding="utf-8").strip()
        if structured_argument:
            guide = ROOT / "debaters" / "argument-form.md"
            prompt += "\n\n" + guide.read_text(encoding="utf-8").strip()
        if not isinstance(model, str) or not model.strip() or not prompt:
            raise ValueError(f"Check the model and system prompt for {role}.")
        if args.format == "moderated" and role in ("advocate", "critic"):
            prompt += ("\nTake the judge's feedback seriously. On your next turn, answer any "
                       "question or repetition flag addressed to you or both speakers. If the "
                       "judge misread you, explain where. Engage your opponent's actual criterion "
                       "and say what you concede or why their inference fails.")
        prompt += f"\nUse at most {limits[role.split('_')[0]]} words in your response."
        profiles[role] = {"provider": provider, "model": model, "system": prompt}
        if args.max_output_tokens:
            profiles[role]["max_output_tokens"] = args.max_output_tokens
        if args.effort:
            profiles[role]["effort"] = args.effort

    record = {"format": args.format, "mode": "live" if args.live else "mock",
              "started_at": started.isoformat(), "iteration": iteration, "word_limits": limits,
              "original_question": original_question, "topic_name": topic_name,
              "topic": topic, "profiles": profiles, "rounds": []}
    history = []
    topic_folder = slug(topic_name)
    if Path(topic_folder).is_reserved():
        topic_folder = "_" + topic_folder
    directory = ROOT / "runs" / topic_folder / started.date().isoformat()
    if args.from_run:
        parent = args.from_run.resolve()
        if parent.drive == directory.drive:
            parent = Path(os.path.relpath(parent, directory))
        record["source_run"] = parent.as_posix()
    for number in range(1, args.rounds + 1):
        turns = []

        def ask(role, **arguments):
            payload = {"claim_and_reasoning": claim, "context": context, "arguments": arguments}
            if role in ("judge", "judge_proposition"):
                payload["original_question"] = original_question
            message = json.dumps(payload, ensure_ascii=False)
            limit = limits[role.split("_")[0]]
            needs_argument = structured and role in ("advocate", "critic", "judge")
            usage = []
            for attempt in range(4):
                if args.live:
                    reply = generate(**profiles[role], message=message, usage=usage)
                elif role == "judge_feedback":
                    reply = "PASS"
                elif role == "judge_proposition":
                    reply = "Mock."
                elif structured:
                    reply = f"1. Mock-{role}-premise-{number}.\nC. Mock-{role}-conclusion-{number}."
                else:
                    reply = f"[Mock-{role}-{number}]"
                if needs_argument:
                    error = premise_conclusion.argument_error(reply)
                else:
                    error = judge_format_error(role, reply)
                word_count = len(reply.split())
                if word_count > limit:
                    target = max(4 if needs_argument else 1, limit // 2)
                    error = (f"Your draft contains {word_count} words. Rewrite it in at most "
                             f"{target} words. Keep only the central inference "
                             "and the required response format.")
                if not error:
                    break
                if attempt == 3:
                    raise ValueError(f"{role} failed in round {number}: {error}")
                correction = (f"{error} Replace your unpublished draft with a standalone turn. "
                              "Use only the supplied arguments as the record of what speakers "
                              "have already said.")
                message = json.dumps({**payload, "previous_draft": reply,
                                      "format_correction": correction}, ensure_ascii=False)
            turns.append({"role": role, "input": message, "output": reply})
            if usage:
                turns[-1]["usage_by_attempt"] = usage
            if role == "judge_proposition":
                record["revised_proposition"] = reply
            if getattr(args, "on_turn", None):
                args.on_turn(number, turns[-1])
            return reply

        round_record = {"number": number, "starting_claim": claim, "turns": turns}
        if summarize_at_end:
            summary = FORMATS[args.format](ask, history, number == args.rounds)
            if summary is not None:
                record["final_summary"] = summary
                if structured:
                    record["revised_proposition"] = premise_conclusion.conclusion(summary)
        else:
            claim = FORMATS[args.format](ask)
            round_record["revision"] = claim
            record["final_revision"] = claim
        record["rounds"].append(round_record)
    directory.mkdir(parents=True, exist_ok=True)
    name = transcript_stem(started, topic_name, record)
    path = directory / (name + ".json")
    duplicate = 1
    while True:
        try:
            out = path.open("x", encoding="utf-8")
            break
        except FileExistsError:
            duplicate += 1
            path = directory / f"{name}_{duplicate}.json"
    with out:
        json.dump(record, out, indent=2, ensure_ascii=False)
    path.with_suffix(".md").write_text(render(record), encoding="utf-8")
    return path


def main():
    parser = argparse.ArgumentParser(description="Run a PHIL166AI debate.")
    parser.add_argument("--format", choices=FORMATS, default="moderated")
    source = parser.add_mutually_exclusive_group()
    source.add_argument("--topic", type=Path, default=ROOT / "topics/ai_belief.json")
    source.add_argument("--from-run", type=Path, help="Debate a prior run's revised proposition.")
    parser.add_argument("--rounds", type=int, default=5)
    parser.add_argument("--iterations", type=int, default=1, help="Number of successive debates.")
    parser.add_argument("--max-words", type=int, default=WORD_LIMIT, help="Default per-turn word cap.")
    for role in ("advocate", "critic", "judge"):
        parser.add_argument(f"--{role}-words", type=int, help=f"Override the {role}'s word cap.")
    parser.add_argument("--live", action="store_true", help="Send requests to each role's provider.")
    parser.add_argument("--model", help="Override all role models with provider/model-id.")
    parser.add_argument("--max-output-tokens", type=int, help="API output-token ceiling per request.")
    parser.add_argument("--effort", choices=("low", "medium", "high"), help="Reasoning effort for compatible models.")
    args = parser.parse_args()
    if args.model and not re.fullmatch(r"(openai|anthropic)/[^/\s]+", args.model):
        parser.error("--model requires openai/model-id or anthropic/model-id")
    if args.max_output_tokens is not None and args.max_output_tokens < 1:
        parser.error("--max-output-tokens must be positive")
    if args.rounds < 1:
        parser.error("--rounds must be positive")
    if args.iterations < 1 or any(n is not None and n < 1 for n in (
            args.max_words, args.advocate_words, args.critic_words, args.judge_words)):
        parser.error("Iteration counts and word limits must be positive.")
    if args.iterations > 1 and args.format not in ("moderated", "premise-conclusion"):
        parser.error("Multiple iterations require the moderated or premise-conclusion format.")
    try:
        for iteration in range(1, args.iterations + 1):
            args.from_run = run(args, iteration)
            print(args.from_run, flush=True)
    except (ValueError, RuntimeError, OSError, KeyError, IndexError) as error:
        parser.exit(1, f"Debate failed: {error}\n")


if __name__ == "__main__":
    main()
