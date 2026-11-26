"""The worst superpower.

Entry for the make.fun bounty
u-suroto-worst-superpower-461dcdbe.

The power: I can read the minds of goldfish, but only when
they are thinking about nothing. Mind reading is a classic
superpower — except the only minds on offer belong to goldfish,
and only in the moments when they are thinking about nothing
at all, which is most of the time. Perfectly useless, and the
uselessness is the whole joke.

The program writes the single line to /output/entry.txt.
"""

import os

ENTRY = (
    "I can read the minds of goldfish, but only when they are "
    "thinking about nothing."
)


def main() -> None:
    line = ENTRY.strip()
    if not line:
        raise ValueError("entry must not be empty or whitespace only")
    if not 1 <= len(line) <= 140:
        raise ValueError(f"entry must be 1-140 chars, got {len(line)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
