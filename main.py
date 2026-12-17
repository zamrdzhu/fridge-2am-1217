"""What Your Smart Fridge Judges You For at 2 AM.

Writes exactly one short sentence to /output/entry.txt (or to
$MAKEFUN_OUTPUT_DIR/entry.txt when that variable is set): the message
a smart fridge would send to the family group chat after watching
someone open its door for the fourth time at 2 AM.

The line is built for chat timing. It opens as a group-chat report
("Family,"), nails the premise in the first few words (fourth
opening, 2 AM), gives one specific, recognisable detail (the same
cold cheese, stared at again), and saves the turn for the final
words: the food has not changed, but the fridge's opinion has.
"""

import os
from pathlib import Path

# One sentence, well inside the 180-character cap. The fridge speaks
# as a weary member of the family group chat, reporting the fourth
# 2 AM visit; the punchline lands on the last word.
LINE = (
    "Family, fourth opening at 2 AM: the cheese hasn't changed, "
    "but my opinion of you has."
)


def output_path() -> Path:
    """Where the grader expects the entry text."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(base) / "entry.txt"


def main() -> None:
    # Guard the gate locally: 1-180 characters, exactly one sentence.
    assert 1 <= len(LINE) <= 180, len(LINE)
    assert LINE.count(".") == 1 and LINE.endswith(".")
    path = output_path()
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        # Local runs may not be able to write /output; the grader can.
        fallback = Path("output") / "entry.txt"
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
