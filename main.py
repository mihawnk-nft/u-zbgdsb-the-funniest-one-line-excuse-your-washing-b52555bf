"""Entry for the make.fun washing-machine excuse bounty.

The brief: one line of English, 160 characters or fewer, in the washing
machine's own first-person voice, excusing itself for eating one sock.
Concrete petty detail first, a convincing machine voice, and the
punchline saved for the back half of the line.

Final line choice: the red-striped ankle sock is named, the owner's
habit is specific (a king duvet, three bath towels and muddy gym shoes
crammed into one load), and the turn lands on the last word -- a washer
taking a hostage "for balance" is a grudge only this appliance could
hold, since an unbalanced load is what makes it thump across the floor.

Pure stdlib, no network, deterministic. Writes /output/entry.txt.
"""

import os

LINE = (
    "Yes, I kept the red-striped ankle sock: you crammed a king duvet, "
    "three bath towels and muddy gym shoes into one load, so I took a "
    "hostage for balance."
)

MAX_CHARS = 160


def validate(line: str) -> str:
    """Hold the line to the gate: 1-160 UTF-8 chars, one line, no quotes."""
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"line is {len(line)} chars, gate allows 1-{MAX_CHARS}")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be only white space")
    if line.startswith(('"', "'")) and line.endswith(('"', "'")):
        raise ValueError("no quotation marks around the whole line")
    return line


def main() -> None:
    text = validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
