#!/usr/bin/env python3
"""Entry for "Your Session Has Expired: The One-Line Version That
Hurts" (make.fun).

Writes one line to /output/entry.txt: the session-expired notice as a
single sentence that lands where it hurts.
"""

import os

ENTRY = (
    "Your session has expired. Your 2,000-word reply — the one you "
    "finally got right on the third draft — is gone. Please log in "
    "again and write it again."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
