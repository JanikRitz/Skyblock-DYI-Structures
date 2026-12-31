"""Generate the checks and slow conversions of the Beach and the Trail Ruins.

The ruins have one layout, checked in four rotations. The beach has a range of sizes, so its
functions measure the pond from the barrel and check it in local coordinates (^left ^up ^forward,
looking from the shore out to sea).

The hand-written entry points live in skyblock_datapack/data/skyblock/function/beach and ruins;
everything that depends on the layouts below is written by this script.
"""

from dataclasses import dataclass
import json
import shutil

from pasture_datapack import DATA, PLAINS, rel, rotate


@dataclass(frozen=True)
class Category:
    """One kind of checked block: the predicates it accepts, an example block and its report line."""
    accepted: tuple[str, ...]  # empty: anything solid
    block: str
    report: str
    # Predicates while the site is active; None leaves the block to the player and the conversion.
    keep: tuple[str, ...] | None = ()


@dataclass(frozen=True)
class Site:
    name: str
    objective: str
    anchor: tuple[int, int, int]
    anchor_block: str
    blocks: dict[tuple[int, int, int], str]
    categories: dict[str, Category]
    # Items of the progression model's build list that the layout alone does not show.
    extra: frozenset[str]
    items: dict[str, str]

    @property
    def folder(self):
        return DATA / "function" / self.name / "generated"

    @property
    def functions(self):
        return f"skyblock:{self.name}/generated"

    def cells(self, category):
        return sorted(pos for pos, name in self.blocks.items() if name == category)

    def local(self, pos, turns, dy=0.0):
        """Offset of a layout position from the centre of the anchor block."""
        x, y, z = rotate(tuple(a - b for a, b in zip(pos, self.anchor)), turns)
        return rel((x, y + dy, z))


# Positions are (x, y, z): x east, y up, z south.
BARREL = (0, 2, 1)
LOOM = (6, 1, 2)
# The two finds of the first ruin, next to the loom.
FIRST_FINDS = (((5, 1, 2), "common"), ((7, 1, 2), "rare"))


# Smallest and largest beach: water width, water length, water depth, shore length.
BEACH_MIN = (5, 3, 3, 3)
BEACH_MAX = (14, 6, 5, 6)
# Water columns that must reach the depth below the dock; banks may fill the rest of the pond.
DEEP_MIN = BEACH_MIN[0] * BEACH_MIN[1]


def beach_blocks(width=5, length=3, depth=3, shore=3, dock=0, fence=-1):
    """A pond open to a shore. y=0 is the water surface and the sand; the shore starts at z=3.

    The barrel stands over column `dock`; `fence` is the side of the dock with the fences. The
    "solid" walls are only an example of a bank that holds the water.
    """
    blocks = {}
    for x in range(width):
        for z in range(3 - length, 3):
            blocks[(x, -depth - 1, z)] = "support"
            blocks[(x, -depth, z)] = "seabed"
            for y in range(1 - depth, 1):
                blocks[(x, y, z)] = "water"
        for y in range(1 - depth, 1):
            blocks[(x, y, 2 - length)] = "solid"
            if y < 0:
                blocks[(x, y, 3)] = "solid"
        for z in range(3, 3 + shore):
            blocks[(x, 0, z)] = "shore"
            if z > 3:
                blocks[(x, -1, z)] = "support"
    for z in range(3 - length, 3):
        for y in range(1 - depth, 1):
            blocks[(-1, y, z)] = blocks[(width, y, z)] = "solid"
    for z in (1, 2, 3):
        blocks[(dock + fence, 1, z)] = blocks[(dock, 1, z)] = "oak_planks"
    for z in (1, 2):
        blocks[(dock + fence, 2, z)] = "oak_fence"
    blocks[(dock, 2, 1)] = "barrel"
    return blocks


def ruins_blocks():
    """The three parts of a vanilla ruin: a broken tower, the room next to it and the road in front."""
    blocks = {}
    for x in range(5):
        for z in range(5):
            corner = x in (0, 4) and z in (0, 4)
            blocks[(x, 0, z)] = "support"
            if 0 < x < 4 and 0 < z < 4:
                blocks[(x, 1, z)] = blocks[(x, 2, z)] = "support"
                blocks[(x, 3, z)] = "dig_common"
                continue
            # Corner pillars with buried arches, as in tower_1.
            blocks[(x, 1, z)] = "ruin_wall" if corner else "fill"
            blocks[(x, 2, z)] = "ruin_wall"
            blocks[(x, 3, z)] = "ruin_wall" if 2 in (x, z) else "glazed"
            # The top is broken towards the room and the road, which is also the way up.
            if x + z < 6:
                blocks[(x, 4, z)] = "tower_terracotta"
            if x + z < 3:
                blocks[(x, 5, z)] = "tower_terracotta"
    # The room uses the tower's east side as its fourth wall.
    for x, z in [(x, z) for x in (5, 6, 7) for z in (0, 4)] + [(8, z) for z in (1, 2, 3)]:
        blocks[(x, 0, z)] = "support"
        blocks[(x, 1, z)] = blocks[(x, 2, z)] = "ruin_wall"
        if z < 3:
            blocks[(x, 3, z)] = "room_terracotta"
    # The front wall is broken down to a step.
    del blocks[(6, 2, 4)]
    for x in (5, 6, 7):
        for z in (1, 2, 3):
            blocks[(x, 0, z)] = "support"
            blocks[(x, 1, z)] = "dig_rare"
    blocks[LOOM] = "loom"
    for x in range(9):
        for z in (5, 6, 7):
            blocks[(x, 0, z)] = "road"
    blocks[(1, 1, 6)] = blocks[(7, 1, 7)] = "dig_common"
    return blocks


def same(predicate, block, report):
    return Category((predicate,), block, report, (predicate,))


BEACH = Site(
    "beach", "sb.be", BARREL, "minecraft:barrel", beach_blocks(),
    {
        "dock": Category((), "oak_planks", "Dock: planks or fences missing, or no shore below its end"),
        "shore": Category(("#skyblock:beach_shore",), "cobblestone", "Shore: cobblestone missing"),
        "seabed": Category(("#skyblock:beach_seabed",), "cobblestone", "Seabed below the water: cobblestone missing"),
        "water": Category(("minecraft:water[level=0]", "#skyblock:beach_plants"), "light_blue_stained_glass",
                          "Water sources missing"),
        # While the beach is active, a bucket of missing water is no damage.
        "flood": Category(("minecraft:water", "#skyblock:beach_plants"), "light_blue_stained_glass", ""),
    },
    frozenset(), {"water": "water_bucket"})

RUINS = Site(
    "ruins", "sb.ru", LOOM, "minecraft:loom", ruins_blocks(),
    {
        "ruin_wall": same("#skyblock:ruins_wall", "mud_bricks", "Mud bricks or bricks missing"),
        "tower_terracotta": same("#minecraft:terracotta", "blue_terracotta", "Terracotta missing on the tower"),
        "room_terracotta": same("#minecraft:terracotta", "red_terracotta", "Terracotta missing on the room"),
        "glazed": same("#minecraft:glazed_terracotta", "yellow_glazed_terracotta",
                       "Glazed terracotta missing in the tower's band"),
        "fill": same("#skyblock:ruins_fill", "coarse_dirt", "Gravel, coarse dirt or dirt missing in the arches"),
        "road": same("#skyblock:ruins_road", "cobblestone", "Road: cobblestone, stone or stone bricks missing"),
        "dig_common": Category(("#skyblock:ruins_dig_site",), "gravel",
                               "Gravel missing on the tower or the road", None),
        "dig_rare": Category(("#skyblock:ruins_dig_site",), "gravel", "Gravel missing around the loom", None),
    },
    frozenset({"brush"}),
    {"mud_bricks": "bricks|mud_bricks", "coarse_dirt": "gravel", "blue_terracotta": "terracotta",
     "red_terracotta": "terracotta",
     "yellow_glazed_terracotta": "yellow_glazed_terracotta|blue_glazed_terracotta|red_glazed_terracotta"})

SITES = (BEACH, RUINS)
HINT = "0 0 0 0 1 force @a[distance=..48]"


def wrong(site, pos, accepted, turns):
    """An execute condition that holds while the block at the position is not accepted."""
    where = site.local(pos, turns)
    if not accepted:
        return f"if block {where} #minecraft:replaceable"
    return " ".join(f"unless block {where} {predicate}" for predicate in accepted)


def pick(site, cells, turns, function):
    """Run a function at the cell whose index is in #cell."""
    return [f"execute if score #cell {site.objective} matches {index} positioned {site.local(pos, turns)} "
            f"run return run function skyblock:{site.name}/{function}" for index, pos in enumerate(cells)]


def common_functions(site):
    files = {}
    objective = site.objective
    checked = sorted((pos, name) for pos, name in site.blocks.items() if name in site.categories)
    xs, _, zs = zip(*site.blocks)
    corners = [(x, site.anchor[1], z) for x in (min(xs), max(xs)) for z in (min(zs), max(zs))]
    for turns in range(4):
        files[f"check_r{turns}"] = (
            [f"scoreboard players set #{name} {objective} 0" for name in site.categories]
            + [f"execute {wrong(site, pos, site.categories[name].accepted, turns)} "
               f"run scoreboard players add #{name} {objective} 1" for pos, name in checked]
            + [f"scoreboard players set #miss {objective} 0"]
            + [f"scoreboard players operation #miss {objective} += #{name} {objective}" for name in site.categories])

        files[f"hints_r{turns}"] = []
        for pos, name in checked:
            category = site.categories[name]
            files[f"hints_r{turns}"].append(
                f"execute {wrong(site, pos, category.accepted, turns)} run particle "
                f'minecraft:block_marker{{block_state:"minecraft:{category.block}"}} {site.local(pos, turns)} {HINT}')

        # -1: partly unloaded, 0: intact, 1 and more: damaged.
        files[f"keep_r{turns}"] = (
            [f"scoreboard players set #keep {objective} -1"]
            + [f"execute unless loaded {site.local(pos, turns)} run return 0" for pos in corners]
            + [f"scoreboard players set #keep {objective} 0"]
            + [f"execute {wrong(site, pos, site.categories[name].keep, turns)} "
               f"run scoreboard players add #keep {objective} 1"
               for pos, name in checked if site.categories[name].keep is not None])
        files[f"start_r{turns}"] = [
            f'summon minecraft:marker ~ ~ ~ {{Tags:["{objective}","{objective}.on","{objective}.r{turns}"]}}']

    files["candidates"] = [line for turns in range(4) for line in (
        f"function {site.functions}/check_r{turns}",
        f"execute if score #miss {objective} < #best {objective} run scoreboard players set #best_id {objective} {turns}",
        f"scoreboard players operation #best {objective} < #miss {objective}")]
    files["report"] = [
        f"execute if score #{name} {objective} matches 1.. run tellraw @s "
        f'[{{"text":" - {category.report}: ","color":"gray"}},'
        f'{{"score":{{"name":"#{name}","objective":"{objective}"}}}}]' for name, category in site.categories.items()]
    return files


def at(left=0, up=0, forward=0):
    return " ".join(f"^{value}" if value else "^" for value in (left, up, forward))


def beach_wrong(pos, category):
    wrong_block = " ".join(f"unless block {pos} {predicate}" for predicate in BEACH.categories[category].accepted)
    if category in ("water", "flood"):
        # Solid blocks inside the pond are banks.
        return f"if block {pos} #skyblock:beach_open {wrong_block}"
    return wrong_block


def marker(block, pos):
    return f'particle minecraft:block_marker{{block_state:"minecraft:{block}"}} {pos} {HINT}'


def beach_functions():
    """Checks for every size; #left, #right, #far, #depth and #rows hold the measured pond.

    The water surface below the barrel is ^ ^-2 ^. Water rows lie at forward -1..#far, shore rows
    at forward -2 and behind.
    """
    files = {}
    ns = BEACH.functions
    max_left, max_far, max_depth, max_rows = BEACH_MAX[0] - 1, BEACH_MAX[1] - 2, BEACH_MAX[2], BEACH_MAX[3]

    def limit(name, value):
        return f"if score #{name} sb.be matches {value}"

    for prefix in ("", "hint_"):
        def action(category, pos):
            if prefix:
                return marker(BEACH.categories[category].block, pos)
            return f"scoreboard players add #{category} sb.be 1"

        # One row of the pond's width, from its cell in the barrel's column.
        cells = [("left", n, n) for n in range(max_left + 1)] + [("right", n, -n) for n in range(1, max_left + 1)]
        for category in ("shore", "seabed", "water", "flood"):
            # The ground only matters where the pond reaches down to it.
            files[f"{prefix}row_{category}"] = [
                f"execute {limit(side, f'{n}..')} "
                + (f"if block {at(left, 1)} #skyblock:beach_open " if category == "seabed" else "")
                + f"{beach_wrong(at(left), category)} run {action(category, at(left))}"
                for side, n, left in cells]

        def rows(category, cells):
            return [f"execute {condition} positioned {at(0, up, forward)} run function {ns}/{prefix}row_{category}"
                    for condition, up, forward in cells]

        def water(category):
            return rows(category, [(f"{limit('depth', f'{d + 1}..')} {limit('far', f'{f}..')}", -2 - d, f)
                                   for d in range(max_depth) for f in range(-1, max_far + 1)])

        ground = [(f"{limit('depth', d)} {limit('far', f'{f}..')}", -2 - d, f)
                  for d in range(BEACH_MIN[2], max_depth + 1) for f in range(-1, max_far + 1)]
        files[f"{prefix}area"] = (
            water("water") + rows("seabed", ground)
            + rows("shore", [(limit("rows", f"{n}.."), -2, -1 - n) for n in range(1, max_rows + 1)]))
        if not prefix:
            files["area"] += rows("deep", ground)
            files["row_deep"] = [f"execute {limit(side, f'{n}..')} if block {at(left, 1)} #skyblock:beach_water "
                                 "run scoreboard players add #deep sb.be 1" for side, n, left in cells]
            files["keep_area"] = water("flood")

        # The dock: fences on its left or right side, and the shore below its landward end.
        for side, sign in (("left", 1), ("right", -1)):
            parts = [(at(x, -1, f), "#minecraft:planks", "oak_planks") for x in (0, sign) for f in (0, -1, -2)]
            parts += [(at(sign, 0, f), "#minecraft:wooden_fences", "oak_fence") for f in (0, -1)]
            parts.append((at(0, -2, -2), "#skyblock:beach_shore", "cobblestone"))
            files[f"{prefix}dock_{side}"] = [
                f"execute unless block {pos} {predicate} run "
                + (marker(block, pos) if prefix else "scoreboard players add #dock sb.be 1")
                for pos, predicate, block in parts]
    del files["hint_row_flood"]

    # Measure up to the first solid block; -1 means that the pond is still open on that side.
    def measure(name, first, last, position, accepted, result):
        return [f"scoreboard players set #{name} sb.be -1"] + [
            f"execute if score #{name} sb.be matches -1 unless block {position(n)} {accepted} "
            f"run scoreboard players set #{name} sb.be {result(n)}" for n in range(first, last + 1)]

    pond = "#skyblock:beach_open"
    shore = "#skyblock:beach_shore"
    lines = ["scoreboard players set #size sb.be 0"]
    for name, sign in (("left", 1), ("right", -1)):
        lines += measure(name, 1, max_left + 2, lambda n: at(sign * n, -2), pond, lambda n: n - 1)
        # Beyond the first shore row only water continues the pond, not the air up to the next build.
        lines.append(f"function {ns}/shore_{name}")
        files[f"shore_{name}"] = measure(
            "edge", 1, max_left + 2, lambda n: at(sign * n, -2, -2), shore, lambda n: n - 1) + [
            f"execute if score #edge sb.be matches -1 run scoreboard players set #edge sb.be {max_left + 1}",
            f"execute if score #{name} sb.be matches -1 run scoreboard players set #{name} sb.be {max_left + 1}",
        ] + [f"execute if score #edge sb.be matches {n} if score #{name} sb.be matches {n + 1}.. "
             f"unless block {at(sign * (n + 1), -2)} minecraft:water[level=0] "
             f"run scoreboard players set #{name} sb.be {n}" for n in range(max_left + 1)]
    lines += measure("far", 1, max_far + 1, lambda n: at(0, -2, n), pond, lambda n: n - 1)
    lines += measure("depth", 0, max_depth, lambda n: at(0, -2 - n), pond, lambda n: n)
    lines += measure("rows", 1, max_rows + 1, lambda n: at(0, -2, -1 - n), shore, lambda n: n - 1)
    lines += [
        f"execute if score #far sb.be matches -1 if block {at(0, -2, max_far + 1)} minecraft:water[level=0] "
        "run scoreboard players set #size sb.be 1",
        f"execute if score #depth sb.be matches -1 if block {at(0, -2 - max_depth)} minecraft:water[level=0] "
        "run scoreboard players set #size sb.be 1",
        # Without a bank at the back, the water itself ends the pond.
        f"execute if score #far sb.be matches -1 run function {ns}/open_sea",
        f"execute if score #far sb.be matches ..0 run scoreboard players set #far sb.be {BEACH_MIN[1] - 2}",
        f"execute if score #depth sb.be matches ..2 run scoreboard players set #depth sb.be {BEACH_MIN[2]}",
        f"execute if score #rows sb.be matches -1 run scoreboard players set #rows sb.be {max_rows}",
        f"execute if score #rows sb.be matches ..2 run scoreboard players set #rows sb.be {BEACH_MIN[3]}",
        f"function {ns}/width",
        f"execute if score #width sb.be matches {BEACH_MAX[0] + 1}.. run function {ns}/too_wide",
    ]
    files["measure"] = lines
    files["open_sea"] = [
        f"execute if score #far sb.be matches {n - 1 if n > 1 else -1} if block {at(0, -2, n)} minecraft:water[level=0] "
        f"run scoreboard players set #far sb.be {n}" for n in range(1, max_far + 1)]
    files["width"] = ["scoreboard players set #width sb.be 1",
                      "scoreboard players operation #width sb.be += #left sb.be",
                      "scoreboard players operation #width sb.be += #right sb.be"]
    files["too_wide"] = ["scoreboard players set #size sb.be 1",
                         f"execute if score #left sb.be matches {max_left + 1}.. "
                         f"run scoreboard players set #left sb.be {max_left}",
                         f"scoreboard players set #right sb.be {max_left}",
                         "scoreboard players operation #right sb.be -= #left sb.be",
                         f"function {ns}/width"]

    parts = ("size", "dock", "shore", "seabed", "water", "small")
    for side, other in (("left", "right"), ("right", "left")):
        files[f"check_{side}"] = (
            [f"scoreboard players set #{name} sb.be 0" for name in parts[1:] + ("deep",)]
            + [f"function {ns}/measure", f"function {ns}/dock_{side}"]
            # A pond that is too narrow grows away from the fences.
            + [f"execute if score #width sb.be matches ..{n} run scoreboard players add #{other} sb.be 1"
               for n in range(1, BEACH_MIN[0])]
            + [f"function {ns}/width", f"function {ns}/area",
               f"execute if score #water sb.be matches 0 unless score #deep sb.be matches {DEEP_MIN}.. "
               "run scoreboard players set #small sb.be 1",
               "scoreboard players set #miss sb.be 0"]
            + [f"scoreboard players operation #miss sb.be += #{name} sb.be" for name in parts])
        files[f"hints_{side}"] = [f"function {ns}/hint_dock_{side}", f"function {ns}/hint_area"]
        kept = ("dock", "flood")
        files[f"keep_{side}"] = (
            [f"scoreboard players set #{name} sb.be 0" for name in kept + ("keep",)]
            + [f"function {ns}/dock_{side}", f"function {ns}/keep_area"]
            + [f"scoreboard players operation #keep sb.be += #{name} sb.be" for name in kept])
        files[f"start_{side}"] = [
            f'summon minecraft:marker ~ ~ ~ {{Tags:["sb.be","sb.be.on","sb.be.sized","sb.be.{side}","sb.be.new"]}}',
            "execute as @e[type=minecraft:marker,tag=sb.be.new,distance=..0.5] run function skyblock:beach/size"]

    # Eight ways to stand on the dock: four directions, fences left or right.
    ways = [(yaw, side) for yaw in (180, -90, 0, 90) for side in ("left", "right")]
    files["candidates"] = [line for number, (yaw, side) in enumerate(ways) for line in (
        "scoreboard players set #dock sb.be 0",
        f"execute rotated {yaw} 0 run function {ns}/dock_{side}",
        f"execute if score #dock sb.be < #best sb.be run scoreboard players set #best_id sb.be {number}",
        "scoreboard players operation #best sb.be < #dock sb.be")]
    for name in ("check", "hints", "start"):
        files[name] = [f"execute if score #best_id sb.be matches {number} rotated {yaw} 0 "
                       f"run return run function {ns}/{name}_{side}" for number, (yaw, side) in enumerate(ways)]
    files["keep"] = [f"execute if entity @s[tag=sb.be.{side}] run return run function {ns}/keep_{side}"
                     for side in ("left", "right")]
    files["report"] = [
        f"execute if score #{name} sb.be matches 1.. run tellraw @s "
        f'[{{"text":" - {BEACH.categories[name].report}: ","color":"gray"}},'
        f'{{"score":{{"name":"#{name}","objective":"sb.be"}}}}]' for name in parts[1:-1]]
    return files


def ruins_functions():
    files = common_functions(RUINS)
    rare = RUINS.cells("dig_rare")
    common = rare + RUINS.cells("dig_common")
    for turns in range(4):
        files[f"bury_r{turns}"] = [
            "# One find in three is rare, and rare finds only appear in the room.",
            "execute store result score #kind sb.ru run random value 1..3",
            f"execute if score #kind sb.ru matches 3 run return run function {RUINS.functions}/rare_r{turns}",
            f"execute store result score #cell sb.ru run random value 0..{len(common) - 1}",
        ] + pick(RUINS, common, turns, "bury_common")
        files[f"rare_r{turns}"] = [f"execute store result score #cell sb.ru run random value 0..{len(rare) - 1}"] + pick(
            RUINS, rare, turns, "bury_rare")
        files[f"first_r{turns}"] = [f"execute positioned {RUINS.local(pos, turns)} run function skyblock:ruins/bury_{kind}"
                                    for pos, kind in FIRST_FINDS]
    return files


# Functions run through the rotation of the best candidate (as the player) or of the marker.
BY_CANDIDATE = ("check", "hints", "start", "first")
BY_MARKER = ("keep", "bury")


def functions(site):
    if site is BEACH:
        return beach_functions()
    files = ruins_functions()
    for name in BY_CANDIDATE:
        files[name] = [f"execute if score #best_id {site.objective} matches {turns} "
                       f"run return run function {site.functions}/{name}_r{turns}" for turns in range(4)]
    for name in BY_MARKER:
        files[name] = [f"execute if entity @s[tag={site.objective}.r{turns}] "
                       f"run return run function {site.functions}/{name}_r{turns}" for turns in range(4)]
    return files


def requirements(site):
    """The items of the example build, in the form of the progression model's build list."""
    blocks = {site.categories[name].block if name in site.categories and name != "water" else name
              for name in site.blocks.values() if name not in ("support", "solid")}
    return {site.items.get(block, block) for block in blocks} | site.extra


def beach_biome():
    """The starter island's biome with the animals of vanilla beaches, oceans and rivers."""
    data = json.loads(PLAINS.read_text(encoding="utf-8"))
    spawns = data["attributes"]["minecraft:gameplay/natural_mob_spawns"]["argument"]["spawns_by_category"]

    def spawn(mob, weight, low, high):
        return {"type": f"minecraft:{mob}", "weight": weight,
                "count": {"type": "minecraft:uniform", "min_inclusive": low, "max_inclusive": high}}

    spawns["creature"] = [spawn("turtle", 5, 2, 5)]
    spawns["water_ambient"] = [spawn("cod", 10, 3, 6), spawn("salmon", 5, 1, 5)]
    spawns["water_creature"] = [spawn("squid", 1, 1, 4)]
    return data


def build_commands(site, origin, turns, swap=None, blocks=None, skip=()):
    """Commands that build a layout without its anchor, for the GameTest."""
    commands = []
    examples = {name: category.block for name, category in site.categories.items()}
    examples |= {"support": "cobblestone", "solid": "cobblestone", "water": "water"}
    for pos, name in sorted((blocks or site.blocks).items(), key=lambda item: (item[1] == "water", item[0][1])):
        if name in skip or name == site.anchor_block.removeprefix("minecraft:"):
            continue
        block = examples.get(name, name)
        block = (swap or {}).get(block, block)
        x, y, z = (a + b for a, b in zip(origin, rotate(pos, turns)))
        commands.append(f"setblock {x} {y} {z} minecraft:{block}")
    return commands


def outputs():
    """Return every generated file as {path: text}."""
    files = {site.folder / f"{name}.mcfunction": "\n".join(lines) + "\n"
             for site in SITES for name, lines in functions(site).items()}
    files[DATA / "worldgen" / "biome" / "beach.json"] = json.dumps(beach_biome(), indent=2) + "\n"
    return files


def main():
    files = outputs()
    for site in SITES:
        shutil.rmtree(site.folder, ignore_errors=True)
        site.folder.mkdir(parents=True)
    for path, text in files.items():
        path.write_text(text, encoding="utf-8", newline="\n")
    print(f"Wrote {len(files)} files")


if __name__ == "__main__":
    main()
