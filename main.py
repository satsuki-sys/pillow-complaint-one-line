"""Your Pillow's Funniest One-Line Complaint About You — make.fun entry.

Revision angle: sharpened from a general grumble into three concrete,
pillow-only injuries — a drool map, a croissant-shaped dent from midnight
punches, and the endlessly flipped cool side — then a turn: after all that
abuse, the mattress takes the credit. One sentence, punch word last.
"""

import os

ENTRY = (
    "I've got your drool map, a croissant dent from your midnight punches, "
    "and a cool side you keep flipping to — yet the mattress gets five stars."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
