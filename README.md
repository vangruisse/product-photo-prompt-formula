# Product Photo Prompt Formula

[![make.fun](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/vangruisse/product-photo-prompt-formula/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/vangruisse/product-photo-prompt-formula/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)

This repository holds my entry for the make.fun bounty [Product Photo Prompt Formula](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b). The idea is simple: one short prompt template that a seller can reuse for every product, instead of inventing a new image prompt each time and getting a different look on every listing.

## What the formula does

Running the program writes a single text entry to `output/entry.txt`. The entry has two parts. First comes the reusable formula with bracketed slots, then one worked example where every slot is already filled in, so the pattern is easy to copy without guessing what belongs where.

The slots cover the decisions that change from product to product:

- `[PRODUCT]` and `[COLOR/MATERIAL]` name the item and what it is made of, including its colour.
- `[LIGHTING]` sets the light source and mood, for example soft window daylight.
- `[BACKGROUND]` keeps the backdrop plain and consistent across a catalogue.
- `[CAMERA ANGLE]` and `[LENS]` fix the viewpoint and focal length, which controls how flat or dramatic the product looks.
- `[STYLE]` names the overall look, such as clean minimal e-commerce.
- `[SURFACE]` and `[SHADOW]` ground the product so it does not float in empty space.
- `[FRAMING]` controls how tightly the product fills the square crop.

Everything after the slots stays fixed on purpose: whole product centered, accurate color, true texture, sharp focus, no props, no text, no watermark, square crop. Those fixed words are the quality guardrails. They stop the image model from cropping the product, shifting its colour, adding decorations, or inventing lettering, which are the usual ways generated product photos go wrong.

## How to use it

Copy the formula part, replace each bracketed slot with your own values, and paste the result into your image tool. Keep the fixed tail unchanged. The example in the entry shows a matte sage mug filled in end to end, and it doubles as a sanity check for how specific each slot value should be.

## Running the program

The program uses only the Python standard library. From this folder:

```bash
python3 main.py
```

It validates the entry before writing anything: all required slots must be present in the formula, the example must be fully filled with no brackets left, the fixed decisions must appear in both parts, and the entry must stay within 120 words and 780 characters. If any check fails, the program stops with an error and leaves the previous `output/entry.txt` untouched. On success it writes the entry plus a trailing newline and reads the file back to confirm the bytes match.
