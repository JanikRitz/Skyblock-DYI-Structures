"""Verify the implemented structures inside the installed Java 26.3 GameTest server, on a disposable pack copy.

Needs a local Minecraft 26.3 installation. Run: python tools/gametest.py
"""

import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile

import pasture_datapack
import pasture_previews as layout
import site_datapack
import village_datapack as village


ROOT = Path(__file__).resolve().parents[1]
PACK = ROOT / "skyblock_datapack"
MC = Path(os.environ.get("APPDATA", "")) / ".minecraft"
VERSION = MC / "versions" / "26.3"
HEIGHT = 150
TESTS = ("pasture", "mineshaft", "village", "beach", "ruins")


def world(origin, pos, turns):
    return tuple(a + b for a, b in zip(origin, pasture_datapack.rotate(pos, turns)))


def build(origin, unlock, turns, gate, trough=0, clear=True):
    """Commands that build a complete pen except the gate which the test player places.

    Rotated pens past the first also reorder the porch columns and use default block states.
    """
    x, y, z = origin
    commands = [f"fill {x - 6} {y} {z - 6} {x + 6} {y + 3} {z + 6} minecraft:air"] if clear else []
    blocks = layout.common_blocks(trough)
    del blocks[sorted(layout.GATES)[gate]]
    order = ((-1, 0, 1, 2), (2, 1, 0, -1), (0, -1, 2, 1), (2, 1, 0, -1))[turns]
    for entry in unlock["decoration"]:
        column, height, depth = entry["pos"]
        blocks[(order[column + 1], height, depth)] = (entry["block"], "" if turns else entry.get("state", ""))
    for pos, (block, state) in blocks.items():
        block = {"pasture_floor": "dirt", "support": "oak_planks", "trough_trapdoor": "oak_trapdoor",
                 "waterlogged_oak_stairs": "oak_stairs"}.get(block, block)
        state = state.replace("north|south", "north").replace("waterlogged=true", "waterlogged=false")
        state = pasture_datapack.states(state, turns)
        target = " ".join(map(str, world(origin, pos, turns)))
        commands.append(f"setblock {target} minecraft:{block}{state}")
    return commands


def scenario():
    """Return the build functions and the manifest read by tests/Pasture.java."""
    pastures = layout.load_pastures()
    functions = {}
    manifest = []

    def pen(name, unlock, turns, gate, origin, trough=0, clear=True):
        stair = next(pos for pos, (block, _) in layout.trough_variants()[trough].items()
                     if block == "waterlogged_oak_stairs")
        positions = [origin,
                     world(origin, sorted(layout.GATES)[gate], turns),
                     world(origin, (sorted(layout.GATES)[gate][0], 1, 6), turns),
                     world(origin, stair, turns),
                     world(origin, (-1, 1, 1), turns),
                     world(origin, (0, 1, 0), turns),
                     world(origin, (1, 2, 3), turns)]
        functions[name] = build(origin, unlock, turns, gate, trough, clear)
        animal = unlock["id"].removeprefix("pasture_")
        manifest.append(" ".join([name, animal, str(turns), str(gate)] + [str(v) for pos in positions for v in pos]))

    for row, unlock in enumerate(pastures):
        animal = unlock["id"].removeprefix("pasture_")
        for turns in range(4):
            origin = (8 + 16 * turns, HEIGHT, 8 + 16 * row)
            pen(f"{animal}_{turns}", unlock, turns, (row + turns) % 2, origin, (row + turns) % 4 if row else 0)

    cow = pastures[0]
    # Mirrored cow pens sharing a fence row, troughs on their outer sides.
    pen("twin_west", cow, 0, 0, (88, HEIGHT, 56), trough=2)
    pen("twin_east", cow, 0, 1, (91, HEIGHT, 56), trough=1, clear=False)
    pen("incomplete", cow, 0, 0, (88, HEIGHT, 8))
    pen("mixed", cow, 0, 0, (88, HEIGHT, 24))
    # Only the rectangle and gates: the gate must report the rest as missing.
    pen("bare", cow, 0, 0, (88, HEIGHT, 40))
    functions["bare"] = [command for command in functions["bare"]
                         if not any(part in command for part in ("oak_stairs", "oak_trapdoor", "hay_block", "oak_slab"))]
    functions["bare"] += ["fill 87 150 38 90 152 38 minecraft:air", "setblock 91 150 41 minecraft:air"]
    functions["incomplete"].append("setblock 87 151 9 minecraft:air")
    functions["mixed"].append("setblock 87 151 22 minecraft:cobblestone")
    return functions, manifest


def village_scenario():
    """Return the build functions and the manifest read by tests/Village.java."""
    functions = {}
    manifest = []
    other = {"cobblestone": "spruce_planks", "oak_stairs": "spruce_stairs", "oak_log": "stripped_oak_log",
             "glass_pane": "oak_fence", "white_bed": "red_bed"}
    for name, turns, x, z in (("house_0", 0, 204, 112), ("house_1", 1, 228, 112), ("house_2", 2, 210, 138),
                              ("house_3", 3, 228, 136), ("bad", 1, 250, 112), ("far", 0, 220, 192)):
        origin = (x, HEIGHT, z)
        functions[name] = village.build_commands(origin, turns, other if turns == 1 else None)
        wall, bed = (0, 1, 1), (1, 1, 1)
        spots = [world(origin, pos, turns) for pos in (
            village.DOOR, (2, 1, 6), (2, 1, 3), village.CENTER, village.BELL, (2, 1, 1), wall, bed)]
        if name == "bad":
            functions[name] += [f"setblock {' '.join(map(str, spot))} minecraft:air" for spot in spots[-2:]]
        manifest.append(" ".join([name, str(turns)] + [str(value) for spot in spots for value in spot]))
    return functions, manifest


def site_scenario():
    """Return the build functions and the cells read by SkyblockTests.sites()."""
    beach, ruins = site_datapack.SITES
    other = {"mud_bricks": "bricks", "coarse_dirt": "gravel", "blue_terracotta": "terracotta",
             "red_terracotta": "white_terracotta", "yellow_glazed_terracotta": "cyan_glazed_terracotta"}
    functions = {}
    cells = []

    def add(site, name, turns, origin, stand, swap=None, blocks=None, skip=()):
        blocks = blocks or site.blocks
        functions[name] = site_datapack.build_commands(site, origin, turns, swap, blocks, skip)
        cells.extend(" ".join(map(str, (name, turns, cell, *world(origin, pos, turns))))
                     for pos, cell in sorted(blocks.items()) + [(stand, "stand")])

    def pond(name, turns, origin, size=(5, 3, 3, 3), dock=0, fence=-1, skip=()):
        blocks = site_datapack.beach_blocks(*size, dock, fence)
        add(beach, name, turns, origin, (dock, 2, 3), blocks=blocks, skip=skip)
        return blocks

    pond("beach_0", 0, (8, 62, 124), skip=("support",))
    pond("beach_1", 1, (34, 64, 120), site_datapack.BEACH_MAX, dock=6)
    pond("beach_2", 2, (60, 51, 126), (8, 4, 4, 4), dock=7, fence=1)
    pond("beach_3", 3, (78, 62, 126))
    pond("beach_bad", 1, (12, 62, 146))
    pond("beach_high", 0, (40, 65, 150))
    pond("beach_wide", 0, (60, 62, 146), (15, 3, 3, 3))
    pond("beach_open", 0, (84, 62, 146), (6, 5, 3, 3), dock=2, skip=("solid",))
    # Rounded corners, a sloping side, banks of other blocks and a bay outside the measured pond.
    natural = site_datapack.beach_blocks(9, 5, 4, 3, dock=4)
    for x, y, z in [pos for pos, cell in natural.items() if cell in ("water", "seabed")]:
        if (x in (0, 8) and (z == -2 or y < 0)) or (x, z) == (1, -2):
            natural[(x, y, z)] = "stone" if y > -4 else "support"
    for x, y, z in [pos for pos, cell in natural.items() if cell == "solid"]:
        natural[(x, y, z)] = "dirt" if (x + y + z) % 2 else "oak_leaves"
    for y in (-1, 0):
        natural[(9, y, 0)] = "bay"
        natural[(10, y, 0)] = natural[(9, y, -1)] = natural[(9, y, 1)] = "dirt"
    natural[(9, -2, 0)] = "dirt"
    natural[(8, -1, 0)] = "bay"
    add(beach, "beach_natural", 0, (14, 62, 164), (4, 2, 3), {"bay": "water"}, natural)
    puddle = {pos: "stone" if cell == "water" and pos[0] == 4 and pos[1] < 0 else cell
              for pos, cell in site_datapack.beach_blocks().items()}
    add(beach, "beach_puddle", 0, (40, 62, 164), (0, 2, 3), blocks=puddle)
    planned = {"water", "solid", "seabed", "support"}
    blocks = pond("beach_plan", 0, (96, 62, 126), (7, 3, 3, 3), skip=planned)
    functions["beach_plan_rest"] = site_datapack.build_commands(
        beach, (96, 62, 126), 0, blocks=blocks, skip=set(blocks.values()) - planned)

    for name, turns, x, z in (("ruins_0", 0, 12, 185), ("ruins_1", 1, 40, 185), ("ruins_2", 2, 64, 190),
                              ("ruins_3", 3, 84, 190), ("ruins_bad", 2, 24, 220)):
        add(ruins, name, turns, (x, HEIGHT, z), (6, 2, 3), other if turns == 1 else None)
    return functions, cells


def classpath():
    manifest = json.loads((VERSION / "26.3.json").read_text())
    jars = [VERSION / "26.3.jar"]
    for library in manifest["libraries"]:
        artifact = library["downloads"].get("artifact")
        if artifact and (MC / "libraries" / artifact["path"]).exists():
            jars.append(MC / "libraries" / artifact["path"])
    return os.pathsep.join(map(str, jars))


def java():
    if os.environ.get("JAVA_HOME"):
        return Path(os.environ["JAVA_HOME"]) / "bin" / "java.exe"
    runtime = (Path(os.environ["LOCALAPPDATA"]) / "Packages" / "Microsoft.4297127D64EC6_8wekyb3d8bbwe"
               / "LocalCache" / "Local" / "runtime" / "java-runtime-epsilon")
    return next(runtime.rglob("java.exe"), "java")


def run():
    for source in (pasture_datapack, village, site_datapack):
        for path, text in source.outputs().items():
            assert path.read_text(encoding="utf-8") == text, f"Stale: run tools/{source.__name__}.py ({path})"
    functions, manifest = scenario()
    houses, house_manifest = village_scenario()
    site_functions, cells = site_scenario()
    functions |= houses | site_functions
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
        packs = Path(tmp) / "packs"
        shutil.copytree(PACK, packs / "skyblock")
        shutil.copytree(ROOT / "tests" / "data", packs / "skyblock" / "data", dirs_exist_ok=True)
        folder = packs / "skyblock" / "data" / "skyblock_test" / "function"
        folder.mkdir(parents=True)
        for name, commands in functions.items():
            (folder / f"{name}.mcfunction").write_text("\n".join(commands) + "\n", encoding="utf-8")
        (Path(tmp) / "pens.txt").write_text("\n".join(manifest) + "\n", encoding="utf-8")
        (Path(tmp) / "sites.txt").write_text("\n".join(cells) + "\n", encoding="utf-8")
        (Path(tmp) / "houses.txt").write_text("\n".join(house_manifest) + "\n", encoding="utf-8")
        result = subprocess.run(
            [java(), "-cp", classpath(), ROOT / "tests" / "SkyblockTests.java",
             "--packs", packs, "--tests", "skyblock:*", "--report", "result.xml"],
            cwd=tmp, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=600,
            text=True, errors="replace")
    print(result.stdout)
    missing = [name for name in TESTS if f"SB_PASS {name}" not in result.stdout]
    if result.returncode or "ERROR" in result.stdout or missing:
        raise SystemExit(f"GameTest failed {missing}")


if __name__ == "__main__":
    run()
