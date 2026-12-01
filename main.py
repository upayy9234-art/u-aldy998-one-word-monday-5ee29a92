"""One Word Monday entry.

The whole entry is a single word written to /output/entry.txt.

Word choice: "Reentry". A Monday is not just tiredness; it is the
abrupt return from the weekend's free orbit into the week's gravity:
alarms, inboxes, meetings and deadlines all at once, with a little
heat on the way back in. One plain word carries that landing without
needing any explanation around it.
"""

import sys
from pathlib import Path

WORD = "Reentry"
DEFAULT_OUTPUT = Path("/output/entry.txt")


def validate(word: str) -> str:
    """Return the word unchanged, or raise if it breaks the gate."""
    if not 1 <= len(word) <= 16:
        raise ValueError("entry must be 1 to 16 characters")
    if not word.strip():
        raise ValueError("entry must not be only whitespace")
    if any(character.isspace() for character in word):
        raise ValueError("entry must be exactly one word")
    return word


def write_entry(output: Path = DEFAULT_OUTPUT) -> Path:
    """Write the single word as UTF-8 with no trailing newline."""
    word = validate(WORD)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(word, encoding="utf-8")
    return output


def main(argv: list[str]) -> int:
    output = Path(argv[1]) if len(argv) > 1 else DEFAULT_OUTPUT
    write_entry(output)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
