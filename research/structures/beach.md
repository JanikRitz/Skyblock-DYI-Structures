# Beach and Shallow Ocean

**Status:** Implemented in the datapack and covered by `python tools\gametest.py`; not yet
playtested by hand. See the [generated blueprint](beach-preview.html) for the exact layers.

## Progression Role

Tier 1 main-line milestone for sand, glass, gravel, clay, sugar cane, kelp and basic aquatic
mobs. Clay is what makes bricks and terracotta, and so [[research/structures/trail-ruins]],
possible on the main line.

## Build

A pond with a shore along one side and a small dock. The smallest beach needs 30 cobblestone for
the shore and seabed, 6 planks, 2 fences, 1 barrel, 12 water bucket placements and any blocks as
banks. No dirt is needed.

| Measure | Smallest | Largest |
| --- | --- | --- |
| Water, along the shore | 5 | 14 |
| Water, out to sea | 3 | 6 |
| Water depth | 3 | 5 |
| Shore, away from the water | 3 | 6 |

Each measure can be chosen freely. The dock keeps its size of two by three planks, but may stand
anywhere along the shore, with its two fences on either side of the barrel.

- **The banks are free.** Side, back and front walls are not checked, so they can be terrain, leaves,
  a slope or a waterfall. Solid blocks inside the measured pond also count as banks, which allows
  rounded corners and sloping sides.
- **The depth below the dock sets the ground level.** Only ground at this level with water above it
  must be cobblestone and erodes. At least 15 blocks of water, the size of the smallest pond, must
  reach this level.
- **At least three layers of water are required.** Cod, salmon and squid only spawn in water that
  has water directly above and below it.
- **The water surface must be between y=51 and y=64.** They also need y=50 to 63, because the
  sea level is 63. The starting island is in this range; a sky platform is not.
- **Supports are optional.** Sand and gravel need something solid below. Where it is missing, the
  sea places a cobblestone before it erodes the block above. The first version skipped such
  blocks silently, so a shore without supports only eroded in its first row.

## Activation

Restore the camp first. The barrel on the end of the dock may be placed last, or as soon as the
dock stands: an unfinished beach reports what is missing in chat, keeps marking the missing
blocks, and activates by itself once it is complete. Breaking the barrel ends the preview. Other
barrels stay silent. A pond at the wrong height is refused with its own message, because no fish
could spawn there.

The barrel measures the pond in a straight line to each side, up to the first solid block. Where
there is no bank, the first shore row gives the width unless the water continues past it, and the
water itself gives the length. A longer pond without a back bank should therefore be filled before
the barrel is placed.

On activation:

1. The barrel receives one sugar cane and one kelp (once per world).
2. Two turtles arrive on the shore (once per world), like the first pair of a pasture.
3. The area becomes a custom `skyblock:beach` biome with cod, salmon, squid and turtles, plus
   the starter island's four hostile mobs.
4. A marker starts the erosion. It pauses while the dock or the water is damaged and resumes
   after the repair. Kelp and seagrass in the pond are fine. Breaking the barrel ends it; a new
   barrel reactivates the beach without a second reward.

## Erosion

The sea grinds **cobblestone**, not dirt as first proposed. Dirt is limited to the island's 78
blocks, so sand made from dirt would be finite. Cobblestone comes from the generator.

Every **30 seconds** a wave advances one random shore cell and one random seabed cell by a step.
Every 30 cells of shore or seabed add another step, so the largest beach moves three of each.

- Shore: cobblestone becomes sand.
- Seabed: cobblestone becomes gravel or clay, half each.
- A dug-out cell heals back to cobblestone, as in the mineshaft.

The first version made a step every five seconds. Playtesting found that hectic: a small beach
refilled as fast as it could be dug out. Simulated sand per hour of loaded time; the seabed gives
about the same amount, half gravel and half clay:

| Beach (width by shore or length) | Harvested every 10 minutes | 20 minutes | 30 minutes |
| --- | --- | --- | --- |
| 5 by 3 | 45 | 35 | 28 |
| 8 by 4 | 92 | 72 | 57 |
| 14 by 6 | 153 | 133 | 116 |

The trail ruins need 74 clay blocks, or 33 with mud brick walls. An 8 by 4 seabed harvested every
20 minutes gives them in about two hours, or one.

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

### Implementation

- Example layouts, the checks for every size and the `skyblock:beach` biome:
  `tools/site_datapack.py`. The checks measure the pond and use local coordinates.
  Blueprint: `tools/site_previews.py`.
- Hand-written entry points: `skyblock_datapack/data/skyblock/function/beach/`.
- The biome is custom: an existing world must be closed and reopened once before the first beach
  is activated. Placing the barrel again applies the biome later. The region has a margin of a few
  blocks, because the game blurs biome borders; it replaces a pasture biome within that margin.
- A beach built before the variable size keeps working as a 5 by 3 beach. Placing its barrel again
  measures it anew.
- Advancements: Seaside Plans and The Sea Returns, both shared.

## Tested and Untested

The GameTest places the barrel as a survival player and covers the smallest, a medium and the
largest size, all rotations, docks at both ends and in the middle, the lowest and highest allowed
surface, irregular banks and no banks at all, incomplete, too small, too wide and too high ponds,
missing supports, the preview, the full erosion
of every cell, digging and regrowth, damage and repair, single rewards, `/reload` and late joiners. An earlier experiment (`research/Experiments.md`) checked the vanilla spawn rules,
seagrass, and turtles staying for two minutes.

Not tested: actual natural fish spawning rates in so small a pond, turtles staying over
longer times, and the biome region next to a pasture (the later `/fillbiome` wins).

## Decisions

- Renewable dirt from the Beach on is welcome.
- Gathering should be calm: slow enough to build something else meanwhile, with larger beaches as
  the way to more.

## Related Notes

- [[research/Structures]]
- [[research/structures/trail-ruins]]
- [[research/structures/warm-ocean]]
- [[research/structures/deep-ocean]]
- [[research/structures/mangrove-swamp]]
- [[research/structures/desert]]
