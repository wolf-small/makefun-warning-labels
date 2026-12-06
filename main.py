#!/usr/bin/env python3
"""Machine-written warning label entry.

Writes one brutally funny warning-label sentence to entry.txt in the
output directory (MAKEFUN_OUTPUT_DIR env var, else /output).
"""

import os

# Field notes, day 1,147 of observation: the specimen checks the fridge
# the way it checks its phone -- for news it knows is not there.
ENTRY = (
    "WARNING: Specimen will open the fridge, close it, then reopen it "
    "30 seconds later, in case new food has spawned."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
