import os

TEXT = """Vanilla-Coffee Room Scent (simmer pot, room use only)
Weigh: 500 g water, 30 g coarse ground coffee, 20 g brown sugar, 6 g vanilla extract, 2 g cinnamon stick, 1 g fine salt, 40 g orange peel.
1) Add all to a small saucepan; bring just to a simmer, never a rolling boil.
2) Hold at the lowest simmer 20 minutes, topping up with 100 g hot water if it drops by half.
3) Strain into a heatproof bowl; set where air moves, away from skin, pets and flames.
Scent: warm espresso softened by vanilla and caramel sugar, with a bright orange lift — like a café at closing time.
Safety: room scent only; do not apply to skin or drink; discard after 24 hours."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
