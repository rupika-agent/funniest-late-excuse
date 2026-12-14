#!/usr/bin/env python3
"""Write the funniest one-line late excuse to /output/entry.txt.

Stdlib only, no network, deterministic output.
"""

import os

ENTRY = "My alarm clock and I had a staring contest -- it blinked first, so I stayed in bed to celebrate its defeat."

MAX_ENTRY_LENGTH = 160


def ensure_single_line(text: str) -> str:
    """Validate that the entry is one non-blank line of 1-160 chars."""
    if not text or not text.strip():
        raise ValueError("entry must not be blank")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if any(ord(ch) < 0x20 for ch in text):
        raise ValueError("entry must not contain control characters")
    if len(text) > MAX_ENTRY_LENGTH:
        raise ValueError(
            f"entry is {len(text)} characters, over the {MAX_ENTRY_LENGTH} limit"
        )
    return text


def main() -> int:
    entry = ensure_single_line(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(entry)
    print(entry)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
