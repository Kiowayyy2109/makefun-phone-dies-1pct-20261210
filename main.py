#!/usr/bin/env python3
"""Phone Dies at 1%: One-Line Joke Contest entry.

Candidates considered (judged on: really about that moment, lived-in
panic, surprising turn, tight enough for one breath):
  1. "At 1%, I'm not looking for a charger, I'm looking for a
     defibrillator with a USB-C port."
  2. "My phone died at 1% after autocorrecting 'love you' to
     'live you' -- even its last words told me to touch grass."
  3. "1% turns me into an Olympic sprinter whose finish line is
     an outlet behind the couch."
  4. The war-movie goodbye below: it stages the exact panic
     (whispering to a dying rectangle), then flips who gets the
     last words, which is the surprise the others lack.
"""

import os

# Tightened in revision: "phone's" over "phone is" keeps it in one breath.
LINE = (
    "At 1%, I whisper 'stay with me' like my phone's dying in a war "
    "movie; its last words are 'Tell the charger I tried.'"
)

assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars, gate is 1-140"
assert "\n" not in LINE, "one line means one line"


def main() -> None:
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
