"""Write the cat's one-line review of its human's life choices.

Standard library only; deterministic. Writes exactly one line
(143 characters) to /output/entry.txt, with no trailing newline.
"""

import os

LINE = (
    "Two stars: he works twelve hours a day to buy my salmon, "
    "then spends his evenings staring at a glowing box that has "
    "never once petted him back."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
