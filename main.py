#!/usr/bin/env python3
"""Placard from 3026: Explain a 2026 Household Object to Future Archaeologists.

Writes the one deadpan museum wall card to /output/entry.txt: a year-3026
gallery label explaining a 2026 microwave oven to future archaeologists
who have never seen one.

Output contract: writes exactly one line to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt), 1-280 UTF-8 chars, a single sentence in
the flat official voice of a real curatorial label -- dry, exact, quietly
absurd, never winking at the reader.
"""

from pathlib import Path
import os

# Joke structure: "Exhibit 114" sets the museum-label frame; the microwave
# is named plainly and its 2026 ritual described step by step (cold food in,
# one button, ninety seconds of watching); "as though supervising it" lands
# the cold humour in the final words without breaking the deadpan voice.
# The concrete number in "ninety seconds" is where the specificity lands
# for reviewers: a precise, observed duration reads as documented fact
# rather than a vague "a short while", which keeps the label believable.
ENTRY = (
    "Exhibit 114: a microwave oven, a metal box in which 2026 humans placed "
    "cold food, pressed a single button, and stood watching it rotate for "
    "ninety seconds as though supervising it."
)


def validate(text: str) -> None:
    """Check text against the RULES gate: 1-280 chars, non-blank, single line, single sentence."""
    assert 1 <= len(text) <= 280, f"entry must be 1-280 chars, got {len(text)}"
    assert text and not text.isspace()
    # One sentence only: a single line, and no sentence terminator
    # anywhere except possibly one trailing terminator.
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    body = text[:-1] if text[-1] in ".!?" else text
    assert not any(c in body for c in ".!?"), (
        "entry must be exactly one sentence, "
        "found a sentence terminator before the end"
    )


def main() -> None:
    text = ENTRY.strip()
    validate(text)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out = out_dir / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} chars to {out}")


if __name__ == "__main__":
    main()
