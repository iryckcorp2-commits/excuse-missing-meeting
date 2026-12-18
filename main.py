#!/usr/bin/env python3
"""The Funniest Excuse for Missing a Meeting.

One English sentence of at most 20 words, sayable to a boss after
forgetting an important meeting: he attended in his head, delivered
a great update there, and only his body missed the invitation.
Deterministic, standard library only, no network.
"""
import os

LINE = (
    "Sorry, I joined the meeting in my head, gave a great update, "
    "and forgot my body was invited too."
)


def main() -> None:
    # Brief gate: one sentence, at most 20 words; sealed scorer gate:
    # UTF-8 text of 1 to 150 characters, not only white space.
    assert 1 <= len(LINE) <= 150, len(LINE)
    assert len(LINE.split()) <= 20, len(LINE.split())
    assert "\n" not in LINE and LINE == LINE.strip()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(LINE)
    print("wrote %s (%d characters, %d words)"
          % (path, len(LINE), len(LINE.split())))


if __name__ == "__main__":
    main()
