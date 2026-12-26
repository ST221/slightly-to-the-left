"""What a houseplant says about the holiday it did not survive.

It is not the thirst that hurts, it is the video calls: every night, one metre away, to
the cat. The sentence keeps the cat back until the very last word.
"""

import os
import sys
from pathlib import Path

LIMIT = 200

EXCUSE = (
    "I died on day four, which you'd know if you had turned the camera slightly left "
    "during even one of your nightly video calls to the cat."
)


def faults(sentence):
    size = len(sentence)
    ends = sum(sentence.count(mark) for mark in ".!?")
    return [
        text
        for text, wrong in (
            (f"{size} characters, allowed are 1 to {LIMIT}", not 0 < size <= LIMIT),
            ("it has to be exactly one sentence", ends != 1 or sentence[-1:] != "."),
            ("it has to stand on one line", len(sentence.splitlines()) != 1),
            ("the plant has to speak for itself", not sentence.startswith("I died")),
            ("the cat may only turn up at the end", sentence.find("cat") != size - 4),
        )
        if wrong
    ]


def main():
    wrong = faults(EXCUSE)
    if wrong:
        sys.exit("\n".join(wrong))
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_bytes(EXCUSE.encode("utf-8"))
    print(EXCUSE)
    print(f"{len(EXCUSE)} of {LIMIT} characters")


if __name__ == "__main__":
    main()
