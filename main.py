"""K Reply Excuse — a one-line entry for make.fun.

Someone poured their heart into three paragraphs. The reply was: k.
This program writes the excuse to /output/entry.txt.

The joke: the reply was not laziness, it was a coup — the thumb
seized power and the thoughtful draft never stood a chance.
"""

import os
from pathlib import Path

LINE = "I read all three paragraphs twice, drafted a heartfelt reply in my head, then my thumb staged a coup and k seized power."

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
