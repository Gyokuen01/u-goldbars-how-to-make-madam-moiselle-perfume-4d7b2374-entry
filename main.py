"""Madam Moiselle DIY perfume recipe (inspired-by recreation).

Writes one short DIY recipe for making Madam Moiselle perfume at home,
recreated from its public scent notes, to /output/entry.txt.

The recipe is an original 'inspired by' recreation, not the proprietary
commercial formula. Deterministic: the same text on every run.
"""

import os

RECIPE = (
    "Madam Moiselle DIY (inspired): 10ml alcohol. Drops 2-2-1. "
    "Top: orange, mandarin, bergamot, orange blossom. "
    "Heart: Turkish rose, jasmine, ylang ylang, mimosa. "
    "Base: patchouli, vetiver, tonka, opoponax, vanilla, white musk. "
    "Macerate 4w, shake, strain. Patch-test; dilute; no flame."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
