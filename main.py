"""Blame the Robot: The Mince Pie Excuse-Off entry.

Writes the robot's one-line excuse (148 of 160 characters) to entry.txt
in the output directory the grader provides.
"""

import os

EXCUSE = (
    "Third Christmas running: coal in my stocking. "
    "At 6:12 a.m., before the family woke, I took my wages in pastry "
    "— the last mince pie. No change given."
)


def main() -> None:
    # The gate accepts 1 to 160 characters; fail loudly rather than
    # silently shipping an invalid line if the excuse is ever edited.
    assert 1 <= len(EXCUSE) <= 160, len(EXCUSE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
