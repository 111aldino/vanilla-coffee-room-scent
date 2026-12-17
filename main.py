import os

ENTRY = """Velvet Counter Simmer
Lightly crush 2 tbsp whole coffee beans until just cracked, not ground. Bruise a 5 cm strip of orange peel (peel only, no white pith) with the back of a spoon. Add both to 750 ml water with 1 tbsp vanilla sugar, 1 tsp cocoa powder and 1/4 tsp ground cardamom. Simmer uncovered on the lowest heat for 25 minutes, never boiling; top up with 100 ml hot water after 15 minutes. Rest 5 minutes off the heat, then leave uncovered in the room; re-warm once for 10 minutes to refresh. Room scent only: never apply to skin. Warm espresso melts into vanilla custard, cocoa adds dry depth, cardamom a green spice thread, and orange lifts the top like light through a hotel lounge after dessert."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
