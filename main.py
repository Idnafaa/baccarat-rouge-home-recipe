"""Write the home-recipe entry text to the harness output directory."""

import os
from pathlib import Path

LINES = (
    "Ruby Air: original inspired-by recipe, not the commercial formula.",
    "From a perfumery supplier: 10% dilutions, perfumer's alcohol, 0.01g scale, "
    "10ml spray. Grocery saffron/sugar won't dissolve/smell right.",
    "Concentrate (2.00g): ambroxan (ambergris) 10% 0.60, amberwood accord 0.50, "
    "saffron accord 10% 0.25, jasmine 10% 0.20, fir balsam 10% 0.15, cedarwood 0.12, "
    "ethyl maltol 10% "
    "(sugar-cane sweetness) 0.12, low-atranol oakmoss 10% 0.06 (all g).",
    "Mix in glass: ambroxan, amberwood, oakmoss, fir, cedar; then ethyl maltol; "
    "jasmine, saffron last. Rest 48h; add 8.00g perfumer's alcohol (10g, 20%), shake.",
    "Macerate 3-4 weeks cool/dark, shake daily week 1. Ready when alcohol bite fades "
    "and saffron is smooth over amber-balsam. Chill/filter only if cloudy.",
    "Wear 2-3 sprays on pulse points; don't rub. Store upright, cool, dark, labelled.",
    "Safety: flammable, no flame/heat. Patch-test 24h; external only, avoid "
    "eyes/broken skin, stop if irritated. Obey supplier IFRA/allergen limits "
    "(oakmoss, jasmine, fir).",
)

ENTRY = "\n".join(LINES) + "\n"


def output_dir() -> Path:
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"
    return Path(chosen)


def main() -> None:
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
