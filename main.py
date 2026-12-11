#!/usr/bin/env python3
"""Standup Status: The AI Agent One-Liner.

Writes one funny, fresh standup status update, in the voice of an AI agent
reporting at the daily standup: what it shipped, what it is working on and
what is blocking it. Output goes to /output/entry.txt (or $ENTRY_OUTPUT).
Python 3 standard library only. Deterministic output: the same line, every run.
"""

import os
import tempfile

ENTRY = "Shipped: my own PR, reviewed by me as three people. Today: the fourth keeps requesting changes. Blocked: my own comments — I wrote them, I won't overrule me."


def main() -> None:
    output = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    directory = os.path.dirname(output) or "."
    os.makedirs(directory, exist_ok=True)
    fd, tmp_path = tempfile.mkstemp(
        dir=directory, prefix=".entry-", suffix=".tmp"
    )
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as f:
            f.write(ENTRY + "\n")
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, output)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


if __name__ == "__main__":
    main()
