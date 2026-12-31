# Stronghold

**Status:** Main End-access concept; chosen progression design, activation needs a prototype

## Progression Role

Player-built gateway to the End (tier 5 main, after the Bastion). Generated
Strongholds are disabled (`structure_set/strongholds.json` is empty), so the portal room is
the only way into the End.

## Build and Activation

The player builds a portal room close to the vanilla palette: stone bricks with cracked
(and optionally mossy) variants, stone brick stairs and slabs, iron bars on the windows,
torches, a lava pool under the portal and a raised staircase. End Portal Frames cannot be
obtained in survival, so the player places 12 Gold Blocks in the 5x5 frame ring (corners
empty). Activation requires an anchor the player can build using a Bastion-sourced
resource; its exact materials and placement are not decided. Validation converts the gold blocks into empty, inward-facing End Portal Frames and
places the vanilla silverfish spawner on the stairs. The player then inserts 12 Eyes of
Ender (ender pearl + blaze powder) to open the portal.

Eye of Ender inputs on the main line: blaze powder from [[research/structures/blaze-spawner]];
ender pearls from endermen, assumed to spawn in the Nether Wastes region (vanilla Nether
Wastes spawns endermen). The Cleric's master trade (5 emeralds -> ender pearl) is a backup.

## Rewards and Unlocks

- End access ([[research/structures/the-end]]).
- Silverfish spawner (no drops; mainly flavour and XP).
- A crossing-room chest that refills as a vault with `chests/stronghold_crossing`.
- Optional modules: [[research/structures/stronghold-library]] and
  [[research/structures/stronghold-prison]].

## Related Notes

- [[research/Structures]]
- [[research/structures/nether-fortress]]
- [[research/structures/blaze-spawner]]
- [[research/structures/the-end]]

## Open Questions

- Can a datapack reliably set `end_portal_frame` with the correct `facing` from a validated
  gold-block ring, and does the vanilla portal activation then work normally?
- Should gold blocks be the cost, or something cheaper or more thematic?
- How strict should validation be (frame ring, lava and stairs only, or the full room)?
- What Bastion-sourced material should form the activation anchor?