# Abandoned Camp

**Status:** An older activation prototype is implemented; the revised starting design
below is not yet implemented (definitions in `research/progression/00-mechanics.toml`).
The [camp preview](camp-preview.html) shows the current island template and an example
of the proposed restoration; it distinguishes the current and planned chest contents.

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

## Planned Build and Activation

- Break the extinguished campfire to recover charcoal, craft and place a replacement lit
  campfire at the campsite, and place a crafting table. No cobblestone, furnace, upgraded
  floor, or other restoration materials are required.
- The first successful restoration awards one lava bucket, one ice block and one oak
  sapling in the camp chest. The chest starts empty.
- The award must be delivered exactly once without overwriting existing chest contents,
  even when the chest is missing or full at activation or the world is reloaded.
- The restored camp continues to restock small amounts of sticks, apples and oak saplings.
  Full vanilla camp loot and crop starts are not part of this design.

The original campfire yields two charcoal when broken normally. The replacement needs
three logs, three sticks, and one charcoal; the crafting table also needs planks. The
starting island must provide enough wood or a reliable sapling before it is exhausted.

## Current Prototype

The current in-game prototype uses the campfire itself as the anchor:

- Place a lit campfire last, at the same height and within one block on each horizontal
  axis of the original campsite position, to start validation.
- The campfire must be lit and stand on a 5-block cobblestone cross one level below:
  the block directly under it plus cobblestone in all four cardinal directions.
- The 5x5 area one level below the campfire must be full solid blocks. Dirt, grass,
  cobblestone, and mossy cobblestone are valid.
- Within the 5x5 area centered on the campfire, the player must place a crafting table
  and a furnace. A single chest is optional for activation but needed for supplies.
- A completed camp activates once; a campfire outside the allowed area does not activate it.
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

The existing prototype checks the footprint around the campfire anchor and starts with lava
and ice already in the chest. It does not yet implement the planned requirements or reward,
and does not restock the full vanilla camp barrel and common-chest tables.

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
- Bone meal flowers and grass.
- Fishing.
- Copper from zombies drowned into drowned.

## Related Notes

- [[research/Structures]]
- [[research/structures/mineshaft]]
- [[research/structures/trail-ruins]]

## Open Questions

- Restock timing and trigger: daily timer, sleeping in the straw bed, or a vault-style key?
- Bone meal flowers on grass need `minecraft:flower_plains` in `plains.json`. Its feature list
  is currently empty, so bone meal would only grow grass. Is that intended?
- Copper reaches tier 0 through drowned. That puts lightning rods,
  charged-creeper heads and copper golems very early. Is this acceptable?
- How close to the original campsite must the replacement campfire and crafting table be?
- How should the one-off reward be safely delivered if the chest is full or missing?
- Verify the falling-water and bone-meal route in a clean world.
