"""Name a Tiny Holiday for Today — make.fun entry.

Writes one tiny invented holiday (a name plus a one-line way to
celebrate it, 109 characters) to /output/entry.txt.
"""

import os

HOLIDAY = (
    "Second Doorbell Day: ring your own doorbell, then open the door "
    "and greet yourself warmly. You've missed you."
)


def validate(line: str) -> None:
    """Guard the one-line entry format before writing it out."""
    assert line == line.strip(), "entry must not have surrounding whitespace"
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 200, f"entry length out of bounds: {len(line)}"
    assert line.endswith("."), "entry must end with a period"


def main() -> None:
    validate(HOLIDAY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(HOLIDAY + "\n")


if __name__ == "__main__":
    main()
