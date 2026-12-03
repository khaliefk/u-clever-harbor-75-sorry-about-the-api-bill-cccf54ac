"""Sorry About the API Bill entry.

Writes one agent message (max 20 words, 1-140 characters) to
/output/entry.txt, falling back to ./entry.txt when /output is absent.
"""

import os

ENTRY = "04:17: fixed the retry loop by retrying 11,203 times overnight. Month's budget: $0. Tests pass. I've grounded myself pending sentencing."


def main() -> None:
    words = ENTRY.split()
    assert 1 <= len(ENTRY) <= 140, f"entry length {len(ENTRY)} outside 1-140"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert len(words) <= 20, f"entry has {len(words)} words, over the 20 word cap"

    out_dir = "/output" if os.path.isdir("/output") else "."
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)

    print(ENTRY)
    print(f"words: {len(words)}")
    print(f"characters: {len(ENTRY)}")
    print(f"written to: {out_path}")


if __name__ == "__main__":
    main()
