# Pasture

**Status:** Implemented in the datapack and covered by `python tools\gametest.py`
(Java 26.3 GameTest server). Not yet playtested by hand.
See the [generated blueprints](pasture-previews.html) for isometric sketches, exact
layer maps, block states and material lists. After changing the layouts, run
`python tools\pasture_previews.py` and `python tools\pasture_datapack.py`.

## Progression Role

The six animal pastures are independent tier-1 biome seeds, available in any order
after restoring the camp. The first valid pen of each species gives one pair of that
species. The first pen also establishes the shared pasture milestone, plains region
and one pumpkin; it must not unlock the other five animals. Existing optional biome
routes remain alternative sources for some species.

Each active pen reserves eight separate dirt/grass blocks. Six active pens therefore
use 48 of the island's initial 78, leaving 30 for other purposes. Only simultaneously
active pens need separate floors; see the dismantling rules below.

## Shared Construction

Coordinates are relative to the pen: **x east, z south, y up**. The first floor
block is `(0, 0, 0)`. Rotate the entire layout and directional block states together
for the other three cardinal orientations; the following coordinates describe the
unrotated version.

| What | Required positions |
| --- | --- |
| Floor | All eight positions `x=0..1, y=0, z=0..3`: dirt or grass blocks, in any mix. Keep their `y=1` and `y=2` positions clear. |
| Boundary support | At `y=0`, the complete 4-by-6 ring around the floor: `x=-1..2` at `z=-1,4`, and `x=-1,2` at `z=0..3`. |
| Feature porch | Four supports at `x=-1..2, y=0, z=-2`. |
| Trough support | One solid support beneath the trough stair. |
| Elevated trough | One waterlogged bottom oak stair, straight, facing away from the pen, with its open side against a dry boundary fence. Put two upright oak trapdoors on its other sides. |
| Fences and gates | At `y=1`, put oak fence on the boundary ring, except closed oak fence gates at `(0,1,4)` and `(1,1,4)`, each facing north or south. Both gates span the entrance; they are rotated with the layout. |

Supports are oak planks and/or cobblestone: **21 solid blocks total**, not 21
additional blocks beneath the floor. The pen also needs **14 oak
fences, two oak fence gates, eight dirt/grass blocks, one oak stair and two oak
trapdoors**, plus the feature materials below. The stair sits one block above the pen
floor and needs one water source placement from a reusable bucket. A renewable water
pool avoids consuming the generator's water source.

Put a trapdoor on each free side of the stair, opened
upright so its panel is against the stair. Its `half` and `waterlogged` states are
unrestricted. Place the stair and trapdoors before adding water, and keep the fence
behind the stair dry. The stair's full face points away from the pen and the trapdoors
cover its north and south sides. This relies on the dry fence and Java waterlogging
behavior, rather than a solid wall beside the pen. The GameTest confirms the water
stays in the stair.

### Trough placement

The trough may be on **either long side**, beside either of the **two middle floor rows**
(`z=1` or `z=2`). Drawn (and shown by the highlighting until you start one) is the first
row of this table; a partly built trough is highlighted at the closest of the four.

| Stair | Stair facing | Trapdoor facing north / south | Support | Dry fence |
| --- | --- | --- | --- | --- |
| `(3,1,1)` | east | `(3,1,0)` / `(3,1,2)` | `(3,0,1)` | `(2,1,1)` |
| `(3,1,2)` | east | `(3,1,1)` / `(3,1,3)` | `(3,0,2)` | `(2,1,2)` |
| `(-2,1,1)` | west | `(-2,1,0)` / `(-2,1,2)` | `(-2,0,1)` | `(-1,1,1)` |
| `(-2,1,2)` | west | `(-2,1,1)` / `(-2,1,3)` | `(-2,0,2)` | `(-1,1,2)` |

### Sharing a fence row

Two pens can share one long side (saving 6 fences and 6 supports), mirrored or with one
turned 180°. Each needs its own floor, and each trough goes on an outer side: a trough
on the shared side would block the neighbour's interior. So at most two pens sit side
by side. With both porches on the same end, the porches share one column, which must be
empty or identical for both; the horse feature uses all four columns, so a horse pen can
only share a row with a neighbour turned 180°.

The two-gate entrance is intended to give horses and donkeys room to pass. Pairs of
all six species spawn and stay inside the pen in the GameTest; leading a horse or
donkey through the gates still needs a playtest.

## Mandatory Species Features

These are not optional decorations: they select the species. The porch has four columns
(`x=-1..2`, `y=1..2`, `z=-2`). **The columns may be in any order** (a donkey's chest and
log post may be swapped or moved) and **only block types count**: facing, axis and slab
half are free. A column itself must stay intact, and unused slots must be air at
activation. The drawn layouts are shown in the [blueprints](pasture-previews.html) and
stored in each animal's `decoration` field in
`research/progression/10-overworld-biomes.toml`.
Additional decoration outside the checked spaces is allowed.

| Species | Feature and additional materials, beyond the shared construction |
| --- | --- |
| Cow | Covered hay feeder: **1 hay block, 1 oak fence, 2 oak slabs**. The hay requires nine wheat. |
| Pig | Feeding station: **1 composter, 1 oak trapdoor**. |
| Sheep | Canopy: **2 oak fences, 2 white wool stairs**. The starter tent contains 18 recoverable white wool stairs. |
| Chicken | Covered coop: **1 oak trapdoor, 1 oak fence, 2 oak slabs**. |
| Horse | Hitching arch: **two 2-high oak log posts, 2 raised oak fences**. |
| Donkey | Hitching post and storage: **1 chest, 1 oak log with 1 oak fence on top**. The chest's contents are unrestricted. |

In the drawn layouts the cow's two slabs are directly over the hay and fence, and the
horse's two fences form the top of the arch between the log posts. A sheep canopy is made
from the starter tent, not from wool that would first require sheep. Seeds for the
cow's wheat come from bone-mealed grass. The solver checks item reachability, not the
quantities, geometry, exact placement or interaction safety described here.

## Activation and Lifecycle

1. Restore the Abandoned Camp first. Build the whole layout including the water,
   mandatory feature and one closed gate, then **place the other oak fence gate last**.
   Either of the two gate positions can be placed last; both identify the same pen.
2. The checker tries both gate positions in all four rotations and checks the shared
   layout, clear interior and porch (in any column order). A nearly complete pen reports the
   problems by category in chat and shows the wrong or missing blocks as particle
   markers, which stay until the gate is broken or the pen is complete and activates by itself.
   Unrelated gates stay silent. Nothing is consumed.
3. The first valid pen of a species claims that species' world-wide pair. The first pen
   overall also gives one pumpkin to the builder and turns the region into the
   `skyblock:pasture` biome (26 by 26 blocks, 16 high, around the pen). If an animal
   cannot spawn because the interior is blocked, it stays pending and is retried.
4. Replacing gates, rebuilding, reopening the world and `/reload` give no second pair
   or pumpkin. The pasture biome has the starter island's hostile spawns only, so no
   uncompleted species spawns naturally.
5. Every five seconds, pens in loaded chunks are rechecked. A broken pen is released
   and its floor can be reused; its species stays claimed. An open gate or a block
   placed inside does not release a pen. Active floors cannot overlap.

This gives one first pair **per species per world**, not an endlessly repeatable
summoning station. Replacement after accidental animal loss is not yet designed.

### Implementation

- Hand-written entry points: `skyblock_datapack/data/skyblock/function/pasture/`.
- Rotated checks, spawns, guide advancements and the pasture biome are generated by
  `tools/pasture_datapack.py` from each animal's `decoration` field.
- The pasture biome is a custom biome: an existing world must be closed and reopened
  once (`/reload` is not enough) after installing the pack.
- Still to playtest: unloaded-chunk edges, two players building at the same moment,
  and leading horses or donkeys through the gates.

### Advancements

Under the Abandoned Camp in the Skyblock Guide tab: **Pen Plans** (the rectangle and
gates only; placing a gate reports and marks what is still missing, including porch and
trough), **First Pasture**, one per species (naming its porch feature in a few words),
**Full Farmyard** (all six, 100 experience) and **Stubborn Offspring** (breed a mule). Pasture progress is
shared with every player; breeding a mule is personal.

## Rewards and Unlocks

- Cow, pig, sheep, chicken, horse or donkey from its own completed pen; mules by
  breeding horse and donkey.
- Bone meal on grass in the pasture biome: short grass, bush and the plains flower
  gradient. Outside it, bone meal grows short grass only.
- Plains villager type for villagers spawned or born in the region.
- One pumpkin from the first pasture.

## Open Questions

- Is one 26 by 26 region around the first pen large enough, and do farm-animal variants
  follow later biome regions?
- How should players recover if they lose both animals of a species?
- Should zombie horses be enabled here?

## Related Notes

- [[research/Structures]]
- [[research/structures/village-variants]]
- [[research/structures/flower-meadow]]
- [[research/structures/savanna]]
