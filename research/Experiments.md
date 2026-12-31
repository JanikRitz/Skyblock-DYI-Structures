# Experiments

## Mineshaft and first village (Java 26.3, GameTest server)

Command: `python tools/gametest.py`. A mock survival player places each lodestone and door
on the block its crosshair hits.

Observed:

- The rotated `^` offsets of the mineshaft check are block-exact for both tunnel axes and for
  three modules in a row.
- Raycasting to the new lodestone in 0.25-block steps missed 15 of 125 placements, because the
  crosshair may only clip a corner of the block. Steps of 0.02 missed none.
- A damaged mine did not reactivate after repair once its shell contained ore. It now does.
- Re-validating nine mineshaft modules takes 0.1 to 0.4 ms, once per second.
- With `minecraft:acquirable_job_site` reduced to four job sites, unemployed villagers ignore
  the other nine. With the vanilla tag, the same test yields armorers, librarians and others.

Decisions: use 0.02-block raycast steps for placed anchors, and lock professions with the tag
instead of resetting villagers.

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
