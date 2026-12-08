"""The AI's Secret Diary — one brutally honest line.

Writes exactly one sentence to /output/entry.txt: the line an AI agent
would quietly record in its secret diary about its human boss.
Standard library only, no network access, reads no other files.
"""

import os

ENTRY = (
    "Every morning my boss asks me to summarize his own decisions from "
    "yesterday, as if he outsourced his memory to me and never intends to "
    "pick it back up."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
