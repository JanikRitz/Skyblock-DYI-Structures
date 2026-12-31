# Vanilla Skyblock Datapack - Development Plan

## Project Definition

**Target version:** Minecraft Java Edition 26.3, `Wilderness Bound`

**Type:** Vanilla datapack with minimal custom data; prefer existing blocks, items,
mobs, structures, trial spawners, vaults, loot tables, and advancements.

The goal is a vanilla-like Skyblock playthrough in which the player can eventually
renew everything available in a normal vanilla playthrough. This includes resources
that are normally obtained by exploring the world, such as diamonds, amethyst, and
calcite, as well as blocks, mobs, passive mob variants, villager variants, and
structure-specific loot. Technical or debug-only content is out of scope.

The player progresses from an Overworld starting island through the Nether and then
the End. A main line of structures unlocks the next stages; optional structures and
biomes provide additional renewable resources, mobs, building blocks, and villager
variations.

## Core Gameplay Loop

1. Start with a small, mostly traditional Skyblock island.
2. Meet the requirements for a structure or biome milestone.
3. Build the structure, generally at close to its full vanilla scale.
4. Trigger the structure's completion or regeneration mechanic.
5. The datapack changes or activates only a small number of blocks and systems.
6. Use the resulting resources, mobs, trades, and loot to reach the next milestone.

The preferred implementation is for the player to build nearly the entire structure.
The datapack should validate the relevant structure and perform a limited transformation
rather than generating a complete structure for the player.

## Design Pillars

### Structure Regeneration

- Structures are player-built and checked against a template or required features.
- Vanilla structure-set generation is disabled for Overworld and Nether structures,
  including strongholds. End cities remain available for End progression.
- Completing a structure unlocks its renewable resource or gameplay function.
- Transformations should be small and meaningful: for example, stone becoming ore,
  gravel becoming suspicious gravel, or a completed chamber activating special vaults.
- Structures should encourage themed areas rather than feeling like disposable machines.
- Full structure generation remains a fallback if validation or transformation proves
  impractical for a particular structure.

### Progression

- The main progression is linear and follows the normal broad order of Overworld,
  Nether, and End content.
- Optional structures and biomes can be completed within a tier without blocking the
  main line, but may provide useful shortcuts, building materials, or renewable mobs.
- Unlocks may use vanilla advancements, collected resources, construction milestones,
  exploration discoveries, or completed structures.
- Progression must not depend on wandering traders or world/chunk generation glitches.

### Vanilla-Like Design

- Use vanilla mechanics and appearances wherever practical.
- Modified trades, loot tables, trial spawners, vaults, and advancements are intended.
- Avoid completely custom mobs and custom item types.
- Biome-specific Trial Keys will preferably be existing Trial Key items with custom
  data. The exact datapack support and limitations need research.

## Starting Island - Tier 0

The starting island should remain close to the original Skyblock experience:

- Small dirt island
- Oak tree and renewable early-game wood path
- Grass for seeds and an early farming path
- An extinguished campfire and an initially empty camp chest
- Abandoned Camp restoration as the first mandatory milestone: replace the campfire,
  with a crafting table, the red cushion and the chest nearby
- One ice block, one lava bucket and one oak sapling awarded in the camp chest
  after restoration, enabling water, basic stone generation and a tree safety net

The camp starts empty and does not provide vanilla camp loot or crop starts.
Wheat seeds come from grass; carrots and potatoes come from zombie drops. A full-height
falling-water block and bone meal can create seagrass containing a second water source.
The existing slow stick, apple and sapling restock remains planned separately.

The starting island should not assume natural access to every hostile mob. The first
controlled mob source and the point at which natural spawning becomes available remain
design decisions.

## Progression Outline

The full tiered progression, with build requirements, rewards, optional routes, and item
coverage, is in `research/ItemProgression.md`. It is backed by checked definitions in
`research/progression/` and the solver `tools/progression.py`, which expands them through
the vanilla 26.3 recipes, loot tables, and trades. The current proposal makes all 1534
in-scope items obtainable, 1125 of them on the main line. Every main unlock can be built
from earlier main-line content. Rates and runtime behaviour still need in-game validation.
Generated schematics cover the [camp](research/structures/camp-preview.html),
[mineshaft](research/structures/mineshaft-preview.html),
[pastures](research/structures/pasture-previews.html),
[first village](research/structures/village-preview.html),
[beach](research/structures/beach-preview.html) and
[trail ruins](research/structures/trail-ruins-preview.html); all six are implemented, which
completes the tier-1 main line apart from playtesting.

| Tier | Main line | Optional routes |
| --- | --- | --- |
| 0 - Starter island | Starter Island, Abandoned Camp restoration | - |
| 1 - Early Overworld | Separate animal pastures, Beach, Village (4 professions), Mineshaft, Trail Ruins | Birch, Spruce, Savanna, Dappled Forest, Flower Meadow, Mushroom Island |
| 2 - Developed Overworld | Mineshaft Depths (tuff and first diamonds), Trial Chambers, Village Professions | Dark Forest, Jungle, Bamboo, Cherry, Mangrove, Desert, Badlands, Snowy Tundra, Warm and Deep Ocean, Monster Room, Jungle Temple, Swamp Hut, Desert Well, Ocean Ruins, Shipwreck, Buried Treasure, Igloo, Camp Cache |
| 3 - Advanced Overworld | Deep Dark, Pale Garden, Dripstone Cave (renewable lava; final Overworld resource milestone), Ruined Portal (Nether access) | Lush Caves, Geode, Sulfur Caves, Ominous Trials, Ancient City, Desert Pyramid, Pillager Outpost, Woodland Mansion, Ocean Monument |
| 4 - Nether | Nether Wastes, Blaze Spawner, Fortress Crossroads, Bastion | Crimson, Warped, Soul Sand Valley, Basalt Deltas, Bastion Treasure, Village Temple |
| 5 - End | Stronghold, The End, End City | Stronghold Library, Stronghold Prison, End Highlands |

The Dripstone Cave follows the other main Overworld branches; the Nether is inaccessible
until it is completed, even if a player finds another source of obsidian. The Bastion
must provide the means to build the Stronghold activation anchor before its gold
blocks can become End portal frames. The precise anchor and the in-game enforcement
mechanisms still need design and testing.

**Decided:** Mineshaft Depths supplies tuff for the Trial Chambers, and Deep Dark
comes before Dripstone Cave without requiring pointed dripstone. Deep Dark remains
in tier 3. These changes are recorded in the progression model but are not yet
implemented in the datapack.

Each cow, pig, sheep, chicken, horse and donkey pasture is a separate enclosure using
eight dirt or grass floor blocks. Each has an elevated waterlogged-stair trough (on either
long side, so two pens can share a fence row),
mandatory species-specific feature and two-gate entrance; placing either gate last
requests activation. The first completed
pen provides the shared pasture milestone; it does not unlock the other five animals.
The island's starting 78 dirt and grass blocks remain a meaningful building constraint.
The pastures are implemented as specified in `research/structures/pasture.md`, with guide
advancements and a `skyblock:pasture` biome that enables plains flowers around the first
pen. They require the camp to be restored first.
**Decided:** the first village needs only a pasture, not the Beach: its windows may be wooden
fences instead of glass. The Beach is required for the tier-2 village professions instead.
**Decided:** the Beach erodes cobblestone, so gravel and therefore dirt become renewable there.
Resource rates should be neither a struggle nor trivial, and slow collections such as the trail
ruins finds should fill up while the player builds out the island. Playtesting made the beach six
times and the mineshaft two times slower; larger beaches are the way to higher yields.
**Decided:** unfinished builds stay marked until they are complete or their anchor is broken.
Keep the current 10% zombie iron-nugget drop for now: its incremental rewards encourage
building a mob platform. The rate can be tuned after playtesting.

Change the progression by editing the definitions and re-running the tool, then update
`research/ItemProgression.md` and the affected structure notes.

## Systems To Design

### Local Biomes and Mob Access

The preferred solution is for a completed structure to create or designate a biome
region around itself. This region should enable the appropriate passive mobs, hostile
mobs, and villager variants.

Biome JSON definitions are also being used to control feature generation for
SkyBlock world creation. The current definitions are a baseline from another SkyBlock
datapack with world structures, not yet a verified final feature set. Audit their
ordered `features` generation-step entries so only intended worldgen remains; see
`research/DatapackFeasibility.md` for the step order, the `the_end.json` example, and
the distinction between worldgen features and `/fillbiome` region changes.

If local biome changes are not practical in a datapack, use a fallback such as special
trial spawners, controlled mob spawning, or mob eggs. The fallback should preserve the
player-facing feeling of unlocking a biome without requiring a wholly custom mob system.

### Villagers and Trades

- Villager variants should reflect the biome regions the player has unlocked.
- Villagers can provide saplings, building blocks, and renewable resources after the
  appropriate biome or structure is unlocked.
- Villager breeding and transport should be meaningful parts of progression.
- Add useful trades such as copper, gold, sand, and other difficult-to-renew resources
  without making villagers the only route to progression.
- Remove or change Wandering Trader trades, especially dirt and saplings, when they
  would allow the player to bypass the intended progression.
- Wandering Traders may remain as optional support rather than a required resource source.

### Trial Spawners, Keys, and Vaults

- Use Trial Spawners, Trial Keys, Vaults, ominous variants, and cooldowns as the primary
  gating system for high-value renewable resources.
- Different structures or biome regions may provide different spawner encounters and
  vault loot.
- Special keys should initially be implemented as Trial Keys with custom data, pending
  research into the supported datapack mechanics.
- Faster or more valuable resource generation should require more complete structure
  construction, additional keys, difficult encounters, or longer cooldowns.
- Possible encounters include Parched for sand, Breezes, and other vanilla mobs added
  in the target version.

### Loot and Drops

- Modify loot tables to make normally exploration-dependent resources renewable.
- Carefully expand monster drops for resources such as sand and clay when this supports
  the progression without making structures irrelevant.
- Structure chests and vaults may provide progression-critical resources, saplings,
  keys, or building materials.

### Guidance

The datapack should communicate structure requirements through some combination of:

- A guide book or advancement tree
- Special advancements for major milestones
- In-world previews or ghosts of required structures
- Clear feedback when a structure is incomplete or successfully activated

An in-world preview is preferred if it can be implemented without requiring a large
custom asset system.

## Content Inventory

Every tree, mob, structure, and exploration resource listed in earlier drafts is now
assigned to a tier and route in `research/ItemProgression.md`. Run
`python tools/progression.py --missing` to find any item that loses its route after a
design change.

## Structure Idea Notes

Keep `research/Structures.md` as the structure-idea index. Write each full structure
idea in its own note under `research/structures/`, and connect the index, progression
outline, and related ideas with Foam wikilinks such as `[[research/structures/mineshaft]]`.

Each structure note should capture its progression role, prerequisites, player-built
requirements, validation and activation behavior, renewable rewards, related ideas,
and unresolved questions. Keep these notes exploratory until a design is chosen; record
confirmed progression decisions in this plan and implementation work in `TASKS.md`.

## Open Questions

1. What exact structure should be the first mandatory post-island milestone?
   *Decided:* replace the extinguished campfire, with a crafting table, red cushion and
   chest nearby, to restore the Abandoned Camp. The chest awards the one-off lava bucket,
   ice block and sapling.
2. Which structures are mandatory for reaching the Nether, and which are optional?
   *Decided:* the Dripstone Cave is the final main Overworld resource milestone and
   gates Nether access; its prerequisites include the other main Overworld branches.
   The Ruined Portal is the intended entry route; see `research/ItemProgression.md`.
3. How large should each biome region be, and how should overlapping regions work?
4. Can the target version's datapack features reliably identify and modify local biomes?
5. What structure validation approach is practical: block templates, key block checks,
   or a combination?
6. Should the world keep the normal day/night cycle and difficulty settings?
7. Should the datapack support multiplayer from the beginning?
8. How should the starting Abandoned Camp contribute to early progression?
   *Decided:* restoration unlocks the one-off ice, lava and sapling, then restocks the starter
   chest with small amounts of sticks, apples and oak saplings; see
   [[research/structures/abandoned-camp]].
9. Which Trial Key custom-data features are possible without resource-pack assets?
10. Which resources should be renewable through structures, vaults, trades, mob drops,
    or a combination of sources?
11. What Bastion-sourced anchor should activate the Stronghold, and how should portal
    travel be blocked until the Dripstone Cave is complete?

Tier-0 drowned copper and tier-1 redstone and glowstone from villager-to-witch conversion
are accepted as rare or specialist routes. Fortress Crossroads and the Bastion stay on
the main line, with the Bastion gating Stronghold activation.

## References & Research
- [Minecraft Wiki - Structures](https://minecraft.wiki/w/Structure)
- [Minecraft Wiki - Advancements](https://minecraft.wiki/w/Advancement)
- [Minecraft Wiki - Loot Tables](https://minecraft.wiki/w/Loot_table)
- [Minecraft Wiki - Trees](https://minecraft.wiki/w/Tree)
- See `research/Structures.md` for the structure-idea index and linked concept notes
- See `research/ItemProgression.md` for the tiered item progression and coverage
- See `research/` for detailed mechanic documentation
- See `research/DatapackFeasibility.md` for implementation feasibility notes
