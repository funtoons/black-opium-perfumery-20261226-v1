"""Kitchen Perfumery: Black Opium-inspired recipe (deterministic, stdlib only)."""
import os

ENTRY = (
    "Midnight Roast, 30.00g eau de parfum (17% concentrate). Weigh: perfumer's "
    "alcohol 24.90g, coffee absolute 1.00g, vanilla absolute 1.50g, jasmine "
    "sambac absolute 0.50g, orange blossom absolute 0.40g, pear accord 0.40g, "
    "pink pepper oil 0.15g, patchouli oil 0.50g, cedarwood oil 0.35g, benzoin "
    "resinoid 0.30g. Stir benzoin, patchouli and cedar into the alcohol until "
    "clear; add coffee and vanilla, then the florals, pear and pink pepper "
    "last. Seal in dark glass, macerate 14 days in a cool cupboard, shaking "
    "daily; chill 24 hours, filter, cure 7 more days, then bottle and label "
    "with the date. Patch-test one drop inside the elbow for 24 hours; stop if "
    "it itches or burns, keep off broken skin and eyes, use cosmetic-grade "
    "materials within supplier limits, spray skin not pale cloth (vanilla can "
    "stain), and keep away from flame. No sugar, no milk: the coffee stays "
    "dark and bitter, the vanilla only softens its edges — first it bites, "
    "then it apologises."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        target = "/output/entry.txt"
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY)


if __name__ == "__main__":
    main()
