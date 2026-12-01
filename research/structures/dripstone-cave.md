# Dripstone Cave

**Status:** Design proposal from the item progression pass; not implemented

## Progression Role

Overworld resource milestone associated with renewable lava and obsidian production.

## Build and Activation

Tier 2 main, after the Mineshaft. A tall `stone`/`cobblestone` cave with small water
pools (`water_bucket`, `lava_bucket` for the lava drip) around a `coal_block` anchor.
Activation converts ceiling stone to dripstone blocks with pointed dripstone, some wall
stone to copper ore (vanilla dripstone caves have larger copper blobs) and the floor to
tuff. Drowned spawn in the pools, as in vanilla aquifers.

## Rewards and Unlocks

Dripstone blocks, pointed dripstone, copper ore (raw copper), tuff and drowned.
Pointed dripstone under a lava source fills cauldrons, giving renewable lava and
obsidian (process `dripstone_lava`). Unlocks [[research/structures/sulfur-caves]] and
[[research/structures/amethyst-geode]].

## Related Notes

- [[research/Structures]]
- [[research/structures/mineshaft]]
- [[research/structures/monster-room]]
- [[research/structures/sulfur-caves]]
- [[research/structures/trial-chambers]]

## Open Questions

- Coal block or iron block anchor? The proposal uses the coal block.
- Is tuff on the cave floor acceptable, or should tuff move to a deeper module?
- What is the activation and cooldown behavior?