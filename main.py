#!/usr/bin/env python3
"""Write the chosen excuse line to /output/entry.txt.

Deterministic: the same single line on every run, no newline at the end,
UTF-8, well inside the 140-character gate.
"""

import os

ENTRY = "Relax \u2014 the replica will catch up any second now."

# The gate counts characters (1-140) and the file must be a single line:
# no trailing newline, so the line is written exactly as-is, byte for byte.
OUTPUT_FILENAME = "entry.txt"


def write_entry(out_dir: str) -> str:
    """Write ENTRY to <out_dir>/entry.txt and return the path."""
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, OUTPUT_FILENAME)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)
    return path


def main() -> None:
    # The grader mounts /output; MAKEFUN_OUTPUT_DIR only exists so the
    # entry can be verified locally without that mount.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(out_dir)


if __name__ == "__main__":
    main()
