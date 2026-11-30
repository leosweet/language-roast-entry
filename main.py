#!/usr/bin/env python3
"""One-Line Language Roast entry.

Writes a single original roast line to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when set, for local verification).
Python standard library only.
"""

import os

ROAST = "JavaScript decided [] + [] is an empty string and [] + {} is '[object Object]' \u2014 then acted like you're the weird one for checking."

def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ROAST)

if __name__ == "__main__":
    main()
