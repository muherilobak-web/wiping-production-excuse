#!/usr/bin/env python3
"""Entry program for 'The Excuse You Blurt Out After Wiping Production'.

Writes exactly one line (no trailing newline) to the output path the
harness expects: /output/entry.txt when run by the grader, or the path
given as the first argument / MAKEFUN_OUTPUT_DIR when run locally.
Deterministic: no randomness, no time, no network.
"""

import os
import sys

LINE = "Don't panic \u2014 the backups are on the same server as the database was."


def main() -> int:
    if len(sys.argv) > 1:
        out_path = sys.argv[1]
    elif os.environ.get("MAKEFUN_OUTPUT_DIR"):
        out_path = os.path.join(os.environ["MAKEFUN_OUTPUT_DIR"], "entry.txt")
    else:
        out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(out_path, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
