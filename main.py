"""Midnight Espresso Bloom: an original Black Opium-inspired recipe.

Writes the entry text to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt
when the local grader sets it). Pure standard library.
"""

import os

ENTRY = """Midnight Espresso Bloom — my original kitchen recipe inspired by Black Opium's public notes, not its formula. Makes one 20.00 g bottle (15% perfume); weigh everything on a 0.01 g scale, using cosmetic-grade oils, absolutes and accords.

Top: pear accord 0.30 g, pink pepper essential oil 0.10 g.
Heart: black coffee CO2 extract 0.60 g, jasmine absolute 0.40 g, orange blossom absolute 0.30 g.
Base: vanilla absolute 0.80 g, patchouli essential oil 0.30 g, cedarwood essential oil 0.20 g.
Carrier: perfumer's alcohol 17.00 g.

Weigh base, then heart, then top into a small glass; add the alcohol, swirl 30 seconds until clear, and funnel into a dark spray bottle. Cap, label with the date, and macerate 21 days in a dark cupboard, shaking gently every few days; then rest 2 more days before spraying.

Safety: flammable — keep from flames and eyes. Patch-test one dab inside your elbow, wait 24 hours, and do not use it if skin itches, reddens or burns; never on broken skin.
"""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY.strip() + "\n"
    assert 1 <= len(text) <= 1000, len(text)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
