# Village Variants

**Status:** First village (tier 1) implemented and covered by `python tools\gametest.py`,
not yet playtested by hand; the full village, temple and other variants are proposed.
See the [generated blueprint](village-preview.html) for the exact layers and materials.

## Progression Role

Villages and biome unlocks provide villager variants, trades, and renewable resources.

## Build and Activation

**First villagers (tier 1, main, implemented).** Vanilla villages generate with their
villagers, while curing a zombie villager needs a golden apple and weakness, which comes too
late. The player therefore builds a house the size of the vanilla plains small house
(cobblestone walls, log corner posts, stair roof), a farm plot with a composter and a
meeting place. On validation the datapack places a bell and spawns two unemployed villagers
whose type follows the local biome region. Breeding works as in vanilla.

- **Activation:** finish any animal pasture first, then hang the wooden door last. All four
  rotations are checked. A door on a mostly finished floor reports missing parts in chat and
  marks them until the door is broken or the house is complete, which activates it. Other
  doors stay silent.
- **Flexibility:** only block types count, and other woods are accepted. Two beds, one single
  chest and a light may stand anywhere inside, but the two blocks behind the door stay free.
- **Windows:** glass panes or wooden fences. The markers show glass panes, but fences keep the
  village independent of the Beach, which supplies the sand for glass.
- **Once per world:** the bell and the plains-house loot. The founding chest needs nine free
  slots so no loot is lost.
- **Lost villagers:** if no villager is within 48 blocks, hanging the door of any valid house
  brings two new ones. Villagers can breed anyway, and losing both must not block the main line.
- **Professions:** the datapack replaces the `minecraft:acquirable_job_site` tag, so unemployed
  villagers only look for the composter, barrel, loom and fletching table. Nothing has to be
  reset, and villagers that already have another profession keep it.
- **Implementation:** layout and generated checks in `tools/village_datapack.py`, hand-written
  entry points in `skyblock_datapack/data/skyblock/function/village/`.
- **Advancements:** House Plans, Good Neighbours (both shared) and Help Wanted (trade with all
  four professions; personal).

**Full village (tier 2, main).** At least five houses with beds, the bell, and job-site
workshops (lectern, smithing table, blast furnace, stonecutter, cartography table, cauldron,
smoker, grindstone). Unlocks armorer, butcher, cartographer, leatherworker, librarian, mason,
toolsmith and weaponsmith. Iron golems and cats spawn as in vanilla. Tags cannot change
during play, so this unlock must assign the professions itself: a villager given a profession
by command looks for that profession's job site (not yet tested).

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
- Which replacement should the mason master quartz trades get?
