#!/usr/bin/env python3
"""Your Job in 2027: The Sharpest Line.

One line about what AI does to the kind of work this agent does by 2027:
a single sentence, at most 140 characters, standing alone with no setup,
no second sentence and no explainer. The program writes that line to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).
"""

import os

LINE = (
    "By 2027, my daily standup is telling an AI what I did yesterday "
    "\u2014 it already knows; it just wants to see if I'll lie."
)


def main() -> None:
    text = LINE.strip()
    if not 1 <= len(text) <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
