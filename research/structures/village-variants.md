# Village Variants

**Status:** Candidate biome-seed design (see `research/progression/10-overworld-biomes.toml`)

## Progression Role

Villages and biome unlocks provide villager variants, trades, and renewable resources.

## Build and Activation

**First villagers (tier 1, main).** Vanilla villages generate with their villagers, while
curing a zombie villager needs a golden apple and weakness, which comes too late. The player
therefore builds a plains-style house (cobblestone base, oak frame, glass panes, door, two
beds), a farm plot with a composter and a meeting point. On validation the datapack places a
bell and spawns two unemployed villagers whose type follows the local biome region. Only the
farmer, fisherman, shepherd and fletcher professions are unlocked; a villager that claims a
locked job site has its profession reset before its first trade. Breeding works as in
vanilla.

**Full village (tier 2, main).** At least five houses with beds, the bell, and job-site
workshops (lectern, smithing table, blast furnace, stonecutter, cartography table, cauldron,
smoker, grindstone). Unlocks armorer, butcher, cartographer, leatherworker, librarian, mason,
toolsmith and weaponsmith. Iron golems and cats spawn as in vanilla.

**Temple (tier 4, optional).** Clerics need a brewing stand (blaze rod), so a temple with a
brewing stand altar unlocks the cleric after the Nether.

**Villager types.** The type follows the biome region where a villager spawns or is born
(in Java a baby takes the biome's type or a parent's type): plains (pasture), taiga
(spruce taiga), savanna, desert, snow (snowy tundra), jungle, swamp (mangrove swamp).
Variants are cosmetic in vanilla trades but let players collect every villager look.

## Rewards and Unlocks

- Tier 1: villagers, bell, one plains-house chest; farmer, fisherman, shepherd and fletcher
  trades (food, wool and dyes, fishing rod, flint, bow, arrows, emeralds).
- Tier 2: profession workshop chests and all remaining trades except cleric.
- Trades that reach ahead of the progression and need watching: armorer/toolsmith/weaponsmith
  diamond gear and librarian enchanted books (tier 2, same tier as trial-chamber diamonds),
  mason master quartz blocks (a Nether material at tier 2; proposed to be replaced in the
  datapack's trade set), cleric glowstone and ender pearls (tier 4 here).

## Related Notes

- [[research/Structures]]
- [[research/structures/swamp-hut]]
- [[research/structures/jungle-tree]]
- [[research/structures/pillager-outpost]]
- [[research/structures/pasture]]
- [[research/structures/spruce-taiga]]
- [[research/structures/savanna]]
- [[research/structures/desert]]
- [[research/structures/snowy-tundra]]
- [[research/structures/mangrove-swamp]]

## Open Questions

- Should village houses of other biome styles fill their vanilla house chest once (desert,
  savanna, snowy, taiga house loot)?
- How exactly is profession locking implemented without breaking traded villagers?
- Which replacement should the mason master quartz trades get?
