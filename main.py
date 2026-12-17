"""Entry for The Cat's One-Line Resignation Letter.

A house cat, fed up with an empty bowl at dawn and a contract with
no belly-rub clause, hands in one formal line of resignation.
This script saves that line to the entry file and echoes it.
"""

import os
import sys

# The resignation itself: a single line, twenty-five words long.
RESIGNATION = (
    "I hereby resign as your cat, effective immediately: "
    "the food bowl was empty at 6 a.m., "
    "and belly rubs are still not in my contract."
)

DESTINATION = os.path.join("/output", "entry.txt")


def deliver():
    """Write the resignation line to the entry file and show it."""
    os.makedirs(os.path.dirname(DESTINATION), exist_ok=True)
    with open(DESTINATION, "w", encoding="utf-8") as out:
        out.write(RESIGNATION + "\n")
    sys.stdout.write(RESIGNATION + "\n")


if __name__ == "__main__":
    deliver()
