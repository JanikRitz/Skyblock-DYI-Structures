# Pasture

**Status:** Proposed build specifications; not implemented or tested in Minecraft.
See the [generated blueprints](pasture-previews.html) for isometric sketches, exact
layer maps, block states and material lists. Regenerate them with
`python tools\pasture_previews.py` after changing the layouts.

## Progression Role

The six animal pastures are independent tier-1 biome seeds, available in any order
after restoring the camp. The first valid pen of each species gives one pair of that
species. The first pen also establishes the shared pasture milestone, plains region
and one pumpkin; it must not unlock the other five animals. Existing optional biome
routes remain alternative sources for some species.

Each active pen reserves eight separate dirt/grass blocks. Six active pens therefore
use 48 of the island's initial 78, leaving 30 for other purposes. Only simultaneously
active pens need separate floors; the proposed dismantling rules are below.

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
| Trough support | One solid support at `(3,0,1)` beneath the stair. |
| Elevated trough | One waterlogged bottom oak stair at `(3,1,1)`, straight and facing east, with its open side against the dry fence at `(2,1,1)`. Put the two upright oak trapdoors specified below on its other sides. |
| Fences and gates | At `y=1`, put oak fence on the boundary ring, except closed oak fence gates at `(0,1,4)` and `(1,1,4)`, each facing north or south. Both gates span the entrance; they are rotated with the layout. |

Supports are oak planks and/or cobblestone: **21 solid blocks total**, not 21
additional blocks beneath the floor. The pen also needs **14 oak
fences, two oak fence gates, eight dirt/grass blocks, one oak stair and two oak
trapdoors**, plus the feature materials below. The stair sits one block above the pen
floor and needs one water source placement from a reusable bucket. A renewable water
pool avoids consuming the generator's water source.

Put a trapdoor at each coordinate below, attaching it to the stair and opening it
upright so its panel is against the stair. Its `half` and `waterlogged` states are
unrestricted. Place the stair and trapdoors before adding water, and keep the adjacent
fence at `(2,1,1)` dry (`waterlogged=false`). The stair's full face points away from
the fence and the trapdoors cover its north and south sides. This relies on the dry
fence and Java waterlogging behavior, rather than a solid wall beside the pen.
**Containment and placement order still require an in-game check.**

| Trapdoor position | Required state |
| --- | --- |
| `(3,1,0)` | `facing=north,open=true` |
| `(3,1,2)` | `facing=south,open=true` |

The two-gate entrance is intended to give horses and donkeys room to pass. The
interior is deliberately small; test passage and safe pair spawning for every animal
in-game before accepting this geometry.

## Mandatory Species Features

These are not optional decorations: their arrangement selects the species. Only the
specified blocks may occupy the eight feature slots `x=-1..2, y=1..2, z=-2`; the
other feature slots must be air at activation. The exact feature positions and required
states are shown in the [blueprints](pasture-previews.html) and stored in each animal's
`decoration` field in `research/progression/10-overworld-biomes.toml`.
Additional decoration outside the checked spaces is allowed.

| Species | Feature and additional materials, beyond the shared construction |
| --- | --- |
| Cow | Covered hay feeder: **1 hay block, 1 oak fence, 2 bottom oak slabs**. The hay requires nine wheat. |
| Pig | Feeding station: **1 composter, 1 closed bottom oak trapdoor**. |
| Sheep | Canopy: **2 oak fences, 2 white wool stairs**, bottom half, straight, facing south. The starter tent contains 18 recoverable white wool stairs. |
| Chicken | Covered coop: **1 closed bottom oak trapdoor, 1 oak fence, 2 bottom oak slabs**. |
| Horse | Hitching arch: **4 vertical oak logs, 2 oak fences**. |
| Donkey | Hitching post and storage: **1 chest, 1 vertical oak log, 1 oak fence**. The chest's contents are unrestricted. |

For example, the cow's two slabs are directly over the hay and fence at
`(0,2,-2)` and `(1,2,-2)`; the horse's two fence blocks form the top of the arch,
between the two-block-high log posts at `x=-1` and `x=2`. A sheep canopy is made
from the starter tent, not from wool that would first require sheep. Seeds for the
cow's wheat come from bone-mealed grass. The solver checks item reachability, not the
quantities, geometry, exact placement or interaction safety described here.

## Proposed Activation and Lifecycle

1. Build the whole layout including the water, mandatory feature and one closed gate.
   **Place the other oak fence gate last** to request activation. Either of the two
   gate positions can be placed last; both identify the same pen.
2. The checker tries the two possible gate offsets and four rotations, checks the
   shared layout including the waterlogged stair and upright trough trapdoors, clear
   interior and exact feature slots, and resolves exactly one
   species. Missing pieces, ambiguous matches and overlapping active floors fail
   with useful, non-spamming feedback; they do not consume anything.
3. On success, record the pen and the world-wide first reward for its species
   persistently, then safely spawn that species' pair in the clear interior. Grant
   the shared pasture milestone and pumpkin only on the first successful pasture.
   If safe spawning cannot be completed, report the problem and retain a pending
   reward for retry rather than losing it or creating duplicates.
4. Replacing gates, rotating or rebuilding a pen, reopening the world and `/reload`
   must not duplicate a species' one-time pair or the shared reward. Do not enable
   natural spawns of uncompleted species merely because the plains region exists.
   Rebuilding a completed species may restore its active pen but gives no new pair.
5. A dismantled pen is no longer active once its structure fails revalidation; its
   floor may then be reused for a different species. Its original species reward
   remains claimed. Overlapping active floor footprints are forbidden, including
   after loading chunks or moving a gate.

This proposes one first pair **per species per world**, not an endlessly repeatable
summoning station. Replacement after accidental animal loss is not yet designed.
Persistence, safe spawn positions, detection of placed gates, unloaded chunks,
multiplayer races, rotations, mob fit and `/fillbiome` behavior all still need
implementation and in-game tests.

## Rewards and Unlocks

- Cow, pig, sheep, chicken, horse or donkey from its own completed pen; mules by
  breeding horse and donkey.
- Bone meal on grass: short/tall grass, bush and the plains flower gradient.
- Plains villager type for villagers spawned or born in the region.
- One pumpkin from the first pasture.

## Open Questions

- How large is the plains region, and do farm-animal variants follow later biome regions?
- How should players recover if they lose both animals of a species?
- Should zombie horses be enabled here?

## Related Notes

- [[research/Structures]]
- [[research/structures/village-variants]]
- [[research/structures/flower-meadow]]
- [[research/structures/savanna]]
