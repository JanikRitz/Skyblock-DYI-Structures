# Item Progression Definitions

This folder describes how every vanilla Minecraft 26.3 item becomes obtainable in the
Skyblock progression. The definitions are checked by `tools/progression.py`, which
expands them through the vanilla recipes, loot tables, and villager trades and reports
the earliest tier and route for every item.

- [[research/ItemProgression]] - the human-readable progression path
- [[research/progression/Coverage]] - generated coverage report (do not edit)
- `coverage.csv` - generated per-item table (do not edit)

## Running the Tool

```powershell
python tools/progression.py                  # solve and rewrite Coverage.md / coverage.csv
python tools/progression.py --no-write       # solve and print the summary only
python tools/progression.py --item diamond   # explain the first route to an item
python tools/progression.py --item diamond --main   # the same, main line only
python tools/progression.py --unlock mineshaft      # items an unlock adds or is exclusive for
python tools/progression.py --missing        # list items that are not yet obtainable
python tools/progression.py --graph          # print the unlock dependency graph (Mermaid)
python tools/progression.py --fetch          # redownload the vanilla data
python tools/test_progression.py -v          # regression tests; requires the local data cache
python tools/pasture_previews.py             # regenerate the six pasture blueprints
python tools/test_pasture_previews.py -v     # check the pasture layouts and requirements
python tools/pasture_datapack.py             # regenerate the pasture functions and advancements
python tools/test_pasture_datapack.py -v     # check the generated files are current
python tools/village_datapack.py             # regenerate the village house checks
python tools/test_village_datapack.py -v     # check the village files, layout and requirements
python tools/site_datapack.py                # regenerate the beach and trail ruins functions
python tools/site_previews.py                # regenerate the beach and trail ruins blueprints
python tools/test_site_datapack.py -v        # check their files, previews and requirements
python tools/gametest.py                     # test all structures on a Java 26.3 GameTest server
python tools/structure_previews.py           # regenerate camp, mineshaft and village blueprints
python tools/readme_previews.py              # export the README images; run after the other previews
python tools/test_structure_previews.py -v   # check those previews and the README images
```

Vanilla data is downloaded from `misode/mcmeta` (tag `26.3-summary`) into
`tools/.cache/`, which is not committed. The tool needs Python 3.11 or newer.

## Tiers and Routes

| Tier | Name |
| --- | --- |
| 0 | Starter island |
| 1 | Early Overworld |
| 2 | Developed Overworld |
| 3 | Advanced Overworld |
| 4 | Nether |
| 5 | End |

Every unlock is either `main` or `optional`. The tool solves the main line on its own,
so a main unlock may only depend on main-line content of the same or an earlier tier.
Optional unlocks may depend on anything up to their tier.
The first pasture is a shared milestone after any one of the six species-specific pens;
its `build` alternatives do not require a separate seventh pen. Item reachability
does not validate floor-block quantities, pen overlap, or finite dirt budgets.
The pasture species' `decoration` fields provide mandatory block coordinates and
selected states to the preview generator and to `tools/pasture_datapack.py`, which
writes the datapack checks; the solver does not interpret them. Preview tests check
that their item types agree with the corresponding `build` requirements. After a layout
change, run `python tools/pasture_datapack.py` and `python tools/gametest.py` (in-game
check; needs a local Minecraft 26.3 installation).

## What the Tool Derives Automatically

- **Recipes:** crafting, smelting, blasting, smoking, campfire, stonecutting, smithing,
  brewing, transmute, fireworks, decorated pots, and tipped arrows. Workstations
  (crafting table for 3x3, furnace, stonecutter, smithing table, brewing stand) are
  required automatically.
- **Block loot:** having a block item means it can be placed and broken, which yields its
  `blocks/<id>` loot table (gravel gives flint, ores give their drop, leaves give saplings,
  sticks and apples). Tool requirements such as Silk Touch or shears are ignored. When an
  item places a block with a different id, add it to `[placement]`. Loot entries for a
  book with an enchanting function yield `enchanted_book`.
- **Mob loot:** a `mob:<id>` node grants every `entities/<id>`, `entities/<id>/*`,
  `shearing/<id>*`, and `brush/<id>` loot table.
- **Villager trades:** `trades = ["librarian"]` on an unlock adds every trade of that
  profession, requiring `mob:villager` and the trade's wanted items.
- **Datapack overrides:** loot tables and recipes in `skyblock_datapack/data/minecraft/`
  replace the vanilla ones, so the report reflects the pack (zombies drop nuggets, not ingots).

Everything else, such as growing trees, crops, fluid interactions, breeding, buckets of
mobs, copper oxidation, and concrete hardening, must be written as a `[[process]]`.

## Node Syntax

Requirement and reward strings use these forms:

- `oak_log` or `minecraft:oak_log` - an item
- `#logs` - any item in a vanilla item tag (in `gives`, every item in the tag)
- `mob:cow` - access to a living mob, either by natural spawning in an unlocked region,
  a spawner, breeding, or a captured mob
- `unlock:mineshaft` - an unlock has been completed
- `once:lava_bucket` - a single, non-renewable copy given by an unlock's `once` list; use it
  only as an alternative in processes that do not consume it (such as a generator)
- `water_bucket|ice` - alternatives; any one satisfies the requirement

## Unlocks

An unlock is a structure, biome region, encounter, or other milestone the player
completes. `build` lists everything the player must have to build and activate it; the
tool checks that each requirement is reachable by the unlock's tier.

```toml
[[unlock]]
id = "mineshaft"                     # unique id; skeleton ids are fixed
name = "Mineshaft"
tier = 1                             # 0-5
route = "main"                       # main | optional
note = "research/structures/mineshaft"   # structure note for the wikilink
after = ["starter_island"]           # unlocks that must be completed first
method = "structure"                 # structure | biome | encounter | vault | trade
summary = "Stone tunnel with an oak arch; stone slowly converts to coal and iron ore."
build = ["stone", "oak_fence", "oak_log", "lodestone"]
gives = ["coal_ore", "iron_ore"]     # items the unlock provides directly
once = []                            # single non-renewable copies, given as once:<item>
loot = ["chests/abandoned_mineshaft"]    # loot tables used by its chests or vaults
mobs = ["cave_spider"]               # mobs it makes available
trades = []                          # villager professions it makes available
```

## Processes

A process is a repeatable mechanic. It becomes available once all of its requirements
are reachable and, when `unlock` is set, after that unlock is completed.

```toml
[[process]]
id = "cobblestone_generator"
requires = ["water_bucket", "lava_bucket"]
gives = ["cobblestone", "stone"]
note = "Water flowing onto lava; stone needs a lava source."

[[process]]
id = "birch_sapling_conversion"
unlock = "birch_forest"
requires = ["oak_sapling"]
gives = ["birch_sapling"]
```

`loot` and `mobs` work on processes as they do on unlocks.

## Exclusions and Placement

```toml
[[exclude]]
reason = "Creative-only or operator-only item"
items = ["command_block", "barrier"]

[placement]
wheat_seeds = "wheat"                # item = block id it places

[ignore_loot]
"entities/zombie" = ["red_mushroom"] # drop conditional entries that would over-approximate
```

`[ignore_loot]` removes items from a loot table wherever the tool uses it. Use it only for
conditional drops whose condition the progression does not provide, such as a mob riding
a mob that is not available.

`remove_trades` is a top-level list of vanilla villager trade ids (from
`tools/.cache/villager_trade.json`, e.g. `"mason/5/emerald_quartz_block"`) that the datapack
will remove or replace because they would bypass the progression. The tool ignores them.

Exclude only items that a vanilla survival player cannot obtain at all, technical items,
and items deliberately kept out of the design. Explain the reason for each group.
