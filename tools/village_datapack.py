"""Generate the rotated village house checks from the layout below.

The hand-written entry points live in skyblock_datapack/data/skyblock/function/village;
everything that depends on the layout is written by this script.
"""

import shutil

from pasture_datapack import DATA, rel, rotate, turn


FUNCTIONS = DATA / "function" / "village" / "generated"
NS = "skyblock:village/generated"

# Positions are (x, y, z): x east, y up, z south, with the front door facing south.
# The shell is the size of the vanilla plains_small_house templates.
DOOR = (2, 1, 4)
CENTER = (2, 1, 2)
BELL = (4, 2, 7)
SETTLERS = ((2, 1, 2), (2, 1, 3))
INTERIOR = [(x, y, z) for y in (1, 2, 3) for z in (1, 2, 3) for x in (1, 2, 3)]
# The two villagers and the way through the door need this space.
CLEAR = [(2, y, z) for y in (1, 2) for z in (2, 3)]
BEDS = 2
# chests/village/village_plains_house fills at most nine slots.
MAX_USED_SLOTS = 27 - 9

# category: accepted predicate; the building block depends on the position.
ACCEPTED = {
    "floor": "#skyblock:village_wall",
    "frame": "#minecraft:logs",
    "wall": "#skyblock:village_wall",
    "window": "#skyblock:village_window",
    "roof": "#skyblock:village_roof",
    "path": "#skyblock:village_path",
    "farmland": "minecraft:farmland",
    "water": "minecraft:water[level=0]",
    "composter": "minecraft:composter",
    "base": "#skyblock:village_wall",
}
CATEGORIES = tuple(ACCEPTED) + ("clear", "bell")


def ring(low, high):
    """The outline of the square low..high, as (x, z)."""
    span = range(low, high + 1)
    return [(x, z) for z in span for x in span if x in (low, high) or z in (low, high)]


def stair(x, z, low, high):
    """Roof stairs climb towards the middle of the house."""
    if z == low:
        return "facing=south"
    if z == high:
        return "facing=north"
    return "facing=east" if x == low else "facing=west"


def shell():
    """Return {position: (category, example block, example state)} for all exact checks."""
    blocks = {}
    for y in range(4):
        for x, z in ring(0, 4):
            if x in (0, 4) and z in (0, 4):
                blocks[(x, y, z)] = ("frame", "oak_log", "axis=y")
            else:
                blocks[(x, y, z)] = ("floor" if y == 0 else "wall", "cobblestone", "")
    for x in range(1, 4):
        for z in range(1, 4):
            blocks[(x, 0, z)] = ("floor", "oak_planks", "")
    for pos in ((2, 2, 0), (0, 2, 2), (4, 2, 2)):
        blocks[pos] = ("window", "oak_fence", "")
    for y in (1, 2):
        del blocks[(DOOR[0], y, DOOR[2])]

    for y, (low, high) in ((4, (-1, 5)), (5, (0, 4)), (6, (1, 3))):
        for x, z in ring(low, high):
            blocks[(x, y, z)] = ("roof", "oak_stairs", stair(x, z, low, high))
    for y, corners in ((4, (0, 4)), (5, (1, 3)), (6, (2, 2))):
        for x, z in ring(*corners):
            blocks[(x, y, z)] = ("roof", "oak_planks", "")

    for z in range(5, 9):
        blocks[(2, 0, z)] = ("path", "cobblestone", "")
    for x in range(3, 6):
        for z in range(6, 9):
            blocks[(x, 0, z)] = ("path", "cobblestone", "")
    blocks[(BELL[0], BELL[1] - 1, BELL[2])] = ("base", "cobblestone", "")

    for x in range(-1, 2):
        for z in range(6, 9):
            blocks[(x, 0, z)] = ("farmland", "farmland", "moisture=7")
    blocks[(0, -1, 7)] = ("base", "cobblestone", "")
    blocks[(0, 0, 7)] = ("water", "water", "")
    blocks[(1, 0, 6)] = ("base", "cobblestone", "")
    blocks[(1, 1, 6)] = ("composter", "composter", "")
    return blocks


def furniture():
    """An example arrangement; only the counts inside the house are checked."""
    return {
        (1, 1, 2): ("white_bed", "facing=north,part=foot"),
        (1, 1, 1): ("white_bed", "facing=north,part=head"),
        (3, 1, 2): ("white_bed", "facing=north,part=foot"),
        (3, 1, 1): ("white_bed", "facing=north,part=head"),
        (2, 1, 1): ("chest", "facing=south"),
        (2, 3, 3): ("wall_torch", "facing=north"),
    }


def local(pos, turns, dy=0.0):
    """Offset of a layout position from the centre of the lower door block."""
    x, y, z = rotate(tuple(a - b for a, b in zip(pos, DOOR)), turns)
    return rel((x, y + dy, z))


def checks():
    """Yield (category, position, accepted predicates, hint block)."""
    for pos, (category, block, _) in sorted(shell().items()):
        yield category, pos, (ACCEPTED[category],), "minecraft:" + block
    for pos in CLEAR:
        yield "clear", pos, ("minecraft:air",), "minecraft:barrier"
    yield "bell", BELL, ("minecraft:air", "minecraft:bell"), "minecraft:barrier"


def unless(pos, accepted, turns):
    return "execute " + " ".join(f"unless block {local(pos, turns)} {predicate}" for predicate in accepted)


def functions():
    files = {}
    for turns in range(4):
        inside = f"execute positioned {local(CENTER, turns)} run function {NS}"
        files[f"check_r{turns}"] = (
            [f"scoreboard players set #{category} sb.vi 0" for category in CATEGORIES]
            + [f"{unless(pos, accepted, turns)} run scoreboard players add #{category} sb.vi 1"
               for category, pos, accepted, _ in checks()]
            + [f"{inside}/interior", "scoreboard players set #miss sb.vi 0"]
            + [f"scoreboard players operation #miss sb.vi += #{name} sb.vi"
               for name in CATEGORIES + ("bed_miss", "chest_miss", "light_miss")])
        files[f"hints_r{turns}"] = [
            f"{unless(pos, accepted, turns)} run particle "
            f'minecraft:block_marker{{block_state:"{block}"}} {local(pos, turns)} 0 0 0 0 1 force @s'
            for _, pos, accepted, block in checks() if block != "minecraft:water"
        ] + [f"{unless(pos, accepted, turns)} run particle minecraft:dust{{color:[0.25,0.5,1.0],scale:2.0}} "
             f"{local(pos, turns, 0.7)} 0 0 0 0 1 force @s"
             for _, pos, accepted, block in checks() if block == "minecraft:water"]
        files[f"found_r{turns}"] = [
            f"setblock {local(BELL, turns)} minecraft:bell keep",
            f"{inside}/fill_chest",
            f"function {NS}/settle_r{turns}",
        ]
        files[f"settle_r{turns}"] = [f"summon minecraft:villager {local(pos, turns, -0.5)}" for pos in SETTLERS]

    cells = [rel(tuple(a - b for a, b in zip(pos, CENTER))) for pos in INTERIOR]
    files["interior"] = (
        [f"scoreboard players set #{name} sb.vi 0"
         for name in ("beds", "chests", "slots", "lights", "bed_miss", "chest_miss", "light_miss")]
        + [line for cell in cells for line in (
            f"execute if block {cell} #minecraft:beds[part=head] run scoreboard players add #beds sb.vi 1",
            f"execute if block {cell} minecraft:chest run scoreboard players add #chests sb.vi 1",
            f"execute if block {cell} minecraft:chest[type=single] store result score #slots sb.vi "
            f"run data get block {cell} Items",
            f"execute if block {cell} #skyblock:village_light run scoreboard players add #lights sb.vi 1")]
        + [f"execute unless score #beds sb.vi matches {BEDS}.. run scoreboard players set #bed_miss sb.vi 1",
           "execute unless score #chests sb.vi matches 1 run scoreboard players set #chest_miss sb.vi 1",
           "# Only the founding house receives loot and needs the free slots.",
           f"execute unless score #founded sb.vi matches 1 if score #slots sb.vi matches {MAX_USED_SLOTS + 1}.. "
           "run scoreboard players set #chest_miss sb.vi 1",
           "execute unless score #lights sb.vi matches 1.. run scoreboard players set #light_miss sb.vi 1"])
    files["fill_chest"] = [
        f"execute if block {cell} minecraft:chest[type=single] run "
        f"loot insert {cell} loot minecraft:chests/village/village_plains_house" for cell in cells]

    files["candidates"] = [line for turns in range(4) for line in (
        f"function {NS}/check_r{turns}",
        f"execute if score #miss sb.vi < #best sb.vi run scoreboard players set #best_id sb.vi {turns}",
        "scoreboard players operation #best sb.vi < #miss sb.vi")]
    for name in ("check", "hints", "found", "settle"):
        files[name] = [f"execute if score #best_id sb.vi matches {turns} run return run function {NS}/{name}_r{turns}"
                       for turns in range(4)]
    return files


def requirements():
    """The items of the example build, in the form of the progression model's build list."""
    alternatives = {"farmland": "dirt|grass_block", "oak_fence": "glass_pane|oak_fence", "white_bed": "#beds",
                    "wall_torch": "torch", "water": "water_bucket"}
    blocks = {block for _, block, _ in shell().values()} | {block for block, _ in furniture().values()}
    return {alternatives.get(block, block) for block in blocks | {"oak_door"}}


def build_commands(origin, turns, swap=None):
    """Commands that build the example without its door, for the GameTest."""
    commands = []
    blocks = {pos: (block, state) for pos, (_, block, state) in shell().items()} | furniture()
    for pos, (block, state) in sorted(blocks.items(), key=lambda item: ("torch" in item[1][0], item[0][1])):
        block = (swap or {}).get(block, block)
        x, y, z = (a + b for a, b in zip(origin, rotate(pos, turns)))
        state = turn(state, turns)
        commands.append(f"setblock {x} {y} {z} minecraft:{block}" + (f"[{state}]" if state else ""))
    return commands


def outputs():
    """Return every generated file as {path: text}."""
    return {FUNCTIONS / f"{name}.mcfunction": "\n".join(lines) + "\n" for name, lines in functions().items()}


def main():
    files = outputs()
    shutil.rmtree(FUNCTIONS, ignore_errors=True)
    FUNCTIONS.mkdir(parents=True)
    for path, text in files.items():
        path.write_text(text, encoding="utf-8", newline="\n")
    print(f"Wrote {len(files)} files to {FUNCTIONS}")


if __name__ == "__main__":
    main()
