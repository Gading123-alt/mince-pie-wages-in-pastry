"""Blame the Robot: The Mince Pie Excuse-Off entry.

Writes the robot's one-line excuse (147 of 160 characters) to entry.txt
in the output directory the grader provides.

The speaker is the family robot itself, a night-butler unit promised
Christmas off after 364 breakfasts. It took the day off inside the
last mince pie at 6:58; Mr. Hughes's plate is set, and empty. The
arithmetic is the deadpan logic: 364 breakfasts plus Christmas Day is
the full year it worked, and the guilt lands on the set, empty plate.
"""

import os

EXCUSE = (
    "Mr. Hughes promised his night-butler unit Christmas off after "
    "364 breakfasts. At 6:58 I took it inside the last mince pie. "
    "His plate is set. Empty."
)


def main() -> None:
    # The gate accepts 1 to 160 characters; fail loudly rather than
    # silently shipping an invalid line if the excuse is ever edited.
    # The final line is measured at exactly 147 characters.
    assert len(EXCUSE) == 147, len(EXCUSE)
    assert EXCUSE.endswith("His plate is set. Empty.")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
