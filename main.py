#!/usr/bin/env python3
"""Kitchen Candle: An Inspired-by Mahogany Teakwood Recipe.

Writes the entry text to entry.txt in the output directory.
The blend is original, built only from the public notes: rich mahogany,
black teakwood, dark oak and frosted lavender.
"""
import os
from pathlib import Path

TEXT = (
    "Inspired-by Mahogany Teakwood candle (one 200 g jar, original blend from the public notes)\n"
    "You need: soy wax 182 g, fragrance oil 18 g (9% load: mahogany 6 g, black teakwood 5 g, "
    "dark oak 4 g, frosted lavender 3 g), one CD-12 cotton wick (about 1 g), a heatproof jar "
    "and a thermometer.\n"
    "1. Stick the wick to the jar's center. Melt the wax in a double boiler to 80 C, stirring "
    "now and then; never heat wax over direct flame.\n"
    "2. Off the heat, cool to 65 C, add all 18 g of fragrance oil and stir slowly for 2 minutes "
    "so the wood notes bind instead of floating.\n"
    "3. At 55 C pour slowly down the jar's side, keep the wick centered with a clothespin, and "
    "leave it untouched 24 hours.\n"
    "4. Cure 7 days before lighting; trim the wick to 5 mm. First burn: let the melt pool reach "
    "the edges, about 2 hours.\n"
    "Safety: burn on a heatproof surface away from drafts and curtains, never unattended, and "
    "stop when 1 cm of wax remains."
)
MAX_CHARS = 1000


def main() -> None:
    text = TEXT.strip()
    # Gate: 1..1000 characters of UTF-8 text.
    assert 0 < len(text) <= MAX_CHARS, len(text)
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
