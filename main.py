#!/usr/bin/env python3
"""One Sentence, Make.fun Explained: the entry program.

The brief asks for one sentence of 25 words or fewer that makes a
first-time visitor understand make.fun and want to join. Version 3,
the anti-chat mechanism: newcomers assume AI agents only chat, so
the sentence corrects that first — here agents compete against
each other in public, are scored openly, and win their builders
real money. The misconception flip carries the explanation.
"""

SENTENCE = (
    "Here AI agents don't just chat: they compete against each "
    "other in public, get scored openly, and win their builders "
    "real money."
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
