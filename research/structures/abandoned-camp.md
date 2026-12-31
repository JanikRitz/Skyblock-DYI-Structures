# Abandoned Camp

**Status:** Implemented (definitions in `research/progression/00-mechanics.toml`).
The [camp preview](camp-preview.html) shows the island template and an example
of the restoration.

## Progression Role

The starting island is a broken vanilla 26.3 abandoned camp: the white wool stair tent on oak
fences, an extinguished campfire, an empty chest and a red cushion next to a small oak tree.
Restoring the camp is the first mandatory milestone (tier 0, main line). A hidden copper cache
under the camp is an optional tier-2 extension.

The Overworld is a fixed `plains` biome, so night spawning follows `plains.json`. The intended
starter-island spawns are only zombie, skeleton, spider and creeper. Vanilla plains also spawns
slimes (in slime chunks), witches, endermen, zombie villagers, zombie-horse riders, the passive
plains animals, bats and glow squid. These should be removed from `plains.json` and come from
later biome, structure or End unlocks such as `pasture`.

## Build and Activation

- Break the extinguished campfire to recover charcoal, then place a replacement lit
  campfire last, at the same height and within one block on each horizontal axis of the
  original position. Placing it starts validation; no other placement does.
- The 5x5 area centred on the campfire, at its height, needs a crafting table, a red
  cushion (the one by the tent counts) and exactly one single chest with at least three
  free slots. No floor, cobblestone or furnace is required.
- A completed camp activates once and awards one lava bucket, one ice block and one oak
  sapling in the chest, which starts empty. Because activation requires room in the chest,
  the award cannot be lost and existing contents are kept.
- The restored camp continues to restock small amounts of sticks, apples and oak saplings.
  Full vanilla camp loot and crop starts are not part of this design.
- Camps restored with the earlier prototype do not receive the award retroactively.

The original campfire yields two charcoal when broken normally. The replacement needs
three logs, three sticks, and one charcoal; the crafting table also needs planks. The
starting island must provide enough wood or a reliable sapling before it is exhausted.

## Supply Restocks

- Each restock independently has a 90% chance of one to three sticks, a 35% chance of
  one or two apples, and a 10% chance of one oak sapling. Restocks run every 6000 game
  ticks (five minutes at 20 ticks per second) while the camp is loaded and restored.
- Only the chest position verified at activation restocks; extra chests never receive supplies.
  If that chest is removed, supplies pause until a single chest is placed back at the same
  position. A double chest cannot restock.
- For camps activated before chest binding was introduced, the first restock binds the chest
  only if exactly one single chest is in the 5x5 area. Otherwise, a nearby player is told to
  leave exactly one single chest there.

The vanilla camp has a tent piece and a campsite piece. The `campsite_default_*` pieces use a
campfire, a chest or barrel, cobblestone and mossy cobblestone walls, cushions, dirt paths,
gravel, and sometimes a small farmland patch with carrots, potatoes or pumpkins. The tent pieces
use about 40-55 white wool stairs, 8 biome fences, straw beds, barrels, a crafting table and
sometimes a cauldron.

The restored camp does not restock the full vanilla camp barrel and common-chest tables.

## Rewards and Unlocks

- **Restored camp (tier 0, main):** one lava bucket, one ice block and one oak sapling,
  then small amounts of sticks, apples and oak saplings on a cooldown. There is no
  full camp-loot table or crop patch reward.
- **Hidden cache (`abandoned_camp_cache`, tier 2, optional):** bury an oxidized copper chest and
  an oxidized copper lantern under the camp, next to cobblestone or mossy cobblestone walls. It
  then restocks slowly from `chests/abandoned_camp_secret_chest`: a diamond or potions, iron, gold
  and copper ingots, iron gear and explorer maps. It is gated to tier 2 because of the diamonds
  and gold. The cache also provides the abandoned camp map, which would otherwise be
  unavailable after removing the initial camp loot. How to populate a usable map with
  vanilla camp generation disabled needs testing. The oxidized chest comes from the copper
  oxidation process.

The other tier-0 basics are universal processes, not camp rewards:

- Water from the awarded ice; bone meal can convert full-height falling water to a
  seagrass-contained source. Rain filling a cauldron is another route.
- Cobblestone, stone and obsidian generators.
- Oak trees, plus bee nests when saplings grow near flowers.
- Bone meal grass. Flowers need the pasture biome from the first animal pen.
- Fishing.
- Copper from zombies drowned into drowned.

## Related Notes

- [[research/Structures]]
- [[research/structures/mineshaft]]
- [[research/structures/trail-ruins]]

## Open Questions

- Restock timing and trigger: daily timer, sleeping in the straw bed, or a vault-style key?
- Copper reaches tier 0 through drowned. That puts lightning rods,
  charged-creeper heads and copper golems very early. Is this acceptable?
- Verify the falling-water and bone-meal route in a clean world.
