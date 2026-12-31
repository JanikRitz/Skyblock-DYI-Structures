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
| Obtainable on the main line | 1125 (73%) |
| Obtainable only through optional routes | 409 |
| Not yet obtainable | 0 |

| Tier | Name | New items, main line | New items, with optional routes |
| --- | --- | --- | --- |
| 0 | Starter island | 383 | 383 |
| 1 | Early Overworld | 343 | 454 |
| 2 | Developed Overworld | 158 | 347 |
| 3 | Advanced Overworld | 87 | 166 |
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
    pens["Separate animal pens"]
    pasture["First pasture"]
    beach["Beach"]
    village["Village"]
    mineshaft["Mineshaft"]
    trail["Trail Ruins"]
  end
  subgraph T2["Tier 2: Developed Overworld"]
    depths["Mineshaft Depths"]
    trials["Trial Chambers"]
    professions["Village Professions"]
  end
  subgraph T3["Tier 3: Advanced Overworld"]
    deepdark["Deep Dark"]
    pale["Pale Garden"]
    dripstone["Dripstone Cave"]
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
  camp --> pens & beach & mineshaft
  pens -->|"any one pen"| pasture
  pasture --> village
  mineshaft & beach --> trail
  mineshaft --> depths
  village & beach & mineshaft --> professions
  depths --> trials
  trials --> deepdark
  professions --> pale
  deepdark & pale & trail --> dripstone
  dripstone --> portal
  portal --> wastes
  wastes --> blaze & crossroads
  blaze & crossroads --> bastion
  bastion --> stronghold
  stronghold --> theend --> endcity
```

### Tier 0 - Starter Island

| Unlock | Build | Gives |
| --- | --- | --- |
| [[research/structures/abandoned-camp]] Starter Island | Pre-placed: dirt, grass, oak tree, wool-stair tent, extinguished campfire, empty chest | Oak, dirt; zombies, skeletons, spiders and creepers at night |
| [[research/structures/abandoned-camp]] Abandoned Camp | Replace the extinguished campfire, with a crafting table, red cushion and chest nearby; no cobblestone needed | One lava bucket, one ice block and one oak sapling in the chest; small restocking starter supplies |

Breaking the original campfire normally yields charcoal for its replacement; the island
also needs enough wood for that replacement and the crafting table. After restoration,
classic Skyblock loops include a cobblestone generator, oak farming, iron nuggets from
zombies, and fishing. Copper arrives through vanilla drowned conversion. Wheat seeds
come from bone-mealed grass, and carrots and potatoes from zombies; the camp does not
provide crop starts or full vanilla camp loot.

To obtain a second water source from the one ice, grow seagrass with bone meal in a
full-height falling-water block over a suitable floor. The seagrass contains a source
block; use both sources to make an infinite pool. The 26.3 game code supports this
technique; its clean-world setup still needs an in-game check. The starter lava bucket
becomes an empty bucket when the lava is placed.

Restoration is implemented; activation requires one single chest with three free slots, so
the one-time reward cannot be lost. The [camp preview](structures/camp-preview.html) shows
the island geometry and an example restoration.

### Tier 1 - Early Overworld

| Unlock | Build | Gives |
| --- | --- | --- |
| [[research/structures/pasture]] Animal pastures | One pen per species, each with eight dirt/grass floor blocks, an elevated waterlogged-stair and trapdoor trough, two gates and a mandatory animal-specific feature | The first pen of each species supplies its pair: cow, pig, sheep, chicken, horse or donkey; the first pen overall also enables the shared pasture milestone |
| [[research/structures/beach]] Beach (implemented) | Pond 3 deep at sea level with a cobblestone shore and a dock | Renewable sand, gravel and clay (and so dirt); sugar cane, kelp, turtles, fish |
| [[research/structures/village-variants]] Village (implemented) | Plains house with two beds and a chest, farm plot, meeting place | Two villagers, bell; farmer, fisherman, shepherd and fletcher trades |
| [[research/structures/mineshaft]] Mineshaft (implemented) | 5x5 stone tunnel, oak arch, lodestone | Stone slowly converts to coal and iron ore |
| [[research/structures/trail-ruins]] Trail Ruins (implemented) | Broken tower with glazed terracotta, brick or mud brick room with a loom, road, gravel dig sites | Suspicious gravel with trail ruins archaeology loot (sherds, trims) |

Pens are independent and can be completed in any order; six active pens use 48
separate floor blocks from the island's initial 78 dirt and grass blocks. The Village
and pasture-related biome routes need one pen, not all six. Existing optional biome
routes remain alternative sources of some animals. The implemented gate-triggered layouts,
materials and mandatory features are in [[research/structures/pasture]]; the
[generated blueprints](structures/pasture-previews.html) are not in-game screenshots.
The [mineshaft preview](structures/mineshaft-preview.html) shows the implemented
module's cutaway and checked cross-sections, and the
[village preview](structures/village-preview.html) the first house. Its windows may be
wooden fences, so it does not need glass from the Beach.

### Tier 2 - Developed Overworld

| Unlock | Build | Gives |
| --- | --- | --- |
| [[research/structures/mineshaft]] Mineshaft Depths | Lower corridor with rails, chest minecart, lodestone | Tuff, gold, redstone and lapis ore; cobwebs; cave spider trial spawner and a mineshaft-loot vault (**first diamonds**) |
| [[research/structures/trial-chambers]] Trial Chambers | Tuff bricks, copper, trial key | Trial spawners (breeze and others), vaults, trial chamber sherds |
| [[research/structures/village-variants]] Village Professions | Five houses with all job sites | Remaining professions except cleric, iron golems, cats, village chests |

### Tier 3 - Advanced Overworld

| Unlock | Build | Gives |
| --- | --- | --- |
| [[research/structures/deep-dark]] Deep Dark | Stone and tuff cave at the island bottom, lodestone, a diamond | Deepslate, all deepslate ores, diamond and emerald ore, sculk family |
| [[research/structures/pale-garden]] Pale Garden | 2x2 oak, cobblestone walls, stone-brick paths, lanterns | Pale oak, pale moss, eyeblossoms, creaking heart and resin |
| [[research/structures/dripstone-cave]] Dripstone Cave | Stone cave, water pools, coal block anchor; follows Deep Dark, Pale Garden and Trail Ruins | Dripstone, tuff, copper ore, drowned; **renewable lava** and the Nether gate |
| [[research/structures/ruined-portal]] Ruined Portal | Obsidian frame, stone bricks, iron bars, flint and steel | Nether access; netherrack, magma, crying obsidian, ruined portal chest |

The tuff route through Mineshaft Depths and the removal of Deep Dark's pointed-dripstone
requirement are decided; both still need datapack implementation.

Nether travel must be blocked before the Dripstone Cave even if another source provides
obsidian. The mechanism for enforcing this is not yet designed or implemented.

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
| [[research/structures/stronghold]] Stronghold | Stone-brick portal room, iron bars, lava, 12 gold blocks, ender eyes and a Bastion-sourced activation anchor (exact design TBD) | After the Bastion, gold blocks convert to End portal frames; silverfish spawner |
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
| 2 | [[research/structures/desert]] Desert | Beach | Cactus, dry grass, camels, husks, parched |
| 2 | [[research/structures/badlands]] Badlands | Desert | Red sand, natural terracotta colours |
| 2 | [[research/structures/snowy-tundra]] Snowy Tundra | none | **Renewable ice**, snow, powder snow, goats, strays |
| 2 | [[research/structures/warm-ocean]] Warm Ocean | Beach | Coral, sea pickles, tropical fish, nautilus |
| 2 | [[research/structures/deep-ocean]] Deep Ocean | Beach, packed ice | Packed and blue ice, dolphins |
| 2 | [[research/structures/monster-room]] Monster Room | Mineshaft | Dungeon loot, mob spawner |
| 2 | [[research/structures/jungle-temple]] Jungle Temple | Jungle | Temple vault loot |
| 2 | [[research/structures/swamp-hut]] Swamp Hut | Village | Witches, black cats, slimes |
| 2 | [[research/structures/desert-well]] Desert Well | Desert | Desert well archaeology, parched spawner |
| 2 | [[research/structures/ocean-ruins]] Ocean Ruins | Beach | **Sniffer egg**, ocean archaeology |
| 2 | [[research/structures/shipwreck]] Shipwreck | Beach | Shipwreck loot, experience bottles, treasure maps |
| 2 | [[research/structures/buried-treasure]] Buried Treasure | Shipwreck map | **Heart of the sea**, so the conduit |
| 2 | [[research/structures/igloo]] Igloo | Snowy Tundra | Zombie villager to cure, igloo chest |
| 2 | [[research/structures/abandoned-camp]] Camp Hidden Cache | Abandoned Camp | Secret camp chest loot and abandoned camp map |
| 3 | [[research/structures/lush-caves]] Lush Caves | Dripstone Cave | Moss, azalea, dripleaf, glow berries, axolotls |
| 3 | [[research/structures/amethyst-geode]] Amethyst Geode | Dripstone Cave | **Calcite**, amethyst, smooth basalt |
| 3 | [[research/structures/sulfur-caves]] Sulfur Caves | Dripstone Cave | **Sulfur and cinnabar** families, sulfur cubes |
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
| Copper | Drowned conversion (0), dripstone cave ore (3) | Oceans, shipwreck |
| Gold | Smelted golden armour from zombies and skeletons (0), mineshaft depths ore (2) | Village chests, Nether gold ore, bastion |
| Coal | Mineshaft ore (1) | Many chests; charcoal from wood or the original campfire |
| Redstone, glowstone dust | Witch from villager lightning conversion (1), depths ore (2) | Swamp hut, Nether wastes |
| Lapis | Mineshaft depths (2) | Shipwreck, cleric |
| Diamond | Mineshaft depths vault and ore (2) | Trial chambers, deep dark ore, many chests |
| Emerald | Village trades (1) | Deep dark ore, chests |
| Lava | One camp reward bucket (0, generator only); dripstone cauldrons (3) | none |
| Obsidian | Village weaponsmith chest (2), renewable lava (3) | Ruined portal, bastion |
| Sand, gravel, clay | Beach conversion (1) | Desert pyramid |
| Ender pearl | Trial chamber vault (2), endermen (4) | Bartering, cleric |
| Blaze rod | Blaze spawner (4) | none |
| Quartz | Nether wastes ore and bartering (4) | Bastion treasure |
| Netherite | Bastion vault scrap and debris (4) | Bastion treasure debris conversion |
| Nether star | Wither from crossroads skulls (4) | none |
| Deepslate | Deep dark (3) | none |
| Tuff | Mineshaft depths (2), dripstone cave (3) | Trial chambers |
| Elytra, shulker shell | End city (5) | none |
| End stone | The End (5) | End highlands conversion |

## Datapack Requirements From This Design

These follow from the definitions and need implementation tasks:

- **Plains spawns:** the starter island is in a plains biome. Remove plains passive mobs,
  slimes, witches, endermen, zombie villagers, and zombie-horse riders from `plains.json`
  so that later unlocks matter. Island plains have no bone-meal flowers; the first
  pasture's biome provides them.
- **Trades:** remove the master mason quartz block and pillar trades
  (`remove_trades` in `10-overworld-biomes.toml`); keep cleric locked until the village
  temple; restrict the first village to four professions.
- **Starter one-offs:** an initially empty camp chest awards one lava bucket, one ice
  block and one oak sapling after restoration, without duplication or loss. It does
  not award camp loot tables or crop starts. Lava becomes renewable at the dripstone
  cave and ice at the snowy tundra.
- **Animal pastures (implemented):** gate-triggered, species-specific pens, each using
  eight separate dirt or grass blocks; only the chosen pair is activated. The first pen
  grants the shared pasture milestone.
- **Camp map:** provide the abandoned camp map in the optional hidden cache, since it
  is no longer available from the starter camp's removed loot tables.
- **Dimension gates:** prevent Nether travel before Dripstone Cave completion, including
  ordinary portals made with alternative obsidian; require a Bastion-sourced anchor for
  Stronghold activation and End frame creation. Neither gate is implemented yet.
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
  `once:` items such as the starter lava bucket, ice and sapling. The solver does not
  check the eight-block pen floors, their non-overlap, or the shared dirt budget.
- Tool requirements (Silk Touch, shears, brushes, pickaxe tier) and loot conditions are
  ignored unless removed with `ignore_loot`.
- Unlocks marked as vaults or restocking chests assume that vault and refill mechanics work;
  chest loot is otherwise one-off in vanilla.
- Gating attribution in the report picks the last-completed unlock in the first derivation
  found; an item can have several equally valid routes.
- The campfire is modeled as an available starter block, not as the physical sequence of
  breaking the extinguished original and crafting a replacement. The Bastion-to-Stronghold
  dependency represents the intended anchor gate; the anchor's material is not yet modeled.

## Open Questions

- Tier-0 drowned copper and tier-1 redstone and glowstone via villager-to-witch conversion
  are accepted as niche early routes.
- Fortress Crossroads and Bastion remain main-line; the Bastion gates Stronghold activation.
- What Bastion-sourced material forms the Stronghold anchor, and how is the Nether gate
  enforced for ordinary portals?
- Ice is renewable only through the optional snowy tundra. The main line does not need it.
