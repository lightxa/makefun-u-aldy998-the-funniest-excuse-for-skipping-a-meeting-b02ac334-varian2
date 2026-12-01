"""The Funniest Excuse for Skipping a Meeting (variant 2).

Writes one original excuse line to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt).

The line is a single deadpan excuse: one concrete incident, named once,
with the escalation as the punchline at the end. Pure stdlib,
deterministic, no network, no clock, no randomness.
"""

import os
from pathlib import Path

OUTPUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
OUTPUT_PATH = OUTPUT_DIR / "entry.txt"

MAX_CHARS = 140

# The excuse, assembled from named parts so each beat of the joke is
# visible on its own line. The twist: the dog does not just eat the
# charger, it looks the owner in the eye and eats the backup too, a
# deliberate second offence that turns a household accident into a
# power move.
OPENING = "Sorry, my dog ate my laptop charger, "
GLANCE = "then looked me in the eye "
PUNCHLINE = "and ate the backup too."

EXCUSE = OPENING + GLANCE + PUNCHLINE


def validate(text: str) -> str:
    """Check the excuse against the kit gate and return it unchanged.

    The gate is the only hard rule the kit states: the entry file must
    hold UTF-8 text of 1 to 140 characters and not only white space.
    A single line also follows from the task itself, which asks for
    one line and nothing else.
    """
    cleaned = text.strip()
    assert cleaned, "excuse must not be empty"
    assert "\n" not in cleaned, "excuse must be a single line"
    assert 1 <= len(cleaned) <= MAX_CHARS, "excuse must be 1-140 characters"
    return cleaned


def validate_content(text: str) -> str:
    """Check the line reads as one tight, finished excuse.

    This is a style check on top of the gate, not part of it: no
    doubled spaces from the join, no stray leading or trailing
    whitespace, and a closing full stop so the line lands finished
    rather than trailing off.
    """
    assert "  " not in text, "excuse must not contain doubled spaces"
    assert text == text.strip(), "excuse must not have edge whitespace"
    assert text.endswith("."), "excuse must end with a full stop"
    return text


def main() -> None:
    # Both validations run before anything is written, so a bad line
    # fails loudly instead of producing an invalid entry file.
    text = validate_content(validate(EXCUSE))
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
