#!/usr/bin/env python3
"""Your Mom's Most Repeated Line — make.fun entry.

The line: every Indonesian mom's counting threat, with the one detail
that makes it hers — she stalls at "dua setengah" and never actually
reaches three. The threat is the ritual; the mercy inside it is the mom.

Writes exactly one line (under 200 characters) to /output/entry.txt.
Standard library only.
"""

import os

LINE = "Mama hitung sampai tiga: satu... dua... dua setengah... dan Mama tidak pernah sampai tiga."


def main() -> None:
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars, must be 1-200"
    assert LINE.strip() == LINE and "\n" not in LINE, "must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    # Read it back: what the grader scores is the file on disk, not the
    # string in memory, so prove the round-trip before reporting success.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read()
    assert written == LINE, "round-trip mismatch"
    print(LINE)
    print(f"chars: {len(LINE)}")


if __name__ == "__main__":
    main()
