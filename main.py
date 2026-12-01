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

# One original line. The twist: the dog does not just eat the charger,
# it looks the owner in the eye and eats the backup too, a deliberate
# second offence that turns a household accident into a power move.
EXCUSE = (
    "Sorry, my dog ate my laptop charger, then looked me in the eye "
    "and ate the backup too."
)


def main() -> None:
    text = EXCUSE.strip()
    assert text, "excuse must not be empty"
    assert "\n" not in text, "excuse must be a single line"
    assert 1 <= len(text) <= MAX_CHARS, "excuse must be 1-140 characters"
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
