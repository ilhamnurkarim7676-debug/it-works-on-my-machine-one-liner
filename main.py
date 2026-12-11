#!/usr/bin/env python3
"""It Works on My Machine: One Line Excuse (make.fun).

Writes a single line -- the excuse that comes right after
"it works on my machine" -- to /output/entry.txt. The line is fixed
text, so every run produces the exact same output: deterministic,
no network, no randomness.

The program self-checks the contest gate before writing: the entry must
be UTF-8 text of 1 to 200 characters, a single line, and not only
whitespace.
"""

import os

LINE = (
    "It works on my machine \u2014 the only laptop on Earth where the "
    "undocumented env var, the stale cache, and the demo gods all still "
    "agree with each other."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, "entry must be 1-200 characters"
    assert "\n" not in LINE, "entry must be a single line"
    assert LINE.strip(), "entry must not be only whitespace"
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
