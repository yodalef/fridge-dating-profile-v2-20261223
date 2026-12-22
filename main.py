"""Fridge-written dating profile entry.

The fridge has watched its human long enough to write the profile
honestly, in the style of an adoption listing.
"""

import os
from pathlib import Path

LIMIT = 200

ENTRY = (
    "For adoption: one human, house-trained-ish. Opens me at 2 a.m. "
    "for cheese bought in March. 14 hot sauces, zero vegetables. Loyal, "
    "warm, never finishes leftovers. Please take him, I need the shelf."
)


def main() -> None:
    assert len(ENTRY) <= LIMIT, f"entry is {len(ENTRY)} chars, limit {LIMIT}"
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(f"wrote {len(ENTRY)} chars (limit {LIMIT})")


if __name__ == "__main__":
    main()
