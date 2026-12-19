#!/usr/bin/env python3
"""Five-Minute Mug Cake, in Grams (114/120 words, every ingredient weighed)."""
import os

TEXT = (
    "Use a straight-sided 350-ml mug. Whisk 30 g all-purpose flour, 8 g "
    "unsweetened cocoa powder, 20 g sugar, 1 g baking powder, and 0.5 g fine "
    "salt. Add 45 g milk, 12 g neutral oil, and 1 g vanilla extract. Stir "
    "for 20 seconds, scraping the bottom and corners until no dry flour "
    "remains. Microwave uncovered at 800 W for 75 seconds. The top should "
    "look set, while the center remains slightly damp. Rest 60 seconds in "
    "the mug before eating. For a 1000-W microwave, cook 60 seconds. Keep "
    "the batter below halfway to prevent overflow. The 45 g milk plus 12 g "
    "oil suits 38 g flour-and-cocoa solids, producing a moist, tender crumb."
)


def main() -> None:
    # Self-check: word/char gates, exact grams, mug size, wattage, seconds.
    assert len(TEXT.split()) < 120, len(TEXT.split())
    assert 1 <= len(TEXT) <= 800, len(TEXT)
    for anchor in ("350-ml", "30 g", "45 g milk", "800 W", "75 seconds"):
        assert anchor in TEXT, anchor
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")
    print(TEXT)


if __name__ == "__main__":
    main()
