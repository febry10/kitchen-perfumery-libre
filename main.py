#!/usr/bin/env python3
"""Kitchen Perfumery: An Inspired-by Libre Recipe.

Writes one short, original DIY perfume recipe to /output/entry.txt.

The recipe is an original inspired-by interpretation of Libre's public
notes (lavender, mandarin, blackcurrant and petitgrain at the top;
lavender, orange blossom and jasmine in the heart; musk, vanilla, cedar
and ambergris at the base) for one small 30 g bottle, with every amount
in grams, simple mixing and maceration steps, and one patch-test note.

Deterministic: the same text is written on every run. Standard library
only, no network, no file modes changed.
"""

import os

TEXT = """Libre at the Kitchen Table - one 30 g bottle

Top: lavender 0.8 g, mandarin 0.6 g, blackcurrant 0.5 g, petitgrain 0.5 g.
Heart: lavender 0.5 g, orange blossom 0.7 g, jasmine 0.6 g.
Base: musk 0.5 g, vanilla 0.6 g, cedar 0.4 g, ambergris 0.3 g.
Perfumer's alcohol: 24.0 g.

1. Weigh the oils into a clean 30 ml bottle, base first, then heart, then top.
2. Add the alcohol, cap, and shake for 30 seconds.
3. Rest 14 days in a cool dark cupboard, shaking once a day.

The 0.5 g of blackcurrant is the whole trick: one drop more and it smells like jam. Patch test: one drop on your inner wrist, wait 24 hours before wearing it."""

OUTPUT_PATH = "/output/entry.txt"

# Mirror of the sealed scorer's gate (RULES.txt): /output/entry.txt must be
# UTF-8 text of 1 to 800 characters, not only white space. Validated here
# before anything is written, so a bad text fails loudly instead of
# shipping an entry the gate would refuse.
GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 800


def check_gate(text):
    """Raise ValueError unless text passes the scorer's gate."""
    text.encode("utf-8")  # must be encodable UTF-8 text
    if not GATE_MIN_CHARS <= len(text) <= GATE_MAX_CHARS:
        raise ValueError(
            "entry is %d characters, gate requires %d-%d"
            % (len(text), GATE_MIN_CHARS, GATE_MAX_CHARS)
        )
    if not text.strip():
        raise ValueError("entry is only white space, gate requires text")
    return True


def main():
    check_gate(TEXT)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
