# Experiments

## Animal pastures (Java 26.3, GameTest server)

Command: `python tools/gametest.py`. It runs `net.minecraft.gametest.Main` from the
installed client jar against a copy of the pack, so no server jar is needed. A mock
survival player places the final gate of each pen.

Observed:

- A water source in a bottom stair whose open side faces a dry fence, with upright
  trapdoors on both sides, does not flow out, in all four rotations.
- A 2 by 4 pen with two gates holds a summoned pair of every species, including horses.
- With empty biome features, bone meal grows no flowers. A custom biome with
  `minecraft:flower_plains`, applied with `/fillbiome`, restores them.

Decisions: use the custom `skyblock:pasture` biome for flowers, and keep the checks
generated from the progression layouts.
