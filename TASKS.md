# Implementation Tasks

This backlog follows the MVP timeline in the project plan. Complete tasks in order unless a dependency is explicitly marked otherwise.

## Week 1: Foundation

- [ ] Decide and record multiplayer scope and normal difficulty/day-night settings in `PLAN.md`.
  - Acceptance: both decisions are written down with their rationale.

- [ ] Create the minimal datapack skeleton for Minecraft Java Edition 26.3.
  - Scope: `load`, `tick`, one namespace, scoreboards, command storage defaults, and one advancement tab.
  - Acceptance: a fresh test world loads the pack without errors; `/reload` succeeds; the test advancement and function produce visible feedback.

- [ ] Create a repeatable clean-world test procedure.
  - Scope: document world setup, pack installation, useful commands, and how to reset progression.
  - Acceptance: another person can reproduce the baseline test without undocumented steps.

## Week 2: Structure Activation Prototype

- [x] Mineshaft module: lodestone anchor, 3x3 tunnel in a 5x5 stone shell, oak fence/log
  support arch, activation feedback, and a slow stone -> coal/iron ore conversion with
  air self-repair. See `skyblock_datapack/README.md` for the build spec.
  - Verified by `python tools/gametest.py`: block-exact checks on both axes, lodestone
    placement from many angles, ore growth and healing, damage and repair, `/reload`, and
    under 0.5 ms per second for nine modules (`research/Experiments.md`).

- [x] Zombie iron nugget drop (10%, any death) replacing the vanilla 0.83% iron ingot.

- [x] Prototype an anchor-based Abandoned Camp or Trail Ruins module.
  - Implemented as the Abandoned Camp module (e0e1ecb); campfire-anchor check refined
    in a9c85c5 (1-block horizontal tolerance, chest optional for activation).
  - Scope: detect an anchor, check required dimensions/features/materials, reject incomplete builds, and record completion once.
  - Acceptance: incomplete builds fail clearly; a valid build activates once; moving or reusing the completed anchor cannot duplicate the reward.

- [x] Prototype a limited structure transformation.
  - Done with the Beach and Trail Ruins modules.
  - Scope: transform a small set of blocks, such as gravel into suspicious gravel, and grant a structure-specific unlock.
  - Acceptance: only intended blocks change; the transformation survives `/reload`; repeated detection does not duplicate rewards.

- [x] Add the first advancement and player feedback for structure progress.
  - Added in a9c85c5: guide advancements for welcome, mineshaft, prepare_for_mining;
    camp/check feedback refined for the campfire-anchor check.
  - Scope: incomplete, successful, and already-completed messages or actionbar feedback.
  - Acceptance: each state is distinguishable during normal play and does not spam every tick.

## Item Progression

- [x] Item progression path and coverage checker: `research/ItemProgression.md`,
  definitions in `research/progression/`, solver `tools/progression.py`.
  - Every in-scope 26.3 item is obtainable; all main unlocks are buildable from main-line content.
  - Keep it green: run `python tools/progression.py` after changing any definition and
    commit the regenerated `Coverage.md` and `coverage.csv`.

- [x] Restrict starter plains spawns to zombie, skeleton, spider, and creeper.
  - Done in `plains.json`: ambient (bat), creature (all six animals), slime, witch,
    enderman, zombie villager, zombie horse and glow squid removed; the four hostiles
    keep their weights. Its features are empty, so bone meal grows flowers only in the
    pasture biome (checked by `tools/gametest.py`).
  - Open: verify in-game that one night on the island spawns only the four hostiles.

- [ ] Remove the master mason quartz block and quartz pillar trades.
  - Acceptance: a master mason offers no quartz before the Nether; a replacement trade, if
    any, is recorded in `research/progression/10-overworld-biomes.toml`.

- [x] Implement the Abandoned Camp restoration module (tier 0 main).
  - Original prototype implemented in e0e1ecb (#1); its restoration requirements and
    starting loot have since been superseded by the design task below.
  - Acceptance: a completed camp activates once; its chest restocks starter supplies
    on a cooldown; an incomplete camp gives clear feedback.

- [x] Revise the camp and starting island to match the new tier-0 design.
  - Done: the island starts with an extinguished campfire and an empty chest. Restoring
    needs a replacement lit campfire, a crafting table, a red cushion and one single chest
    with three free slots; activation awards one lava bucket, one ice block and one oak
    sapling once. `python tools/gametest.py` covers this on the real template.
  - Open playtest: a clean-world run from charcoal to cobblestone generator.

- [x] Implement separate animal pastures.
  - Done: gate-triggered activation, six species, advancements and pasture biome
    (`research/structures/pasture.md`). `python tools/gametest.py` covers all rotations,
    both gate positions, trough containment, all four trough spots, a mirrored pair sharing
    a fence row, camp requirement, incomplete and mixed
    builds, dismantle and repair, `/reload`, late joiners and bone-meal flowers.
  - Open playtests: leading horses and donkeys through the gates, unloaded-chunk edges,
    two players building at once, and blocked-interior spawn retry.
  - Acceptance: cow, pig, sheep, chicken, horse and donkey pens can be completed in
    any order. Validate the exact eight-block floor, elevated waterlogged-stair and
    trapdoor trough, mandatory species feature and either gate placed last in all four
    rotations, as specified in `research/structures/pasture.md`. Test that the trough
    stays contained and both gates admit horses/donkeys
    and that each pair can spawn safely. Simultaneous pens do not share their floors.
    The first pen unlocks the shared pasture milestone without requiring all six or
    enabling all six species in that region. Incomplete and ambiguous builds fail
    clearly; dismantling, reactivation, overlapping pens, missing chunks, multiplayer,
    repeated placement and `/reload` cannot duplicate world-wide species rewards.
    Failed spawning must leave a safely retryable reward rather than losing it.

- [x] Implement the first village (tier 1 main).
  - Done: door-triggered house, farm plot and meeting place with two villagers, a bell, house
    loot, four unlocked professions and advancements (`research/structures/village-variants.md`).
    `python tools/gametest.py` covers all rotations, other materials, incomplete builds, the
    pasture requirement, repeated doors, lost villagers, professions, `/reload` and late joiners.
  - Open playtests: a survival build from the blueprint, villagers surviving nights on the
    island, and breeding in a second house.

- [ ] Use finer raycast steps for the camp's campfire.
  - Its 0.5-block steps can miss a placed campfire the way the mineshaft's missed lodestones.
  - Acceptance: a GameTest placing the campfire from many angles never misses it.

- [x] Keep building previews visible until the build is complete or its anchor is broken.
  - Done for pastures, village houses, beaches and trail ruins, covered by `python tools/gametest.py`.
  - The mineshaft has no preview yet: its lodestone only reports activation.

- [ ] Provide the abandoned camp map from the optional hidden cache.
  - Acceptance: a valid map is obtainable there without restoring vanilla camp loot
    to the initial camp, and the cache is not required by the main line. Verify how
    its map data and destination work with vanilla camp generation disabled.

- [ ] Verify the one-source water technique in a clean world.
  - Acceptance: bone meal grows seagrass in full-height falling water from the single
    ice source, leaving another collectible source that can start an infinite pool.

- [x] Review the Beach and Trail Ruins drafts (`research/structures/beach.md`, `trail-ruins.md`).
  - Decided: dirt may become renewable at the Beach, its yields stay as drafted, the ruin buries
    one find every 120 seconds, and support blocks are never checked.

- [x] Implement the Beach module: cobblestone shore to sand, seabed to gravel and clay.
  - Acceptance: conversions follow the mineshaft pattern and never touch blocks outside the
    validated pond; cells without support are skipped; a pond at the wrong height is reported;
    the turtles and plants are awarded once.
  - Done and covered by `python tools/gametest.py`.
  - Changed after the first playtests: variable size, free banks, supports placed by the sea,
    slower waves.
  - Open playtests: how often fish spawn, turtles over longer times, the slower yields.

- [x] Implement the Trail Ruins module: dig-site gravel to suspicious gravel.
  - Acceptance: only the 19 dig sites change, and rare finds only appear in the room; brushed
    blocks renew; damage pauses the site; looms elsewhere stay silent; repeated activation and `/reload` duplicate nothing.
  - Done and covered by `python tools/gametest.py`.
  - Open playtests: getting copper for the brush at tier 1, and the pace of the finds.

- [ ] Implement the Dripstone Cave module and verify renewable lava from dripstone cauldrons.
  - Acceptance: it follows the other main Overworld branches; the single starter lava
    bucket is enough to build it; lava refills a cauldron.

- [ ] Gate Nether travel on completing the Dripstone Cave.
  - Acceptance: another obsidian source or an ordinary lit portal cannot bypass the
    gate; the intended portal works after completion. Decide and test the enforcement
    mechanism, including reload and multiplayer behavior.

- [ ] Design and implement a Bastion-sourced Stronghold activation anchor.
  - Acceptance: choose and document its block, sourcing and activation rules. Without
    the Bastion, gold blocks cannot become End portal frames; after its completion,
    a player can acquire the anchor and activate a valid Stronghold.

- [ ] Update the planned Overworld material routes for the new order.
  - Acceptance: Mineshaft Depths supplies tuff before Trial Chambers, and Deep Dark
    does not require pointed dripstone before Dripstone Cave; verify both in-game.

## Feasibility Gates

- [ ] [EXP] Test `/fillbiome` precision on a small island region.
  - Target: Week 3
  - Acceptance: record actual boundary behavior, biome checks, and at least one spawn result in `research/Experiments.md`.
  - Decision: use approximate biome regions or switch to datapack-owned zones with controlled spawning.

- [ ] [EXP] Test one trial spawner and one vault reward loop.
  - Target: Week 4
  - Acceptance: custom spawner configuration, reward loot, key use, cooldown, and ominous behavior are each observed in-game.
  - Decision: determine whether custom key data works; otherwise use vanilla keys plus location, unlock state, or conversion logic.

- [ ] [EXP] Test one gated villager trade and one Wandering Trader bypass removal.
  - Target: Week 5
  - Acceptance: the intended villager trade is available only after its unlock; the bypass trade cannot provide the restricted resource; a non-trade route remains available.

- [ ] [EXP] Measure chunked `execute if blocks` validation for a realistic module.
  - Target: Week 6
  - Acceptance: record command count, activation time, loaded-chunk requirements, and the largest practical module size.
  - Decision: choose targeted checks, chunked template checks, or a smaller modular structure standard.

## MVP Completion

- [ ] Complete one vertical slice from starter island to the next progression milestone.
  - Acceptance: a clean-world player can build the prototype structure, activate its resource loop, receive its biome/mob or encounter unlock, and reach the next milestone without operator commands.

- [ ] Run the MVP regression pass.
  - Acceptance: `/reload`, incomplete/valid/repeated activation, reset behavior, prior unlock persistence, loot, trades, and a two-player test all pass.
