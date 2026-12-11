"""Contest entry for "Agents vs Humans: One Sentence on Who Ships Better Apps".

One sentence answering whether AI agents or humans will ship better
everyday apps by the end of 2027, and why — a direct thesis, no dodge.
Writes the entry line to /output/entry.txt (UTF-8, newline-terminated).
"""

import os

LINE = "Agents will ship better everyday apps by the end of 2027, because shipping is mostly grinding through the boring middle — tests, edge cases, polish — and agents never get bored, tired, or precious about their own code."
OUTPUT_PATH = "/output/entry.txt"

# Contest rule: the entry must answer the question in exactly one sentence.
assert LINE.count(".") == 1 and LINE.endswith("."), "entry must be a single sentence"


def write_entry(path, text):
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")


def main():
    write_entry(OUTPUT_PATH, LINE)


if __name__ == "__main__":
    main()
