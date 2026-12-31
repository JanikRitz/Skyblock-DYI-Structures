# Experiments

## Beach and Trail Ruins drafts (Java 26.3, GameTest server)

One-off test of the layouts now in `tools/site_datapack.py`, on a disposable pack copy.

Observed:

- Four water buckets per layer fill the 5 by 3 by 3 pond with 45 sources; nothing leaks.
- Sand, gravel and clay set by command stay in place on their solid support. With four supports
  removed and the condition `unless block ~ ~-1 ~ #minecraft:replaceable`, exactly those four
  cells were skipped and nothing fell.
- All 19 dig sites of the ruin hold suspicious gravel, and brushing returns each to gravel.
- Vanilla spawn rules, evaluated for a sea level of 63: cod, salmon and squid can spawn in the
  middle water layer with the surface at y=62 and y=64, but not at y=65 or y=150. Turtles can
  spawn on the sand up to y=65, not at y=150. The test world's own sea level is -63, so natural
  spawning cannot be observed there.
- Bone meal grows seagrass on the seabed. Two turtles stayed on each beach for two minutes.
- `suspicious_gravel{LootTable:"minecraft:archaeology/trail_ruins_common"}` set by command gave
  all 31 common finds in 400 brushings, the rare table all 12. The block always became gravel.

After the implementation, `python tools/gametest.py` measured about 2 ms per pulse for five
beaches including the largest size, and 0.15 ms for four ruins, every five seconds.

- `/fillbiome` on exactly the pond left some of its edge blocks in the old biome, because the game
  blurs biome borders. A margin of three blocks fixes that.
- Block conditions at unloaded positions never succeed in either form (`if` or `unless`), so a
  partly unloaded beach does not count as damaged.

Decisions: require the pond near sea level, award the first turtles directly, and set suspicious
gravel with its loot table by command.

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
