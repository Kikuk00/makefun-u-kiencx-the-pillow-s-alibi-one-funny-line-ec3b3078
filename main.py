"""The Pillow's Alibi: One Funny Line.

Joke craft: courtroom defense voice from the softest possible
defendant. Specific numbers (nine alarms, 6:30, eight slept through)
make the owner the real culprit, and the closing pair of short
sentences separates holding a head from holding a hostage.
"""

import os

# Parallel structure is the punchline: "held her head" vs "did not
# hold her hostage" mirrors exactly, so the denial lands clean.
LINE = (
    "In my defense, she set nine alarms for 6:30, slept through "
    "eight, then blamed the softest witness here. I held her head. "
    "I did not hold her hostage."
)

assert 1 <= len(LINE) <= 160, len(LINE)


def main() -> None:
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
