"""Drama Queen Houseplant — one line from a neglected houseplant.

Writes the entry line to /output/entry.txt (1-140 characters gate).
"""

import os

ENTRY = "I have survived three moves, two cats, and one winter. I will not survive your 'I'll water it tomorrow.'"


def main() -> None:
    # Gate: entry must be 1-140 characters of UTF-8 text.
    assert 1 <= len(ENTRY) <= 140, f"entry is {len(ENTRY)} characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(f"Wrote {len(ENTRY)} characters to {path}")


if __name__ == "__main__":
    main()
