# Mineshaft

**Status:** Tier 1 module implemented and covered by `python tools\gametest.py`; tier 2
Depths module proposed
The [mineshaft preview](mineshaft-preview.html) shows a tier-1 cutaway and all three
required cross-sections, derived from the datapack's structure checks.

## Progression Role

Main-line resource milestone: tier 1 coal and iron, tier 2 Depths module for gold,
redstone, lapis, tuff, cobwebs, cave spiders and the first diamonds.

## Build and Activation

Two modules share the lodestone anchor and stone shell.

- **Mineshaft (tier 1, main, implemented):** a 5x5 `stone` tunnel with an `oak_fence`
  and `oak_log` support arch over a `lodestone`; see the datapack README for the exact
  layout. Every 40 seconds one random block of the tunnel is
  picked; shell stone becomes coal ore (70%) or iron ore (30%), about 25 ores per hour and
  module. The first version was twice as fast.
- **Mineshaft Depths (tier 2, main, proposed):** a lower corridor of the same module
  extended with `oak_planks` supports, `rail`, `torch` and a `chest_minecart`. Deep
  shell stone converts to tuff and gold, redstone and lapis ore. Tuff makes Trial
  Chambers buildable before the tier-3 Dripstone Cave. A cave spider trial spawner
  (vanilla `trial_chamber/small_melee/cave_spider` config) wakes in the corridor and
  cobwebs regrow around it; the chest minecart acts as a vault.

## Rewards and Unlocks

- Tier 1: coal ore and iron ore (raw iron, coal) only. The vanilla
  `chests/abandoned_mineshaft` table is deliberately *not* used here because it contains
  diamonds and enchanted golden apples.
- Tier 2 depths: gold ore, redstone ore, lapis ore, tuff and cobwebs; cave spiders; the cave
  spider spawner ejects `spawners/trial_chamber/key` trial keys and consumables, and the
  keys open the minecart vault with `chests/abandoned_mineshaft` loot (rails, name tags,
  first diamonds, golden and enchanted golden apples, the Bounce disc).
- Copper ore comes from [[research/structures/dripstone-cave]]; diamond and deepslate ores
  from [[research/structures/deep-dark]].

## Related Notes

- [[research/Structures]]
- [[research/structures/dripstone-cave]]
- [[research/structures/monster-room]]
- [[research/structures/trial-chambers]]

## Open Questions

- Is the Depths module a longer version of the same tunnel or the separate hanging track?
- Can a trial spawner key drop open a vault that uses a non-trial loot table in-game?