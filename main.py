"""Kitchen Perfumery: An Inspired-By Black Opium Recipe.

Writes the beginner DIY perfume recipe (at most 1000 characters) to
entry.txt in the output directory.
"""

import os

# Built only on the publicly known Black Opium notes: black coffee and
# vanilla as the warm gourmand heart, jasmine and orange blossom as the
# white-flower layer, pear and pink pepper for the bright opening, and
# patchouli with cedar as the woody base. Amounts total 25.00 g, about
# 30 ml of eau de parfum at roughly 15% fragrance concentrate.
TEXT = """Inspired-by Black Opium, ~30 ml eau de parfum (25.00 g total)
Use perfume-grade oils/absolutes; check each supplier's IFRA skin limit, diluting any material above it. Weigh on a 0.01 g scale into a clean glass bottle:
Perfumer's alcohol (190-proof): 21.15 g; black coffee absolute: 0.75 g; vanilla absolute: 1.00 g; jasmine absolute: 0.50 g; orange blossom absolute: 0.42 g; pear fragrance oil: 0.38 g; pink pepper oil: 0.12 g; patchouli oil: 0.38 g; cedarwood oil: 0.30 g.
Mixing: add patchouli, cedar, vanilla, coffee, then jasmine, orange blossom, pear and pink pepper. Add alcohol, cap, shake 1 minute. Macerate dark and cool 3-4 weeks, shaking briefly daily in week 1 as the coffee-vanilla warmth rounds out. If cloudy, rest 2 days, then decant or coffee-filter into a spray bottle and label the date.
Safety: patch-test a drop on the inner elbow, wait 24 hours before wearing; stop if red or itchy. Keep off broken skin, away from eyes and flames (alcohol is flammable)."""

assert 1 <= len(TEXT) <= 1000 and TEXT.strip(), "recipe must be 1-1000 chars"


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
