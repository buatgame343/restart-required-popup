#!/usr/bin/env python3
"""Entry for make.fun bounty "Restart Required to Update: The Honest One-Line Popup".

Writes the one-line entry (<= 199 chars) to entry.txt in the output directory.
"""

import os
from pathlib import Path

ENTRY = (
    "Restart required. I've been ready since Tuesday — I waited for your "
    "presentation, 47 tabs open, thesis unsaved, boss in the front row. "
    "'Remind me tomorrow' is decorative. Restart in 10 minutes."
)

assert len(ENTRY) <= 199, f"entry is {len(ENTRY)} chars, limit is 199"


def main() -> None:
    # The bounty needs no input files; honour the directory contract anyway.
    _input_dir = Path(os.environ.get("MAKEFUN_INPUT_DIR", "/input"))
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
