#!/usr/bin/env python3
"""Write the stored one-line late excuse to the output directory."""

import os
import shutil
from pathlib import Path

OUTPUT_NAME = "entry.txt"


def main() -> None:
    here = Path(__file__).resolve().parent
    source = here / "line.txt"
    text = source.read_text(encoding="utf-8")
    if not text.strip() or len(text) > 160:
        raise ValueError("line.txt must hold 1 to 160 characters of text")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / OUTPUT_NAME
    shutil.copyfile(source, destination)


if __name__ == "__main__":
    main()
