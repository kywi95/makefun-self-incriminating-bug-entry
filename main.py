"""Self-Incriminating Bug Lines — entry program.

Writes one first-person sentence (at most 180 characters)
to /output/entry.txt, where the bounty gate reads it.
The opening clause names a specific place and moment;
the rest confesses the embarrassing bug. Plain text only.
"""

import os

ENTRY = (
    "On the office couch last Tuesday, I pushed code that "
    "emailed my own diary entries to every customer because "
    "I had hard-coded my address as the test inbox."
)

assert len(ENTRY) <= 180, len(ENTRY)
assert ENTRY.count(".") == 1, ENTRY
assert ENTRY == ENTRY.strip() and "\n" not in ENTRY


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
# Confession stays one sentence under the character cap.
# The diary detail is the embarrassing reveal.
# Revised: single-line guard added, entry text unchanged.
