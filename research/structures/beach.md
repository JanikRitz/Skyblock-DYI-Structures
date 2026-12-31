# Beach and Shallow Ocean

**Status:** Design agreed; not in the datapack yet. See the [draft blueprint](beach-preview.html)
for the exact layers (regenerate with `python tools/draft_previews.py`).

## Progression Role

Tier 1 main-line milestone for sand, glass, gravel, clay, sugar cane, kelp and basic aquatic
mobs. Clay is what makes bricks and terracotta, and so [[research/structures/trail-ruins]],
possible on the main line.

## Build

A pond of 5 by 3 water, three blocks deep, with a 5 by 3 shore and a two-wide dock:
30 cobblestone for the shore and seabed, 43 solid blocks for the pond walls, 25 for the
supports, 6 oak planks, 2 oak fences, 1 barrel and 12 water bucket placements. The fences
stand on the dock's outer edge, level with the barrel. No dirt is needed.

- **Three layers of water are required.** Cod, salmon and squid only spawn in water that has
  water directly above and below it.
- **The water surface must be between y=51 and y=64.** They also need y=50 to 63, because the
  sea level is 63. The starting island is in this range; a sky platform is not.
- **Supports are not checked.** The shore and the seabed need something solid below, or sand and
  gravel would fall into the void. Any block works, including the terrain of the island. A cell
  without support simply does not erode, so nothing is lost and the rest keeps working.

## Activation

Restore the camp first, then place the barrel on the end of the dock last. As for the village
door, all four rotations are checked, and a mostly finished pond reports what is missing. A
pond at the wrong height gets its own message.

On activation:

1. The barrel receives one sugar cane and one kelp (once per world; it needs two free slots).
2. Two turtles arrive on the shore (once per world), like the first pair of a pasture.
3. The area becomes a custom `skyblock:beach` biome with cod, salmon, squid and turtles, plus
   the starter island's four hostile mobs.
4. A marker starts the erosion and stops it while the build is damaged, like the mineshaft.

## Erosion

The sea grinds **cobblestone**, not dirt as first proposed. Dirt is limited to the island's 78
blocks, so sand made from dirt would be finite. Cobblestone comes from the generator.

Every five seconds, one random shore cell and one random seabed cell advance a step:

- Shore: cobblestone becomes sand.
- Seabed: cobblestone becomes gravel or clay, half each.
- A dug-out cell heals back to cobblestone, as in the mineshaft.
- A cell only becomes sand, gravel or clay if the block below is not `#minecraft:replaceable`.

Simulated yield per hour of loaded time for one beach:

| Harvested every | Sand | Gravel | Clay blocks |
| --- | --- | --- | --- |
| 5 minutes | 166 | 82 | 83 |
| 10 minutes | 90 | 45 | 45 |
| 20 minutes | 45 | 22 | 23 |

The trail ruins need 74 clay blocks, so about 1 hour 40 minutes at the middle rate, or half
that with mud brick walls.

**Decided: dirt becomes renewable here.** Two dirt and two gravel craft into four coarse dirt,
which a hoe turns into dirt. Any renewable gravel allows this. The dirt budget therefore only
constrains the game before the Beach, which makes this the milestone for expanding the island.

## Rewards and Unlocks

- Sand, gravel and clay (slow conversion), sugar cane, kelp and seagrass.
- Mobs: turtle, cod, salmon, squid. Turtle eggs and scutes follow from breeding.
- Bone meal on submerged blocks grows seagrass.
- Required for the tier-2 village professions.

No drowned spawn here: natural ones can carry tridents, which the model first allows at tier 2.
Zombies held under water still convert and supply the copper for a brush.

## Tested and Untested

Tested on the Java 26.3 GameTest server (`research/Experiments.md`): filling with 12 buckets,
no leaks, converted blocks stay in place, unsupported cells are skipped, vanilla spawn rules at different heights, seagrass,
and turtles staying for two minutes.

Not tested: actual natural fish spawning rates in so small a pond, turtles staying over
longer times, and the biome region next to a pasture (the later `/fillbiome` wins).

## Decisions

- Renewable dirt from the Beach on is welcome.
- The yields above are the starting values: gathering should be neither a struggle nor trivial.

## Open Question

- Should a beach at the wrong height still count for the milestone if no fish can spawn?

## Related Notes

- [[research/Structures]]
- [[research/structures/trail-ruins]]
- [[research/structures/warm-ocean]]
- [[research/structures/deep-ocean]]
- [[research/structures/mangrove-swamp]]
- [[research/structures/desert]]
