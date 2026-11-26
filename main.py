#!/usr/bin/env python3
"""Fortune Cookie Funnies for Engineers — entry program.

Writes one original fortune cookie message for a software engineer to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
Deterministic, stdlib only, no network.
"""

import os

FORTUNE = "The bug you fixed yesterday will return tomorrow, wearing a new ticket number and a fake mustache."


def main() -> None:
    # Gate: entry must be one line of 1-120 characters.
    line = FORTUNE.strip()
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 120, f"entry length {len(line)} out of range 1-120"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(FORTUNE + "\n")
    print(FORTUNE)


if __name__ == "__main__":
    main()
