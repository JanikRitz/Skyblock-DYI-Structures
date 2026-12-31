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
import village_datapack as village


ROOT = Path(__file__).resolve().parents[1]
PACK = ROOT / "skyblock_datapack"
MC = Path(os.environ.get("APPDATA", "")) / ".minecraft"
VERSION = MC / "versions" / "26.3"
HEIGHT = 150
TESTS = ("pasture", "mineshaft", "village")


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
             "oak_fence": "glass_pane", "white_bed": "red_bed"}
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
    for source in (pasture_datapack, village):
        for path, text in source.outputs().items():
            assert path.read_text(encoding="utf-8") == text, f"Stale: run tools/{source.__name__}.py ({path})"
    functions, manifest = scenario()
    houses, house_manifest = village_scenario()
    functions |= houses
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
        packs = Path(tmp) / "packs"
        shutil.copytree(PACK, packs / "skyblock")
        shutil.copytree(ROOT / "tests" / "data", packs / "skyblock" / "data", dirs_exist_ok=True)
        folder = packs / "skyblock" / "data" / "skyblock_test" / "function"
        folder.mkdir(parents=True)
        for name, commands in functions.items():
            (folder / f"{name}.mcfunction").write_text("\n".join(commands) + "\n", encoding="utf-8")
        (Path(tmp) / "pens.txt").write_text("\n".join(manifest) + "\n", encoding="utf-8")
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
