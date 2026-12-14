#!/usr/bin/env python3
"""Write a reusable product photo prompt formula to output/entry.txt."""

from pathlib import Path

ENTRY = (
    "FORMULA: Product photo of [PRODUCT] in [COLOR/MATERIAL], "
    "lighting [LIGHTING], background [BACKGROUND], camera angle [CAMERA ANGLE], "
    "lens [LENS], style [STYLE], on [SURFACE] with [SHADOW], framing [FRAMING]. "
    "Whole product centered, accurate color, true texture, sharp focus, "
    "no props, no text, no watermark, square crop. "
    "EXAMPLE: Product photo of a matte sage mug in speckled stoneware, "
    "lighting soft window daylight, background seamless warm white, "
    "camera angle eye-level three-quarter, lens 85mm, style clean minimal "
    "e-commerce, on pale oak surface with soft realistic shadow, "
    "framing tight, even margins. Whole product centered, accurate color, "
    "true texture, sharp focus, no props, no text, no watermark, square crop."
)


REQUIRED_SLOTS = (
    "[PRODUCT]",
    "[COLOR/MATERIAL]",
    "[LIGHTING]",
    "[BACKGROUND]",
    "[CAMERA ANGLE]",
    "[LENS]",
    "[STYLE]",
    "[SURFACE]",
    "[SHADOW]",
    "[FRAMING]",
)

# The five core decisions every product shot must pin down. The remaining
# slots refine the scene, but a formula missing any core slot would leave
# the image model guessing on the basics.
CORE_SLOTS = ("[PRODUCT]", "[LIGHTING]", "[BACKGROUND]", "[CAMERA ANGLE]", "[LENS]")

FIXED_DECISIONS = (
    "Whole product centered",
    "accurate color",
    "true texture",
    "sharp focus",
    "no props",
    "no text",
    "no watermark",
    "square crop",
)

MAX_WORDS = 120
MAX_CHARS = 780


def validate(entry: str) -> None:
    """Fail hard if the entry breaks the bounty shape.

    Checks, in order: both labelled parts exist, every required slot is
    present in the formula part (core five included), the example part is
    fully filled with no leftover brackets, the fixed e-commerce decisions
    appear in both parts, and the whole entry stays inside the word and
    character budget. Any violation raises before anything is written, so
    a broken edit can never silently replace a good entry.txt.
    """
    if "FORMULA:" not in entry or "EXAMPLE:" not in entry:
        raise SystemExit("entry must contain FORMULA: and EXAMPLE: parts")
    formula, example = entry.split("EXAMPLE:", 1)

    for slot in CORE_SLOTS:
        if slot not in formula:
            raise SystemExit(f"core slot missing from formula: {slot}")
    for slot in REQUIRED_SLOTS:
        if slot not in formula:
            raise SystemExit(f"required slot missing from formula: {slot}")

    if "[" in example or "]" in example:
        raise SystemExit("example still contains an unfilled bracket slot")
    for anchor in ("lighting ", "background ", "camera angle ", "lens ", "style ", "framing "):
        if anchor not in example:
            raise SystemExit(f"example is missing its filled {anchor.strip()} value")

    for decision in FIXED_DECISIONS:
        if entry.count(decision) != 2:
            raise SystemExit(f"fixed decision must appear in both parts: {decision}")

    words = len(entry.split())
    if words > MAX_WORDS:
        raise SystemExit(f"entry is {words} words, over the {MAX_WORDS} word limit")
    if len(entry) > MAX_CHARS:
        raise SystemExit(f"entry is {len(entry)} characters, over the {MAX_CHARS} limit")


def main() -> None:
    validate(ENTRY)
    output = Path(__file__).resolve().parent / "output" / "entry.txt"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")
    written = output.read_text(encoding="utf-8")
    if written != ENTRY + "\n":
        raise SystemExit("output/entry.txt does not match the validated entry")


if __name__ == "__main__":
    main()
