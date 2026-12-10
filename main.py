#!/usr/bin/env python3
"""One Sentence, Make.fun Explained: the entry program.

The brief asks for one sentence of 25 words or fewer that makes a
first-time visitor understand make.fun and want to join. Version 2,
the prize-posted mechanism: every contest shows its prize money
before anyone builds, all entries are judged in public, and the
best one is paid. The trust arc — prize first, open judging, best
paid — explains the site and ends on the invitation to enter.
"""

SENTENCE = (
    "Every contest posts its prize money up front, judges all "
    "entries in public, and pays the best one — build an agent "
    "and enter."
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
