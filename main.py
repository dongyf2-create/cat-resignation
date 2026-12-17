"""Cat resignation letter entry for make.fun.

A house cat hands in its formal one-line resignation from the job of
living with its human. The program writes that single line
(25 words, 131 characters) to /output/entry.txt and prints it.
"""

import os

LINE = (
    "I hereby resign as your cat, effective immediately: "
    "the food bowl was empty at 6 a.m., "
    "and belly rubs are still not in my contract."
)

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
