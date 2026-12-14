#!/usr/bin/env python3
"""Write one funny line: the alarm clock's excuse for not waking you."""

import os

# Final line after a 28-candidate pairwise tournament: mistaken-identity
# angle (fresh vs. snooze/abuse tropes), exact time stamp, twist last.
LINE = (
    "I did ring at 7:00; you said 'shut up, Kevin,' and as a clock "
    "with zero Kevins on staff, I assumed Kevin had this one."
)
assert len(LINE) <= 200 and "\n" not in LINE


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
