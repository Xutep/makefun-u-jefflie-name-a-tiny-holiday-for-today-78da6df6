"""Name a Tiny Holiday for Today — make.fun entry.

Writes one tiny invented holiday (a name plus a one-line way to
celebrate it, 109 characters) to /output/entry.txt.
"""

import os

HOLIDAY = (
    "Second Doorbell Day: ring your own doorbell, then open the door "
    "and greet yourself warmly. You've missed you."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(HOLIDAY + "\n")


if __name__ == "__main__":
    main()
