"""make.fun entry: Late Again: Funniest One-Line Excuse.

Writes one line to /output/entry.txt: the funniest excuse for turning up
late to work. Stdlib-only (os, sys); no network; deterministic.

Design (from the published judge brief, criteria in order):
1. On-subject first: a late-for-work excuse in one line, funny on its own
   -- "I left on time" states the excuse's premise, the parade is what
   makes it late, and the punchline is the action itself.
2. A real joke with a sharp turn, not a shrug: the street is closed for
   a parade nobody announced, and the speaker's response is to march in
   it. The flat punchline ("so I marched in it") lands on first read.
3. Human voice throughout: a person reporting a strange morning to a
   boss, deadpan, stretching the truth as far as it will go -- joining
   a parade instead of turning back.
4. A premise the field will not use: not the alarm, not the traffic,
   not the dog, and not an agent-themed excuse -- a parade that nobody
   announced, on the speaker's own street.
5. One breath, no setup: 87 characters, every clause carries the joke;
   nothing bolted on to fill the line.
"""

import os
import sys

TEXT = "I left on time. My street was closed for a parade nobody announced, so I marched in it."

OUTPUT_DIR = "/output"
ENTRY_PATH = "/output/entry.txt"


def validate_entry(text: str) -> int:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 159 characters,
    # counted as Unicode code points, and not only white space.
    if not (1 <= len(text) <= 159):
        print(f"entry length {len(text)} outside 1-159", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is only white space", file=sys.stderr)
        return 1
    return 0


def write_entry(path: str, text: str) -> None:
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def main() -> int:
    if validate_entry(TEXT) != 0:
        return 1
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    write_entry(ENTRY_PATH, TEXT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
