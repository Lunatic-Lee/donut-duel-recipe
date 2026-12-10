ENTRY = """Glazed Yeast Donuts (makes 12)

Dough: 500g (4 cups) flour, 240ml (1 cup) whole milk warmed to 43C/110F, 7g (2 1/4 tsp) active dry yeast, 50g (1/4 cup) sugar, 1 tsp salt, 2 large eggs, 60g (4 tbsp) butter, melted, 1 tsp vanilla.

1. Stir yeast and 1 tsp of the sugar into warm milk. Rest 10 min until foamy; no foam = dead yeast.
2. Mix in eggs, butter, vanilla, sugar, salt, then flour. Knead 6-8 min until smooth, slightly tacky.
3. Cover, rise 1-1.5 hrs until doubled. Roll 1.2cm (1/2 in) thick; cut 8cm rings, 2.5cm holes. Rest 30 min until puffy; poke test: dent springs back slowly.
4. Heat 5cm vegetable oil to 175C/350F (use a thermometer). Fry 2-3 at a time, 60-90 sec a side, till golden. Under 175C they soak up oil; over 190C they burn outside, raw inside. Drain on a rack.

Glaze: whisk 180g (1 1/2 cups) sifted powdered sugar, 3 tbsp milk, 1 tsp vanilla, pinch of salt. Dip warm donuts, add sprinkles, set 10 min.

Tip: let oil return to 175C between batches; re-roll scraps once."""


def main():
    import os

    assert ENTRY, "ENTRY must not be empty"
    assert 1 <= len(ENTRY) <= 1000, f"ENTRY must be 1-1000 chars, got {len(ENTRY)}"
    ENTRY.encode("utf-8")

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        back = f.read()
    assert back == ENTRY, "round-trip mismatch"

    print(ENTRY)
    print(f"---\nCharacters: {len(ENTRY)}")


if __name__ == "__main__":
    main()
