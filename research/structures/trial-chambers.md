# Trial Chambers

**Status:** Design proposal from the item progression pass; not implemented

## Progression Role

Tier 2 main-line combat and Vault milestone: the first renewable diamonds and breezes.
Ominous trials are a tier 3 optional extension after the Deep Dark.

## Build and Activation

Tier 2 main, after the Mineshaft Depths, which supplies tuff. The player builds a
chamber from `tuff_bricks`, `polished_tuff`, `chiseled_tuff`, `cut_copper`,
`copper_grate` and a `copper_door`, with `chiseled_tuff_bricks` spawner pedestals and a
`copper_block` in the reward alcove, and brings a `trial_key` (from the Mineshaft Depths
cave spider spawner). Pedestals become trial spawners using the vanilla configs
(breeze, zombie, husk, spider, cave spider, skeleton, stray, bogged, silverfish, slime);
the copper block becomes a vault. Decorated pots with the flow, guster and scrape sherds
are placed, because those sherds only exist on pre-decorated chamber pots.

**Ominous Trial Chambers (tier 3, optional):** after the Deep Dark, a deepslate tile wing
with a second copper block becomes an ominous vault. An ominous bottle (Bad Omen) makes
the spawners ominous; they eject ominous trial keys.

## Rewards and Unlocks

- Normal: `chests/trial_chambers/reward` vault loot (diamonds, emeralds, ominous
  bottles, wind charges, trident, bolt template, guster pattern, Precipice), the corridor,
  entrance, intersection, barrel, supply chests, corridor pots and dispensers, trial keys
  and spawner consumables; breeze rods and wind charges from breezes.
- Ominous: `chests/trial_chambers/reward_ominous` (heavy core -> mace with breeze rods,
  flow template and pattern, Creator disc, enchanted golden apples, diamond/emerald
  blocks) and the ominous spawner keys and drops.

## Related Notes

- [[research/Structures]]
- [[research/structures/mineshaft]]
- [[research/structures/desert-well]]
- [[research/structures/jungle-temple]]

## Open Questions

- What is the smallest useful player-built Trial Chamber?
- Should spawner configs depend on the local biome region (husk, stray, bogged)?
- Can the datapack place pre-decorated pots that re-form after being broken?
- Which key, cooldown, spawner, and Vault mechanics work in-game?