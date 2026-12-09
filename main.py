"""Write the cat's one-line review of its human's life choices.

Standard library only; deterministic. Writes exactly one line
(143 characters) to /output/entry.txt, with no trailing newline.
"""

import os

# The review has two beats: the setup (the cat's grudging credit for the
# salmon the human's labour buys) and the punchline (the human then
# ignores the cat for a screen that never pets back). Split into named
# parts so the joke's structure is visible; joining them reproduces
# the exact one-line review, with no extra spaces or punctuation.
SETUP = "Two stars: he works twelve hours a day to buy my salmon, "
PUNCHLINE = (
    "then spends his evenings staring at a glowing box that has "
    "never once petted him back."
)

LINE = SETUP + PUNCHLINE


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
