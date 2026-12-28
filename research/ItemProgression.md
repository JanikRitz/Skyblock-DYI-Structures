# Item Progression Path

**Status:** Proposed progression, checked by `tools/progression.py` against the vanilla
Minecraft 26.3 data. Rates, costs, and runtime behaviour are not yet verified in-game.

This document is the readable summary of the progression. The source of truth is the set of
definition files in [[research/progression/README]], and the generated
[[research/progression/Coverage]] report lists every item, its tier, and the unlock that
first provides it.

## Coverage

| | Items |
| --- | --- |
| Vanilla 26.3 items | 1657 |
| Out of scope: creative-only, technical, unobtainable in survival, spawn eggs | 123 |
| In scope | 1534 |
| Obtainable on the main line | 1126 (73%) |
| Obtainable only through optional routes | 408 |
| Not yet obtainable | 0 |

| Tier | Name | New items, main line | New items, with optional routes |
| --- | --- | --- | --- |
| 0 | Starter island | 477 | 477 |
| 1 | Early Overworld | 253 | 363 |
| 2 | Developed Overworld | 160 | 391 |
| 3 | Advanced Overworld | 82 | 119 |
| 4 | Nether | 122 | 147 |
| 5 | End | 32 | 37 |

Tier 0 is large because the vanilla crafting tree is already deep with only oak, stone,
iron nuggets from zombies, gold from smelted zombie and skeleton armour, copper from drowned zombies, and fishing loot (including enchanted books). That is the
traditional Skyblock experience and is intended. Re-run the tool after any design change;
the numbers above are from the run that accompanied this document.

## Main Line

Every main unlock can be built from main-line content of its own or an earlier tier; the
tool checks this. Arrows show the required order.

```mermaid
flowchart LR
  subgraph T0["Tier 0: Starter island"]
    starter["Starter Island"] --> camp["Abandoned Camp"]
  end
  subgraph T1["Tier 1: Early Overworld"]
    pasture["Pasture"]
    beach["Beach"]
    village["Village"]
    mineshaft["Mineshaft"]
    trail["Trail Ruins"]
  end
  subgraph T2["Tier 2: Developed Overworld"]
    dripstone["Dripstone Cave"]
    depths["Mineshaft Depths"]
    trials["Trial Chambers"]
    professions["Village Professions"]
  end
  subgraph T3["Tier 3: Advanced Overworld"]
    deepdark["Deep Dark"]
    pale["Pale Garden"]
    portal["Ruined Portal"]
  end
  subgraph T4["Tier 4: Nether"]
    wastes["Nether Wastes"]
    blaze["Blaze Spawner"]
    crossroads["Fortress Crossroads"]
    bastion["Bastion"]
  end
  subgraph T5["Tier 5: End"]
    stronghold["Stronghold"]
    theend["The End"]
    endcity["End City"]
  end
  starter --> pasture & beach & mineshaft
  pasture & beach --> village
  mineshaft --> trail & dripstone & depths & portal
  village & mineshaft --> professions
  dripstone & depths --> trials
  trials --> deepdark
  professions --> pale
  dripstone -. "renewable lava for obsidian" .-> portal
  portal --> wastes
  wastes --> blaze & crossroads
  blaze & crossroads --> bastion
  blaze --> stronghold
  stronghold --> theend --> endcity
```

### Tier 0 - Starter Island

| Unlock | Build | Gives |
| --- | --- | --- |
| [[research/structures/abandoned-camp]] Starter Island | Pre-placed: dirt, grass, oak tree, wool-stair tent, campfire, chest with one lava bucket and one ice block | Oak, dirt; zombies, skeletons, spiders and creepers at night |
| [[research/structures/abandoned-camp]] Abandoned Camp | Upgrade the 5x5 campsite: cobblestone cross below the fire, solid floor, chest, crafting table, furnace and red cushion | Restocking camp chest supplies; pumpkin, carrot and potato starts |

Classic Skyblock loops come first: a cobblestone generator from the single lava bucket, an
infinite water pool from the single ice block, oak farming, iron nuggets from zombies, and
fishing (books, leather, name tags, saddles, nautilus shells). Copper arrives through
vanilla drowned conversion.

### Tier 1 - Early Overworld

| Unlock | Build | Gives |
| --- | --- | --- |
| [[research/structures/pasture]] Pasture | Fenced meadow, water trough, hay | Cows, pigs, sheep, chickens, horses, donkeys; plains flowers |
| [[research/structures/beach]] Beach | Pond at least 3 deep with a dirt shore and dock | Renewable sand, gravel and clay; sugar cane, kelp, turtles, fish |
| [[research/structures/village-variants]] Village | Plains house, beds, composter, farm plot | Two villagers, bell; farmer, fisherman, shepherd and fletcher trades |
| [[research/structures/mineshaft]] Mineshaft (implemented) | 5x5 stone tunnel, oak arch, lodestone | Stone slowly converts to coal and iron ore |
| [[research/structures/trail-ruins]] Trail Ruins | Mud bricks, bricks, terracotta, gravel floor | Suspicious gravel with trail ruins archaeology loot (sherds, trims) |

### Tier 2 - Developed Overworld

| Unlock | Build | Gives |
| --- | --- | --- |
| [[research/structures/dripstone-cave]] Dripstone Cave | Stone cave, water pools, coal block anchor | Dripstone, tuff, copper ore, drowned; **renewable lava**, so obsidian |
| [[research/structures/mineshaft]] Mineshaft Depths | Lower corridor with rails, chest minecart, lodestone | Gold, redstone and lapis ore; cobwebs; cave spider trial spawner and a mineshaft-loot vault (**first diamonds**) |
| [[research/structures/trial-chambers]] Trial Chambers | Tuff bricks, copper, trial key | Trial spawners (breeze and others), vaults, trial chamber sherds |
| [[research/structures/village-variants]] Village Professions | Five houses with all job sites | Remaining professions except cleric, iron golems, cats, village chests |

### Tier 3 - Advanced Overworld

| Unlock | Build | Gives |
| --- | --- | --- |
| [[research/structures/deep-dark]] Deep Dark | Stone and tuff cave at the island bottom, lodestone, a diamond | Deepslate, all deepslate ores, diamond and emerald ore, sculk family |
| [[research/structures/pale-garden]] Pale Garden | 2x2 oak, cobblestone walls, stone-brick paths, lanterns | Pale oak, pale moss, eyeblossoms, creaking heart and resin |
| [[research/structures/ruined-portal]] Ruined Portal | Obsidian frame, stone bricks, iron bars, flint and steel | Nether access; netherrack, magma, crying obsidian, ruined portal chest |

### Tier 4 - Nether

| Unlock | Build | Gives |
| --- | --- | --- |
| [[research/structures/nether-wastes]] Nether Wastes | Netherrack island and lava pool around the Nether-side portal | Piglins (bartering), zombified piglins, ghasts, magma cubes, endermen, striders; quartz and gold ore conversion |
| [[research/structures/blaze-spawner]] Blaze Spawner | Nether bricks, fences, stairs, glowstone anchor | Blaze spawner, so blaze rods |
| [[research/structures/fortress-crossroads]] Fortress Crossroads | Nether bricks, slabs, soul sand planter | Wither skeleton trial spawner, fortress vault, nether wart; wither and nether star |
| [[research/structures/nether-bastion]] Bastion | Blackstone rampart, chains, gold block anchor | Piglin brutes, hoglins, bastion vaults (netherite scrap, upgrade template, Pigstep) |

### Tier 5 - End

| Unlock | Build | Gives |
| --- | --- | --- |
| [[research/structures/stronghold]] Stronghold | Stone-brick portal room, iron bars, lava, 12 gold blocks, ender eyes | Gold blocks convert to End portal frames; silverfish spawner |
| [[research/structures/the-end]] The End | Combat gear | Ender Dragon, end stone, dragon egg, dragon breath, gateways |
| [[research/structures/end-city]] End City | Ender pearls and a pickaxe; End cities still generate | Elytra, shulkers, purpur, end rods, chorus, dragon heads |

## Optional Routes

Optional unlocks never block the main line. They add wood types, biome mobs and villager
types, building blocks, and alternative or exclusive sources.

| Tier | Unlock | Prerequisites | Main reason to build it |
| --- | --- | --- | --- |
| 1 | [[research/structures/birch-forest]] Birch Forest | Pasture | Birch wood, bees |
| 1 | [[research/structures/spruce-taiga]] Spruce Taiga | Pasture | Spruce, sweet berries, ferns, wolves, foxes |
| 1 | [[research/structures/savanna]] Savanna | Pasture | Acacia, llamas, armadillos |
| 1 | [[research/structures/dappled-forest]] Dappled Forest | Pasture | Poplar wood, red shrubs, shelf mushrooms (26.3) |
| 1 | [[research/structures/flower-meadow]] Flower Meadow | Pasture, eight flowers | Tall flowers, all flower dyes |
| 1 | [[research/structures/mushroom-island]] Mushroom Island | Huge mushrooms | Mycelium, mooshrooms |
| 2 | [[research/structures/dark-forest]] Dark Forest | Huge red mushroom | Dark oak |
| 2 | [[research/structures/jungle-tree]] Jungle | Giant oak | Jungle wood, cocoa, vines, melons, pandas, parrots |
| 2 | [[research/structures/bamboo-jungle]] Bamboo Jungle | Jungle | Bamboo shoots |
| 2 | [[research/structures/cherry-grove]] Cherry Grove | Flower Meadow | Cherry wood, pink petals |
| 2 | [[research/structures/mangrove-swamp]] Mangrove Swamp | Beach, mud | Mangrove, frogs, lily pads, bogged |
| 2 | [[research/structures/lush-caves]] Lush Caves | Dripstone Cave | Moss, azalea, dripleaf, glow berries, axolotls |
| 2 | [[research/structures/desert]] Desert | Beach | Cactus, dry grass, camels, husks, parched |
| 2 | [[research/structures/badlands]] Badlands | Desert | Red sand, natural terracotta colours |
| 2 | [[research/structures/snowy-tundra]] Snowy Tundra | none | **Renewable ice**, snow, powder snow, goats, strays |
| 2 | [[research/structures/warm-ocean]] Warm Ocean | Beach | Coral, sea pickles, tropical fish, nautilus |
| 2 | [[research/structures/deep-ocean]] Deep Ocean | Beach, packed ice | Packed and blue ice, dolphins |
| 2 | [[research/structures/monster-room]] Monster Room | Mineshaft | Dungeon loot, mob spawner |
| 2 | [[research/structures/amethyst-geode]] Amethyst Geode | Dripstone Cave | **Calcite**, amethyst, smooth basalt |
| 2 | [[research/structures/jungle-temple]] Jungle Temple | Jungle | Temple vault loot |
| 2 | [[research/structures/swamp-hut]] Swamp Hut | Village | Witches, black cats, slimes |
| 2 | [[research/structures/desert-well]] Desert Well | Desert | Desert well archaeology, parched spawner |
| 2 | [[research/structures/ocean-ruins]] Ocean Ruins | Beach | **Sniffer egg**, ocean archaeology |
| 2 | [[research/structures/shipwreck]] Shipwreck | Beach | Shipwreck loot, experience bottles, treasure maps |
| 2 | [[research/structures/buried-treasure]] Buried Treasure | Shipwreck map | **Heart of the sea**, so the conduit |
| 2 | [[research/structures/igloo]] Igloo | Snowy Tundra | Zombie villager to cure, igloo chest |
| 2 | [[research/structures/sulfur-caves]] Sulfur Caves | Dripstone Cave | **Sulfur and cinnabar** families, sulfur cubes |
| 2 | [[research/structures/abandoned-camp]] Camp Hidden Cache | Abandoned Camp | Secret camp chest loot |
| 3 | [[research/structures/trial-chambers]] Ominous Trials | Trial Chambers, Deep Dark | **Heavy core** (mace), ominous vault |
| 3 | [[research/structures/ancient-city]] Ancient City | Deep Dark | **Echo shards**, Swift Sneak, warden |
| 3 | [[research/structures/desert-pyramid]] Desert Pyramid | Desert Well | Pyramid chests and archaeology |
| 3 | [[research/structures/pillager-outpost]] Pillager Outpost | Village | Pillagers, allays, raids (**totem of undying**) |
| 3 | [[research/structures/woodland-mansion]] Woodland Mansion | Dark Forest, Outpost | Vex armour trim, evokers (totems, also from raids) |
| 3 | [[research/structures/ocean-monument]] Ocean Monument | Deep Ocean | **Prismarine, sponge**, guardians |
| 4 | [[research/structures/crimson-forest]] Crimson Forest | Nether Wastes | Crimson wood, hoglins |
| 4 | [[research/structures/warped-forest]] Warped Forest | Nether Wastes | Warped wood, twisting vines |
| 4 | [[research/structures/soul-sand-valley]] Soul Sand Valley | Nether Wastes | Soul soil |
| 4 | [[research/structures/basalt-deltas]] Basalt Deltas | Nether Wastes | Blackstone conversion, basalt region |
| 4 | [[research/structures/nether-bastion]] Bastion Treasure | Bastion | Treasure vault, ancient debris conversion |
| 4 | [[research/structures/village-variants]] Village Temple | Village Professions, Blaze Spawner | Cleric trades |
| 5 | [[research/structures/stronghold-library]] Stronghold Library | Stronghold, trial key | Library vault |
| 5 | [[research/structures/stronghold-prison]] Stronghold Prison | Stronghold, trial key | Silverfish encounter, corridor vault |
| 5 | [[research/structures/the-end]] End Highlands | End City, dragon egg | Renewable end stone and chorus |

Items in bold are only available through that optional route; everything else listed also
has another source.

Two optional unlocks act as hubs for other optional routes:

- **Snowy Tundra** provides the only renewable ice, so the Deep Ocean, Ocean Monument,
  Ancient City (packed ice), and basalt (blue ice) depend on it.
- **Ocean Ruins** provides the sniffer egg, so torchflowers and pitcher plants depend on it.

## Key Resource Routes

| Resource | Main-line source (tier) | Other sources |
| --- | --- | --- |
| Iron | Zombie nuggets (0), mineshaft ore (1) | Most structure vaults |
| Copper | Drowned conversion (0), dripstone cave ore (2) | Oceans, shipwreck |
| Gold | Smelted golden armour from zombies and skeletons (0), mineshaft depths ore (2) | Village chests, Nether gold ore, bastion |
| Coal | Camp loot (0), mineshaft ore (1) | Many chests |
| Redstone, glowstone dust | Witch from villager lightning conversion (1), depths ore (2) | Swamp hut, Nether wastes |
| Lapis | Mineshaft depths (2) | Shipwreck, cleric |
| Diamond | Mineshaft depths vault and ore (2) | Trial chambers, deep dark ore, many chests |
| Emerald | Village trades (1) | Deep dark ore, chests |
| Lava | One starter bucket (0, generator only); dripstone cauldrons (2) | none |
| Obsidian | Village weaponsmith chest, renewable lava (2) | Ruined portal, bastion |
| Sand, gravel, clay | Beach conversion (1) | Desert pyramid |
| Ender pearl | Trial chamber vault (2), endermen (4) | Bartering, cleric |
| Blaze rod | Blaze spawner (4) | none |
| Quartz | Nether wastes ore and bartering (4) | Bastion treasure |
| Netherite | Bastion vault scrap and debris (4) | Bastion treasure debris conversion |
| Nether star | Wither from crossroads skulls (4) | none |
| Deepslate | Deep dark (3) | none |
| Tuff | Dripstone cave (2) | Trial chambers |
| Elytra, shulker shell | End city (5) | none |
| End stone | The End (5) | End highlands conversion |

## Datapack Requirements From This Design

These follow from the definitions and need implementation tasks:

- **Plains spawns:** the starter island is in a plains biome. Remove plains passive mobs,
  slimes, witches, endermen, zombie villagers, and zombie-horse riders from `plains.json`
  so that later unlocks matter, and keep plains bone-meal flowers.
- **Trades:** remove the master mason quartz block and pillar trades
  (`remove_trades` in `10-overworld-biomes.toml`); keep cleric locked until the village
  temple; restrict the first village to four professions.
- **Starter one-offs:** the lava bucket and ice block are single copies. Lava becomes
  renewable at the dripstone cave and ice at the snowy tundra.
- **Spawners and vaults:** custom trial spawners (cave spider, parched, silverfish, wither
  skeleton) and vaults that reuse vanilla chest loot tables are used throughout; this
  depends on the trial spawner and vault experiment in `TASKS.md`.
- **Block conversions:** most unlocks convert a few blocks over time (stone to ore, dirt to
  sand, gravel to suspicious gravel, gold blocks to End portal frames). The mineshaft
  module is the reference implementation.

## Model Limitations

The tool answers "can this item be obtained by tier N", not "is it practical":

- Natural mob equipment is modelled without the 0.04% diamond armour roll.
- Quantities and rates are not modelled; any obtained item is treated as unlimited, except
  `once:` items such as the starter lava bucket and ice.
- Tool requirements (Silk Touch, shears, brushes, pickaxe tier) and loot conditions are
  ignored unless removed with `ignore_loot`.
- Unlocks marked as vaults or restocking chests assume that vault and refill mechanics work;
  chest loot is otherwise one-off in vanilla.
- Gating attribution in the report picks the last-completed unlock in the first derivation
  found; an item can have several equally valid routes.

## Open Questions

- Is glowstone and redstone at tier 1, through villager-to-witch lightning conversion, too
  early? Removing it would push redstone to the mineshaft depths.
- Tier 0 includes copper from drowned conversion and music discs from creepers; both are
  vanilla but may feel early.
- Should Fortress Crossroads stay on the main line? Only the Blaze Spawner is required for
  End access; the crossroads is main because the bastion and the wither depend on it.
- Ice is renewable only through the optional snowy tundra. The main line does not need it.
