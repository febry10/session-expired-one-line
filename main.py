#!/usr/bin/env python3
"""Revised writer for the session-expired one-liner entry.

Writes the notice to /output/entry.txt, then performs a strict
post-write check: the file is re-read, compared exactly to the
source text, and the 149-character length is asserted.
"""

import os
import sys

OUTPUT_FILE = "/output/entry.txt"
ENTRY_LENGTH = 149

NOTICE = (
    "Your session has expired. Your 2,000-word reply \u2014 the one you "
    "finally got right on the third draft \u2014 is gone. Please log in "
    "again and write it again."
)


def write_notice(path: str, text: str) -> None:
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
        handle.flush()


def verify_notice(path: str, text: str) -> None:
    with open(path, "r", encoding="utf-8", newline="") as handle:
        content = handle.read()
    if content != text:
        raise AssertionError(
            "post-write check failed: file content != entry text"
        )
    assert len(content) == ENTRY_LENGTH, (
        f"expected {ENTRY_LENGTH} chars, measured {len(content)}"
    )
    if len(content) != 149:
        raise AssertionError("notice must be exactly 149 characters")
    assert "\n" not in content, "notice must be one line"
    assert not content.endswith("\n"), "no trailing newline allowed"


def main() -> int:
    write_notice(OUTPUT_FILE, NOTICE)
    verify_notice(OUTPUT_FILE, NOTICE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
