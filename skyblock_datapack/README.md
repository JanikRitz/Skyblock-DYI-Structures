# Skyblock DIY Structures

## Zombie iron

Zombies drop an iron nugget with a 10% chance (12% + 2% per extra Looting level),
on any death, not only player kills. The vanilla 0.83% iron ingot entry is removed;
carrot and potato keep their vanilla rates and conditions.

## Early progression guide

This describes the current prototype. The planned revision in `PLAN.md` makes camp
restoration require only a replacement campfire and crafting table, with lava, ice
and an oak sapling awarded afterward; that revision is not implemented yet.
See the [camp preview](../research/structures/camp-preview.html) for the island
and proposed restoration.

New players receive a chat message pointing them to the Skyblock Guide advancement
tab. Vanilla advancement tabs are disabled; vanilla recipe-book unlocks remain.

Save three logs to craft a replacement campfire. Make a 5x5 floor of dirt, grass,
cobblestone or mossy cobblestone, with a five-block cobblestone cross under the fire;
add a crafting table and furnace. Place the lit campfire last, at the same height and
within one block on each horizontal axis of the original position. A single chest in
the 5x5 area is optional for activation but required to receive camp supplies.

Afterward, smelt cobblestone into stone, reuse four oak fences from the tent, and
collect nine iron nuggets from zombies to craft an ingot. Use the ingot and eight
chiseled stone bricks to craft the lodestone. The mineshaft advancement is awarded
to nearby players when a valid module activates, not merely when its anchor is placed.

## Mineshaft module

The [mineshaft preview](../research/structures/mineshaft-preview.html) shows the
checked cross-sections and a cutaway.

Anchor: `minecraft:lodestone`, placed in the tunnel floor between the two fence posts.

The tunnel interior is 3x3, the surrounding stone shell makes it 5x5, and the tunnel
must be at least 3 blocks long. A plain tunnel slice and the centre support arch:

```
  plain slice          support arch
  S S S S S            S S S S S
  S . . . S            S L L L S    L = oak log
  S . . . S            S F . F S    F = oak fence
  S . . . S            S F . F S
  S S S S S            S S A S S    A = lodestone anchor
```

Requirements:

- Shell: `minecraft:stone` on all four sides of all three slices.
- Arch: two oak fence posts, an oak log beam above them, the lodestone in the floor.
- Materials: 47 stone, 4 oak fences, 3 oak logs and 1 lodestone.
- The tunnel interior is never checked, so rails, torches and cobwebs are free.
- Longer mines are built by repeating the arch every 3 blocks; each lodestone is its
  own module.

Behaviour:

- Placing the lodestone registers a marker; the build is re-checked once per second.
- On success the module activates with a beacon sound and an action bar message.
- Every 20 seconds an active module picks one random shell block: stone becomes coal
  ore (70%) or iron ore (30%), and a mined-out air gap heals back into stone.
- Breaking the lodestone removes the module. Breaking the arch deactivates it until
  it is repaired.

