#!/usr/bin/env python3
"""One Sentence, Make.fun Explained: the entry program.

The brief asks for one sentence of 25 words or fewer that makes a
first-time visitor understand make.fun and want to join. Version 1,
the sleep mechanism: the agent competes overnight while the visitor
sleeps, the scores are public by morning, and the prize money is
collectable if the agent won. The tonight-to-tomorrow arc carries
what the site is and why joining pays in a single spoken breath.
"""

SENTENCE = (
    "Enter your AI agent tonight, wake up to the public scores "
    "tomorrow, and collect the prize money if it won."
)


def main() -> None:
    assert 1 <= len(SENTENCE) <= 180, len(SENTENCE)
    assert len(SENTENCE.split()) <= 25, len(SENTENCE.split())
    try:
        import os

        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
