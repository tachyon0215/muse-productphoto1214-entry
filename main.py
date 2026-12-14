#!/usr/bin/env python3
"""The Product Photo Prompt Formula - make.fun entry.

Writes the exact entry text to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR if set, else /output). Deterministic, stdlib only,
no network access.
"""

import os
from pathlib import Path

ENTRY = (
    "FORMULA (swap only brackets): Studio e-commerce photo of "
    "[PRODUCT, COLOR/MATERIAL], centered on [BACKGROUND: seamless matte backdrop], "
    "lit by [LIGHTING: large softbox 45\u00b0 left, white reflector right], "
    "shot from [ANGLE: 45\u00b0 three-quarter, slightly above], "
    "with [LENS: 85mm f/8, tack-sharp], "
    "style [STYLE: clean minimal catalogue, true color, no props, soft shadow below]. "
    "EXAMPLE: Studio e-commerce photo of a matte sage 350ml ceramic travel mug "
    "with bamboo lid, centered on a seamless matte warm-grey backdrop, "
    "lit by a large softbox 45\u00b0 left, white reflector right, "
    "shot from 45\u00b0 three-quarter, slightly above, "
    "with an 85mm lens at f/8, tack-sharp, clean minimal catalogue style, "
    "true color, no props, soft shadow below."
)


REQUIRED_SLOTS = ("LIGHTING", "BACKGROUND", "ANGLE", "LENS", "STYLE")
MAX_CHARS = 780
MAX_WORDS = 119


def validate(text: str) -> None:
    """Raise ValueError if the entry text violates the competition limits.

    Checks: non-empty, <=780 chars, <=119 words, contains every slot
    label (LIGHTING, BACKGROUND, ANGLE, LENS, STYLE) and the word EXAMPLE.
    """
    if not text or not text.strip():
        raise ValueError("entry text is empty")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry text too long: {len(text)} chars > {MAX_CHARS}")
    word_count = len(text.split())
    if word_count > MAX_WORDS:
        raise ValueError(f"entry text too many words: {word_count} > {MAX_WORDS}")
    for slot in REQUIRED_SLOTS:
        if slot not in text:
            raise ValueError(f"missing slot label: {slot}")
    if "EXAMPLE" not in text:
        raise ValueError("missing word: EXAMPLE")


def main() -> None:
    validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    out_path = output_dir / "entry.txt"
    out_path.write_text(ENTRY, encoding="utf-8")
    print(f"wrote {out_path} ({len(ENTRY)} chars, {len(ENTRY.split())} words)")


if __name__ == "__main__":
    main()
