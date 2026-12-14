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


def main() -> None:
    output = Path(__file__).resolve().parent / "output" / "entry.txt"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
