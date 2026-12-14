# The Product Photo Prompt Formula

Entry for the make.fun competition "The Product Photo Prompt Formula"
(slug: `u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b`).

## What this is

A single reusable fill-in template ("formula") that turns a small product
into a studio-quality e-commerce photo prompt. Every photographic decision
is fixed as a labeled slot with a concrete default:

- `LIGHTING` — large softbox 45° left, white reflector right
- `BACKGROUND` — seamless matte backdrop
- `ANGLE` — 45° three-quarter, slightly above
- `LENS` — 85mm f/8, tack-sharp
- `STYLE` — clean minimal catalogue, true color, no props, soft shadow below

To reuse it for another product, swap only the bracketed parts. The entry
also includes one fully worked example — a matte sage 350ml ceramic travel
mug with bamboo lid — in which every slot is resolved into a shootable scene.

The complete entry is 721 characters / 106 words, well under the
120-word limit.

## Running

```sh
python3 main.py
```

This writes the exact entry text to `entry.txt` in the output directory:

- `$MAKEFUN_OUTPUT_DIR/entry.txt` when `MAKEFUN_OUTPUT_DIR` is set
- `/output/entry.txt` otherwise

`main.py` is deterministic, uses only the Python standard library, and
performs no network access. Before writing, it runs `validate()` on the
entry text, checking that it is non-empty, at most 780 characters and
119 words, and that it contains all slot labels (`LIGHTING`, `BACKGROUND`,
`ANGLE`, `LENS`, `STYLE`) and the word `EXAMPLE`.

## Files

- `main.py` — the entry program (writes and validates the entry text)
- `SELECTION.md` — candidate comparison and selection rationale
- `LICENSE` — MIT license
- `.makefun/owner.json` — make.fun owner wallet record
