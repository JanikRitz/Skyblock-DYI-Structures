# Skyblock DIY Structures

## Zombie iron

Zombies drop an iron nugget with a 10% chance (12% + 2% per extra Looting level),
on any death, not only player kills. The vanilla 0.83% iron ingot entry is removed;
carrot and potato keep their vanilla rates and conditions.

## Early progression guide

See the [camp preview](../research/structures/camp-preview.html) for the island
and an example restoration.

New players receive a chat message pointing them to the Skyblock Guide advancement
tab. Vanilla advancement tabs are disabled; vanilla recipe-book unlocks remain.

Save three logs to craft a replacement campfire. Have a crafting table, a red cushion
and exactly one single chest (with three free slots) in the 5x5 area around the
campsite. Place the lit campfire last, at the same height and within one block on each
horizontal axis of the original position. The chest then receives one lava bucket, one
ice block and one oak sapling, and restocks small camp supplies over time.

Afterward, smelt cobblestone into stone, reuse four oak fences from the tent, and
collect nine iron nuggets from zombies to craft an ingot. Use the ingot and eight
chiseled stone bricks to craft the lodestone. The mineshaft advancement is awarded
to nearby players when a valid module activates, not merely when its anchor is placed.

## Animal pastures

After restoring the camp, build a pen and place the last oak fence gate. Each of the six
animals has its own porch feature (columns in any order, block orientation free; the water trough may
be on either long side, beside a middle floor row) and gives one pair per world; the first pen also gives
a pumpkin (handed to the player who placed the gate) and turns the surroundings into a
flowering plains biome. The **Pen Plans** advancement gives the basic rectangle, the gate
reports what is still missing, and the
[pasture previews](../research/structures/pasture-previews.html) show every block.

Existing worlds must be closed and reopened once to load the pasture and beach biomes.
Regenerate the files under `function/pasture/generated` and `advancement/guide/pasture`
with `python tools/pasture_datapack.py` instead of editing them.

## First village

After the first pasture, build the plains house, farm plot and meeting place shown in the
[village preview](../research/structures/village-preview.html) and hang the wooden door
last. Any wood works, windows may be wooden fences, and two beds, one single chest and a
light can stand anywhere inside. A door hung on a mostly finished floor lists what is
missing in chat and marks it with particles.

The first house brings two unemployed villagers, a bell and the vanilla plains-house loot.
Later houses give beds only, unless no villager is left within 48 blocks: then two new ones
move in. Villagers only take the composter, barrel, loom and fletching table; the other
professions are locked by the `minecraft:acquirable_job_site` tag.

Regenerate `function/village/generated` with `python tools/village_datapack.py` and the
preview with `python tools/structure_previews.py` instead of editing them.

## Beach

After restoring the camp, build the pond, shore and dock of the
[beach preview](../research/structures/beach-preview.html) with the water surface between
y=51 and y=64, and put the barrel on the end of the dock. The water may be 5 to 14 blocks wide,
3 to 6 long and 3 to 5 deep, and the shore 3 to 6 long; the dock may stand anywhere along it. The
banks are not checked and may have any shape, as long as 15 blocks of water are as deep as below
the dock. The sea then slowly turns the cobblestone shore into sand and the seabed into gravel
and clay, and dug-out blocks grow back. The first beach brings two turtles, a sugar cane and a
kelp. Cod, salmon and squid can spawn in the pond.

## Trail ruins

After a mineshaft and a beach, rebuild the tower, room and road of the
[trail ruins preview](../research/structures/trail-ruins-preview.html) and put the loom into the
middle of the room last. Every two minutes one gravel block of the dig sites turns suspicious;
brush it for the vanilla finds. Rare finds only appear around the loom.

Blocks marked as support are not checked. The sea adds missing ones itself; the gravel of the
ruins needs something below it. Damage pauses the site until it is repaired. Regenerate `function/beach/generated`,
`function/ruins/generated` and the beach biome with `python tools/site_datapack.py`, and the
previews with `python tools/site_previews.py`.

## Building previews

Placing the gate, door, barrel or loom of an unfinished pasture, house, beach or ruin marks the
missing blocks and shows how many are left. The markers stay until the build is complete, which
activates it, or until that block is broken. They belong to `function/preview`.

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
- Every 40 seconds an active module picks one random shell block: stone becomes coal
  ore (70%) or iron ore (30%), and a mined-out air gap heals back into stone.
- Breaking the lodestone removes the module. Breaking the arch deactivates it until
  it is repaired; ore already in the shell may stay.

