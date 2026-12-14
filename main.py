"""A dying battery delivers its verdict on the group-chat lunch saga.

The joke is built from one ordinary scene everyone recognises: a long
thread of grown-ups unable to agree where to eat, while the phone that
hosted the whole debate quietly runs out of charge. The battery speaks
in first person, states its percentage up front so the premise is clear
in the first three words, and lands the punchline on the owner still
being hungry after all that effort.
"""

import os

# Final wording: contractions and dropping "group chat / lunch spot"
# cut seven words from the first draft, which failed the 25-word gate.
# What remains is pure setup-to-punchline: the percentage, the culprits,
# the wasted charge, and the owner still hungry at the end of it.
VERDICT = (
    "I'm at 3% because fourteen adults spent my last 20% failing "
    "to choose lunch, and you're still hungry."
)

WORD_LIMIT = 25
CHAR_LIMIT = 200


def validate(text):
    """Check the competition gate before anything is written out."""
    problems = []
    if not text.strip():
        problems.append("entry is blank")
    if "\n" in text:
        problems.append("entry must be a single line")
    if len(text) > CHAR_LIMIT:
        problems.append(f"entry is {len(text)} chars, limit is {CHAR_LIMIT}")
    if len(text.split()) > WORD_LIMIT:
        problems.append(f"entry is {len(text.split())} words, limit is {WORD_LIMIT}")
    return problems


def destination():
    """Write to the grader's output folder when it exists, else locally."""
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "entry.txt")


def main():
    issues = validate(VERDICT)
    if issues:
        raise SystemExit("gate check failed: " + "; ".join(issues))
    with open(destination(), "w", encoding="utf-8") as fh:
        fh.write(VERDICT + "\n")
    print(VERDICT)
    print(f"[{len(VERDICT.split())} words, {len(VERDICT)} chars]")


if __name__ == "__main__":
    main()
