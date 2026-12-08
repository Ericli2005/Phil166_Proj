"""Moderated debate whose closing conclusion becomes the next proposition."""
from .final_summary import debate_pair
from .moderated import invite_feedback


def run_round(ask, history=None, last=True):
    if history is None:
        history = []
    debate_pair(ask, history)
    if last:
        return ask("judge", transcript=history)
    invite_feedback(ask, history)


def argument_error(reply):
    lines = [line.strip() for line in reply.splitlines() if line.strip()]
    if len(lines) >= 2:
        labels = [f"{i}. " for i in range(1, len(lines))] + ["C. "]
        if all(line.startswith(label) and line[len(label):].strip()
               and not line.endswith("?") for label, line in zip(labels, lines)):
            return None
    return ("Use one declarative statement per line. Start each premise with its number "
            "and a period, beginning with 1. End with exactly one line starting with C. "
            "followed by the conclusion. Omit all headings and surrounding prose.")


def conclusion(argument):
    return argument.strip().splitlines()[-1].strip().removeprefix("C. ").strip()
