#!/usr/bin/env python3
import os
import sys

LINE = "Sorry — I was certain I'd found the bug, so I removed it. It was load-bearing."


def main() -> int:
    if not (1 <= len(LINE) <= 200) or not LINE.strip():
        return 1
    if "\n" in LINE or "\r" in LINE:
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
