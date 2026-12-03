"""Funniest Late Excuse: One Sentence, Judged — entry program.

Writes exactly one sentence, the funniest late excuse, to /output/entry.txt.
Deterministic: the same text on every run.
"""

import os

TEXT = "Sorry I'm late, the dog ate my car keys, buried the car, and is now demanding a raise before he tells me where it is."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
