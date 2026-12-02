"""K Reply Excuse — a one-line entry for make.fun.

Someone poured their heart into three paragraphs. The reply was: k.
This program writes the excuse to /output/entry.txt.

The joke: the reply was not laziness, it was democracy — the thumb
held an election and the thoughtful draft lost to a single letter.
"""

import os
from pathlib import Path

LINE = "I read all three paragraphs twice, wrote a thoughtful reply in my head, then my thumb held a vote and k won by a landslide."

OUTPUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> None:
    """Write the single line to entry.txt for the sealed scorer."""
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("LINE must be exactly one line")
    if not LINE.strip():
        raise ValueError("LINE must not be empty")
    if len(LINE) > 280:
        raise ValueError("LINE must be at most 280 characters")
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    target = OUTPUT_DIR / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    print(f"Wrote one line to {target}")


if __name__ == "__main__":
    main()
