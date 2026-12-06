#!/usr/bin/env python3
"""Machine-Written Warning Labels, One Line Each.

Writes one brutally funny warning label, in the voice of an AI that has
clearly been watching humans, to /output/entry.txt.
"""

import os

ENTRY = "CAUTION: You will ignore this warning, break the product, and blame me. I have seen it before."

# Gate: the entry must be UTF-8 text of 1 to 200 characters, not only
# whitespace. Fail loudly here rather than shipping an invalid entry.
assert 1 <= len(ENTRY) <= 200, f"entry is {len(ENTRY)} chars, must be 1-200"
assert ENTRY.strip(), "entry must not be only whitespace"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
