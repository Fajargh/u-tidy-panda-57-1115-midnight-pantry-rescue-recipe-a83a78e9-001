"""Midnight pantry rescue recipe card.

Writes the entry to /output/entry.txt and prints it.
"""

from pathlib import Path

ENTRY = """MIDNIGHT GARLIC-CHILLI OIL NOODLES (serves 1, 10 minutes)
Ingredients: 90 g spaghetti or instant noodles; 2 tbsp neutral oil; 3 garlic cloves, thinly sliced; 1 tsp chilli flakes; 1 tbsp soy sauce; 1 tsp sugar; 1 tsp vinegar or lemon juice; 2 tbsp hot noodle water; optional: 1 egg, frozen peas, or canned tuna.
Method:
1. Boil noodles in well-salted water until shy of done; reserve a mug of the cooking water, then drain.
2. Meanwhile, warm the oil on low heat and fry the garlic 2-3 minutes until pale gold, never brown.
3. Off the heat, stir in chilli flakes, soy sauce, sugar and vinegar; it should sizzle.
4. Add noodles plus 2 tbsp hot noodle water (a 1:1 gloss, not a soup) and toss 30 seconds until shiny and coated. Fold in a fried egg, peas or tuna if using.
Pro tip: Bloom the chilli in warm, not smoking, oil — you get fragrance and warmth instead of bitterness, and the starchy water makes the sauce cling like a restaurant glaze."""

MIN_CHARS = 600
MAX_CHARS = 1000


def main() -> None:
    text = ENTRY.strip()
    assert MIN_CHARS <= len(text) <= MAX_CHARS, f"entry is {len(text)} chars"
    out_dir = Path("/output")
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
    except OSError:
        out_dir = Path("output")
        out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")
    # Card targets 600-950 chars, safely under the strict 1000 cap.
    print(text)


if __name__ == "__main__":
    main()
