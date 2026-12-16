import os

ENTRY = """Mahogany Teakwood, Inspired-By Kitchen Candle
An original blend from the public notes only, not the proprietary formula. One 250 ml jar, ~75 mm across.

- 200 g soy wax flakes
- 16 g fragrance oil (8% load): 7 g mahogany, 5 g black teakwood, 2.5 g dark oak, 1.5 g frosted lavender
- 1 CD 12 cotton wick, sticker tab

Woods lead: mahogany rich, teakwood dry and dark, oak deep underneath; lavender is a cool frost on top, never soapy.

1. Stick the wick dead-centre in the clean, warmed jar; hold upright with a peg across the rim.
2. Melt the wax in a jug set in simmering water to 75°C, never over direct heat.
3. Off the heat, cool to 65°C, add all 16 g fragrance, stir slowly 2 minutes to bind it without bubbles.
4. Pour at about 60°C, leaving 1 cm headspace. Cool undisturbed 24 hours, then lid.
5. Cure 10 days before lighting, so the woods round out and lavender settles in.

Safety: trim wick to 5 mm before each burn, burn at most 4 hours on a heatproof surface, never unattended.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
