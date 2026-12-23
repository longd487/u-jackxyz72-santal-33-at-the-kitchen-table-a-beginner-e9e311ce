import os

TEXT = """Santal 33 at the Kitchen Table — 100 g batch, ~15% strength

Weigh (0.01 g scale) into a dark glass bottle:
perfumer's alcohol 95% 82 g, distilled water 2 g, glycerin 1 g,
ambroxan 2 g, Iso E Super 1.5 g, sandalwood oil 6 g, cedarwood oil 2 g,
orris (iris) butter 0.5 g, cardamom oil 0.8 g, violet leaf absolute 0.4 g,
leather accord 1 g, cypriol (papyrus) oil 0.8 g. Total 100 g.

Steps: 1) Dissolve ambroxan and orris butter in the alcohol, shaking
with the cap on (warm in your hands, never over flame).
2) Add remaining oils, then glycerin and water; shake 1 minute.
3) Macerate 14 days in a dark cupboard, shaking daily — cardamom and
violet soften into creamy sandalwood and leather.
4) Chill overnight, coffee-filter into a spray bottle,
cure 48 hours before first wear.

Safety: patch-test inside the elbow, wait 24 hours, stop if red or
itchy. Avoid eyes, broken skin and children. Flammable: keep from heat
and flame. Check suppliers' IFRA limits before use.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(len(TEXT))


if __name__ == "__main__":
    main()
