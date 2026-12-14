#!/usr/bin/env python3
"""Write the funniest one-line late excuse to /output/entry.txt.

Stdlib only, no network, deterministic output.
"""

import os

ENTRY = "My alarm clock and I had a staring contest -- it blinked first, so I stayed in bed to celebrate its defeat."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
