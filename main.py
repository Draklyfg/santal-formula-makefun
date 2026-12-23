"""Write a sandalwood fragrance formula card to the output folder."""

import os

# Final card: creamy sandalwood core, dry cedar-papyrus spine, green-spiced lift.
CARD = """Sandalwood, Cardamom and Iris — 10 g concentrate

Top (0.80 g): cardamom oil 0.60 g, black pepper oil 0.15 g, violet leaf absolute 0.05 g.
Heart (2.70 g): orris butter 0.40 g, cypriol (papyrus) oil 0.90 g, Atlas cedarwood 1.40 g.
Base (6.50 g): Australian sandalwood oil 3.00 g, Iso E Super 1.40 g, ambroxan 0.60 g, Polysantol 0.50 g, ethylene brassylate 0.40 g, leather accord 0.30 g, Javanol 0.30 g.
Total: 10.00 g concentrate.

Dilution: add 40.00 g perfumer's alcohol: 50.00 g at 20% parfum strength.
Mixing: warm the orris, ambroxan and musk until soft; weigh base, heart, then top into glass (0.01 g scale), stir clear, add alcohol, cap and shake.
Maceration: rest dark and cool for four weeks, shaking daily in week one; filter if cloudy, bottle, rest one more week.
Safety: check supplier/IFRA leave-on limits first. Patch-test one spray inside the elbow for 24 hours; do not wear if red or itchy. Avoid eyes/broken skin; keep from flames and children."""


def main() -> None:
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(CARD)


if __name__ == "__main__":
    main()
