# Trail Ruins

**Status:** Design agreed in outline; not in the datapack yet. See the
[draft blueprint](trail-ruins-preview.html) for the exact layers (regenerate with
`python tools/draft_previews.py`).

## Progression Role

Tier 1 main-line archaeology milestone and the first large use of the Beach's clay. Its
completion is required for the Dripstone Cave. It is meant to run in the background while the
player builds out the island, not to be waited for.

## Vanilla Model

According to the [wiki](https://minecraft.wiki/w/Trail_Ruins) and the 26.3 structure files, every
trail ruin has a central tower of stained and glazed terracotta, rooms of mud bricks and
terracotta next to it, and a main road of cobblestone, stone and stone bricks, all buried in
gravel, dirt and coarse dirt. This build keeps one small example of each:

| Part | Vanilla pieces | Here |
| --- | --- | --- |
| Tower | `tower_1` and `tower_top_1`: 5 by 5, corner pillars with buried arches, a glazed band, a broken terracotta top | Same order of layers, 5 high instead of 13 |
| Room | `tower/one_room_1`: brick walls, terracotta above, a loom in the gravel | 3 by 3 inside, sharing the tower's wall; the front wall is broken |
| Road | `road_section_*` | 9 by 3, with two gravel heaps |

## Build

| Blocks | Amount | Costs |
| --- | --- | --- |
| Mud bricks or bricks, mixed freely | 41 | one dirt or one clay block each |
| Terracotta, any colour | 21 | 21 clay blocks |
| Glazed terracotta, any colour | 12 | 12 clay blocks and 2 dyes, smelted twice |
| Road: cobblestone, stone or stone bricks | 27 | - |
| Buried arches: gravel, coarse dirt or dirt | 12 | - |
| Dig sites: gravel | 19 | - |
| Loom | 1 | - |

All walls in bricks take 74 clay blocks and about 210 smelts (27 coal). The flowers of the first
pasture supply the dyes. The drawn colours are those of the vanilla `tower_1`: blue, red and
yellow.

**Supports are not checked.** The blocks below the walls and inside the tower may be anything
solid, including the island itself. Gravel needs them, or it falls.

The brush is not checked, but nothing can be collected without one. It needs a feather (chicken)
and a copper ingot (drowned, from zombies held under water).

## Activation

Complete the Mineshaft and the Beach first, then place the loom in the middle of the room last.
Checks, reports and rotations work as for the village. Looms placed elsewhere, for example for a
shepherd, stay silent. Two dig-site blocks turn suspicious immediately, so the player sees what
the ruin does.

## Dig Sites

Every **120 seconds** the ruin buries one find, two thirds from `archaeology/trail_ruins_common`
and one third from `archaeology/trail_ruins_rare`, the 6 to 3 ratio of the vanilla rooms:

- A rare find goes into one of the 8 gravel blocks around the loom. As in vanilla, only rooms
  have rare finds.
- A common find goes into any of the 19 dig sites: the room, the top of the tower or the road.
- If the picked block is already suspicious, missing or unsupported, nothing happens.

Brushing returns the block to gravel, so the site renews itself without new materials. Breaking a
suspicious block destroys the find, as in vanilla. Finds pile up for a while when the player is
busy elsewhere nearby:

| Brushed every | Finds per hour | Hours until all 12 rare finds |
| --- | --- | --- |
| 10 minutes | 27 | 4.4 |
| 20 minutes | 23 | 5.3 |
| 30 minutes | 20 | 6.4 |

## Rewards and Unlocks

Brushing uses the vanilla tables: emeralds, clay, dyes, candles, stained glass panes, the burn,
danger, friend, heart, heartbreak, howl and sheaf sherds, the host, raiser, shaper and wayfinder
trim templates and the Relic disc. Decorated pots follow. The site gives less than one emerald
per hour, so it does not replace villagers.

## Tested and Untested

Tested on the Java 26.3 GameTest server (`research/Experiments.md`): all 19 dig sites hold
suspicious gravel, give their find when brushed and return to gravel; the tables give all 31
common and 12 rare finds. A walk through the layout with one-block steps reaches every dig site.

Not tested: brushing by hand, and how the copper route feels at tier 1.

## Open Question

- Should several ruins be allowed to run at once? As with the mineshaft, each would add its rate.

## Related Notes

- [[research/Structures]]
- [[research/structures/beach]]
- [[research/structures/mineshaft]]
- [[research/structures/trial-chambers]]
