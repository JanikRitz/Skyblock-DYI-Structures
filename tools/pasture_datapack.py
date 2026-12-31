"""Generate the rotated pasture checks, spawns and advancements from the progression definitions.

The hand-written entry points live in skyblock_datapack/data/skyblock/function/pasture;
everything that depends on the layout is written by this script.
"""

import json
import shutil
from pathlib import Path

import pasture_previews as layout


ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "skyblock_datapack" / "data" / "skyblock"
PLAINS = ROOT / "skyblock_datapack" / "data" / "minecraft" / "worldgen" / "biome" / "plains.json"
NS = "skyblock:pasture/generated"

ANIMALS = layout.ANIMALS
FACINGS = ("north", "east", "south", "west")
COMMON = ("floor", "support", "fence", "gate", "trough", "water", "interior")
INTERIOR = sorted((x, y, z) for x, _, z in layout.FLOOR for y in (1, 2))
# Both spawn points are centred between the two floor columns, two blocks apart.
SPAWNS = ((0.5, 0.5, 0.5), (0.5, 0.5, 2.5))

TITLES = {
    "cow": ("Moo-ving In", "minecraft:hay_block", "Add a hay bale and a fence, each with a slab on top, to the porch."),
    "pig": ("Trough Life", "minecraft:composter", "Add a composter and a trapdoor to the porch."),
    "sheep": ("Counting Sheep", "minecraft:white_wool", "Add two fences with wool stairs on top to the porch."),
    "chicken": ("Coop Dreams", "minecraft:egg", "Add a trapdoor and a fence, each with a slab on top, to the porch."),
    "horse": ("Hold Your Horses", "minecraft:saddle", "Add two 2-high log posts and two raised fences to the porch."),
    "donkey": ("Pack Animal", "minecraft:chest", "Add a chest and a log with a fence on top to the porch."),
}
PLANS = (
    "Fence a 4x6 cobblestone or plank rectangle, dirt inside. "
    "Gates on a short side show what's missing."
)


def rotate(pos, turns):
    x, y, z = pos
    for _ in range(turns):
        x, z = -z, x
    return x, y, z


def turn(state, turns):
    parts = []
    for part in filter(None, state.split(",")):
        key, value = part.split("=")
        if key == "facing":
            value = FACINGS[(FACINGS.index(value) + turns) % 4]
        parts.append(f"{key}={value}")
    return ",".join(parts)


def rel(pos):
    return " ".join("~" if value == 0 else f"~{value:g}" for value in pos)


def states(state, turns, drop=()):
    parts = [part for part in turn(state, turns).split(",") if part and part.split("=")[0] not in drop]
    return f"[{','.join(parts)}]" if parts else ""


def common_checks(turns, keep=False):
    """Yield (category, position, [accepted predicates], hint block) for the layout without the trough."""
    for pos, (block, state) in sorted(layout.shared_blocks().items()):
        world = rotate(pos, turns)
        if block == "pasture_floor":
            yield "floor", world, ["#skyblock:pasture_floor"], "minecraft:dirt"
        elif block == "support":
            yield "support", world, ["#skyblock:pasture_support"], "minecraft:oak_planks"
        elif block == "oak_fence":
            yield "fence", world, ["minecraft:oak_fence" + states(state, turns)], "minecraft:oak_fence"
        elif block == "oak_fence_gate":
            accepted = ["minecraft:oak_fence_gate" + states(f"facing={side}" + ("" if keep else ",open=false"), turns)
                        for side in ("north", "south")]
            yield "gate", world, accepted, "minecraft:oak_fence_gate"
    if not keep:
        for pos in INTERIOR:
            yield "interior", rotate(pos, turns), ["minecraft:air"], "minecraft:barrier"


def trough_checks(variant, turns):
    """Yield (category, position, "if"/"unless", predicate, hint block) for one trough spot."""
    for pos, (block, state) in sorted(variant.items()):
        world = rotate(pos, turns)
        if block == "support":
            yield "support", world, "unless", "#skyblock:pasture_support", "minecraft:oak_planks"
        elif block == "oak_fence":
            # A missing fence is already counted by common_checks.
            yield "water", world, "if", "minecraft:oak_fence[waterlogged=true]", "minecraft:oak_fence"
        elif block == "trough_trapdoor":
            yield ("trough", world, "unless", "minecraft:oak_trapdoor" + states(state, turns),
                   "minecraft:oak_trapdoor")
        elif block == "waterlogged_oak_stairs":
            yield ("trough", world, "unless", "minecraft:oak_stairs" + states(state, turns, drop=("waterlogged",)),
                   "minecraft:oak_stairs")
            yield "water", world, "unless", "minecraft:oak_stairs[waterlogged=true]", None


def best_trough(turns):
    """Set #trough_miss to the wrong blocks of the closest trough spot, #trough_variant to that spot."""
    lines = ["scoreboard players set #trough_miss sb.pa 99"]
    for number, variant in enumerate(layout.trough_variants()):
        lines.append("scoreboard players set #v sb.pa 0")
        lines += [count(pos, [predicate], "#v", test) for _, pos, test, predicate, _ in trough_checks(variant, turns)]
        lines += [f"execute if score #v sb.pa < #trough_miss sb.pa run "
                  f"scoreboard players set #trough_variant sb.pa {number}",
                  "scoreboard players operation #trough_miss sb.pa < #v sb.pa"]
    return lines


def feature_checks(variant, turns, keep=False):
    """Yield (position, predicate, hint block); unused slots must be empty only on activation."""
    for pos in sorted(layout.FEATURE_SLOTS):
        if pos in variant:
            block = "minecraft:" + variant[pos]
            yield rotate(pos, turns), block, block
        elif not keep:
            yield rotate(pos, turns), "minecraft:air", "minecraft:barrier"


def best_variant(unlock, turns, keep=False):
    """Set #feature to the wrong blocks of the closest porch column order, #variant to that order."""
    lines = ["scoreboard players set #feature sb.pa 99"]
    for number, variant in enumerate(layout.porch_variants(unlock)):
        lines.append("scoreboard players set #v sb.pa 0")
        lines += [count(pos, [predicate], "#v") for pos, predicate, _ in feature_checks(variant, turns, keep)]
        lines += [f"execute if score #v sb.pa < #feature sb.pa run scoreboard players set #variant sb.pa {number}",
                  "scoreboard players operation #feature sb.pa < #v sb.pa"]
    return lines


def condition(pos, accepted, test="unless"):
    return " ".join(f"{test} block {rel(pos)} {predicate}" for predicate in accepted)


def count(pos, accepted, score, test="unless"):
    return f"execute {condition(pos, accepted, test)} run scoreboard players add {score} sb.pa 1"


def hint(pos, accepted, block, test="unless"):
    x, y, z = pos
    place = condition(pos, accepted, test)
    if not block:
        # Water has no usable marker of its own; show it above the trough once its stair exists.
        block = "minecraft:light_blue_stained_glass"
        place = f"if block {rel(pos)} minecraft:oak_stairs {place}"
        y += 0.7
    return (f'execute {place} run particle minecraft:block_marker{{block_state:"{block}"}} '
            f"{rel((x, y, z))} 0 0 0 0 1 force @a[distance=..48]")


def offsets(candidate):
    """Candidate = rotation * 2 + which of the two gate positions was placed last."""
    turns, gate = divmod(candidate, 2)
    x, y, z = rotate(sorted(layout.GATES)[gate], turns)
    return turns, (-x, -y, -z)


def functions(pastures):
    files = {}
    candidates = []
    activate = []
    keep_dispatch = []
    diagnose = []

    for turns in range(4):
        checks = list(common_checks(turns))
        files[f"common_r{turns}"] = [f"scoreboard players set #{name} sb.pa 0" for name in COMMON] + [
            count(pos, accepted, f"#{category}") for category, pos, accepted, _ in checks]
        files[f"hints_r{turns}"] = [hint(pos, accepted, block) for _, pos, accepted, block in checks]

        files[f"trough_r{turns}"] = best_trough(turns)
        files[f"common_r{turns}"].append(f"function {NS}/trough_r{turns}")
        for number, variant in enumerate(layout.trough_variants()):
            chosen = f"execute if score #trough_variant sb.pa matches {number} "
            files[f"common_r{turns}"].append(f"{chosen}run function {NS}/trough_{number}_r{turns}")
            files[f"trough_{number}_r{turns}"] = [
                count(pos, [predicate], f"#{category}", test)
                for category, pos, test, predicate, _ in trough_checks(variant, turns)]
            files[f"hints_r{turns}"] += [
                chosen + hint(pos, [predicate], block, test).removeprefix("execute ")
                for _, pos, test, predicate, block in trough_checks(variant, turns)]

        floor = [rotate(pos, turns) for pos in sorted(layout.FLOOR)]
        files[f"floor_r{turns}"] = [f'summon minecraft:marker {rel(pos)} {{Tags:["sb.pa.floor"]}}' for pos in floor]
        files[f"occupied_r{turns}"] = ["scoreboard players set #occupied_here sb.pa 0"] + [
            f"execute positioned {rel(pos)} if entity @e[type=minecraft:marker,tag=sb.pa.floor,distance=..0.5] "
            "run scoreboard players set #occupied_here sb.pa 1" for pos in floor]
        files[f"release_r{turns}"] = [
            f"execute positioned {rel(pos)} run kill @e[type=minecraft:marker,tag=sb.pa.floor,distance=..0.5]"
            for pos in floor] + [
            'title @a[distance=..24] actionbar {"text":"Pasture dismantled: its floor is free again","color":"red"}',
            "kill @s"]

        closest = []
        for unlock in pastures:
            animal = unlock["id"].removeprefix("pasture_")
            number = ANIMALS.index(animal) + 1
            files[f"feature_{animal}_r{turns}"] = best_variant(unlock, turns)
            files[f"feature_keep_{animal}_r{turns}"] = best_variant(unlock, turns, keep=True)
            files[f"feature_hints_{animal}_r{turns}"] = [
                f"execute if score #closest_variant sb.pa matches {variant_number} "
                + hint(pos, [predicate], block).removeprefix("execute ")
                for variant_number, variant in enumerate(layout.porch_variants(unlock))
                for pos, predicate, block in feature_checks(variant, turns)]
            closest.append(f"execute if score #closest sb.pa matches {number} run "
                           f"function {NS}/feature_hints_{animal}_r{turns}")

            structure = [(pos, accepted) for _, pos, accepted, _ in common_checks(turns, keep=True)]
            corners = [rotate(pos, turns) for pos in ((-2, 0, -2), (3, 0, -2), (-2, 0, 4), (3, 0, 4))]
            files[f"keep_{animal}_r{turns}"] = (
                [f"execute unless loaded {rel(pos)} run return 0" for pos in corners]
                + ["scoreboard players set #keep sb.pa 0"]
                + [count(pos, accepted, "#keep") for pos, accepted in structure]
                + [f"function {NS}/trough_r{turns}",
                   "scoreboard players operation #keep sb.pa += #trough_miss sb.pa",
                   f"function {NS}/feature_keep_{animal}_r{turns}",
                   "scoreboard players operation #keep sb.pa += #feature sb.pa",
                   f"execute if score #keep sb.pa matches 1.. run return run function {NS}/release_r{turns}",
                   f"execute if score #{animal} sb.pa matches 1 run function {NS}/spawn_{animal}_r{turns}"])
            keep_dispatch.append(f"execute if entity @s[tag=sb.pa.r{turns},tag=sb.pa.{animal}] "
                                 f"run return run function {NS}/keep_{animal}_r{turns}")

            spawn = ["scoreboard players set #clear sb.pa 1"]
            spawn += [f"execute unless block {rel(rotate(pos, turns))} minecraft:air run "
                      "scoreboard players set #clear sb.pa 0" for pos in INTERIOR]
            spawn.append("execute if score #clear sb.pa matches 0 run return 0")
            spawn += [f"execute if score #left_{animal} sb.pa matches 1.. positioned {rel(rotate(pos, turns))} "
                      f"run function {NS}/summon_{animal}" for pos in SPAWNS]
            spawn.append(f"execute if score #left_{animal} sb.pa matches ..0 run scoreboard players set #{animal} sb.pa 2")
            files[f"spawn_{animal}_r{turns}"] = spawn

            title = f"{animal.title()} Pasture"
            files[f"activate_{animal}_r{turns}"] = [
                f'summon minecraft:marker ~ ~ ~ {{Tags:["sb.pa.pen","sb.pa.{animal}","sb.pa.r{turns}"]}}',
                f"function {NS}/floor_r{turns}",
                "scoreboard players set #new sb.pa 0",
                f"execute if score #{animal} sb.pa matches 0 run scoreboard players set #new sb.pa 1",
                f"execute if score #new sb.pa matches 1 run function {NS}/claim_{animal}",
                f"execute if score #{animal} sb.pa matches 1 run function {NS}/spawn_{animal}_r{turns}",
                "playsound minecraft:block.beacon.activate block @a[distance=..24] ~ ~ ~ 1 1.4",
                "particle minecraft:happy_villager ~0.5 ~1.5 ~1.5 0.8 0.6 1.6 0 40",
                'execute if score #new sb.pa matches 1 run title @a[distance=..24] subtitle '
                f'{{"text":"A breeding pair of {animal}s has arrived","color":"green"}}',
                'execute if score #new sb.pa matches 0 run title @a[distance=..24] subtitle '
                '{"text":"Pen restored - its first pair was already awarded","color":"yellow"}',
                f"execute if score #{animal} sb.pa matches 1 run title @a[distance=..24] subtitle "
                f'{{"text":"Clear the pen so the {animal}s can arrive","color":"yellow"}}',
                f'title @a[distance=..24] title {{"text":"{title}","color":"gold"}}',
                "function skyblock:pasture/sync",
            ]

        reports = []
        for number, animal in enumerate(ANIMALS, 1):
            reports.append(f"function {NS}/feature_{animal}_r{turns}")
            reports.append(f"execute if score #feature sb.pa < #closest_miss sb.pa run function {NS}/closest_{animal}")
        files[f"diagnose_r{turns}"] = (
            [f"function {NS}/common_r{turns}", f"function {NS}/hints_r{turns}",
             "scoreboard players set #closest_miss sb.pa 99"]
            + reports
            + ["scoreboard players set #slots sb.pa 0"]
            + [f"execute unless block {rel(rotate(pos, turns))} minecraft:air run scoreboard players add #slots sb.pa 1"
               for pos in sorted(layout.FEATURE_SLOTS)]
            + [f"execute if score #slots sb.pa matches 0 run scoreboard players set #closest sb.pa 0"]
            + closest
            + ["function skyblock:pasture/report"])

    for candidate in range(8):
        turns, offset = offsets(candidate)
        files[f"candidate_{candidate}"] = [
            f"function {NS}/common_r{turns}",
            "scoreboard players set #miss sb.pa 0",
        ] + [f"scoreboard players operation #miss sb.pa += #{name} sb.pa" for name in COMMON] + [
            f"execute if score #miss sb.pa < #best_miss sb.pa run scoreboard players set #best_id sb.pa {candidate}",
            "execute if score #miss sb.pa < #best_miss sb.pa run "
            "scoreboard players operation #best_miss sb.pa = #miss sb.pa",
            f"execute if score #miss sb.pa matches 0 run function {NS}/match_{candidate}",
        ]
        match = ["scoreboard players set #hit sb.pa 0"]
        for number, animal in enumerate(ANIMALS, 1):
            match += [f"function {NS}/feature_{animal}_r{turns}",
                      f"execute if score #feature sb.pa matches 0 run scoreboard players set #hit sb.pa {number}"]
        match += [
            "execute if score #hit sb.pa matches 0 run return 0",
            f"function {NS}/occupied_r{turns}",
            "execute if score #occupied_here sb.pa matches 1 run return run scoreboard players set #occupied sb.pa 1",
            "scoreboard players add #matches sb.pa 1",
            f"scoreboard players set #match_id sb.pa {candidate}",
            "scoreboard players operation #match_species sb.pa = #hit sb.pa",
        ]
        files[f"match_{candidate}"] = match

        position = rel(offset)
        candidates.append(f"execute positioned {position} run function {NS}/candidate_{candidate}")
        for number, animal in enumerate(ANIMALS, 1):
            activate.append(f"execute if score #match_id sb.pa matches {candidate} "
                            f"if score #match_species sb.pa matches {number} positioned {position} "
                            f"run return run function {NS}/activate_{animal}_r{turns}")
        diagnose.append(f"execute if score #best_id sb.pa matches {candidate} positioned {position} "
                        f"run return run function {NS}/diagnose_r{turns}")

    sync = ["execute if score #camp sb.camp matches 1 run advancement grant @a only skyblock:guide/pasture/plans",
            "execute if score #first sb.pa matches 1 run advancement grant @a only skyblock:guide/pasture/first"]
    init = ["scoreboard players add #first sb.pa 0"]
    for number, animal in enumerate(ANIMALS, 1):
        init.append(f"scoreboard players add #{animal} sb.pa 0")
        files[f"claim_{animal}"] = [
            f"scoreboard players set #{animal} sb.pa 1",
            f"scoreboard players set #left_{animal} sb.pa 2",
            "execute if score #first sb.pa matches 0 run function skyblock:pasture/first",
        ]
        files[f"summon_{animal}"] = [
            f"execute store success score #summoned sb.pa run summon minecraft:{animal} ~ ~ ~",
            f"execute if score #summoned sb.pa matches 1 run scoreboard players remove #left_{animal} sb.pa 1",
        ]
        files[f"closest_{animal}"] = [
            "scoreboard players operation #closest_miss sb.pa = #feature sb.pa",
            f"scoreboard players set #closest sb.pa {number}",
            "scoreboard players operation #closest_variant sb.pa = #variant sb.pa",
        ]
        sync += [f"execute if score #{animal} sb.pa matches 1.. run advancement grant @a only skyblock:guide/pasture/{animal}",
                 f"execute if score #{animal} sb.pa matches 1.. run advancement grant @a only skyblock:guide/pasture/full {animal}"]

    report_feature = [
        'execute if score #closest sb.pa matches 0 run tellraw @s {"text":" - Porch: add one animal\'s feature '
        '(see the animal advancements)","color":"gray"}']
    for number, animal in enumerate(ANIMALS, 1):
        report_feature.append(
            f"execute if score #closest sb.pa matches {number} if score #closest_miss sb.pa matches 1.. run tellraw @s "
            f'[{{"text":" - Porch: closest is the {animal} feature, wrong blocks: ","color":"gray"}},'
            '{"score":{"name":"#closest_miss","objective":"sb.pa"}}]')

    files.update({
        "candidates": candidates,
        "activate": activate,
        "keep": keep_dispatch,
        "diagnose": diagnose,
        "sync": sync,
        "init": init,
        "report_feature": report_feature,
    })
    return files


def advancement(parent, title, description, icon, frame="task", criteria=None, **extra):
    data = {
        "parent": parent,
        "display": {"icon": {"id": icon}, "title": title, "description": description,
                    "frame": frame, "show_toast": True, "announce_to_chat": True},
        "criteria": criteria or {"done": {"trigger": "minecraft:impossible"}},
    }
    data.update(extra)
    return data


def advancements(pastures):
    files = {
        "plans": advancement("skyblock:guide/abandoned_camp", "Pen Plans", PLANS, "minecraft:oak_fence_gate"),
        "first": advancement("skyblock:guide/pasture/plans", "First Pasture",
                             "Finish any pen for a pumpkin and flowers.",
                             "minecraft:pumpkin", "goal"),
        "full": advancement("skyblock:guide/pasture/first", "Full Farmyard",
                            "Give all six animals a home of their own.", "minecraft:golden_carrot", "challenge",
                            {animal: {"trigger": "minecraft:impossible"} for animal in ANIMALS},
                            rewards={"experience": 100}),
        "mule": advancement("skyblock:guide/pasture/donkey", "Stubborn Offspring",
                            "Breed a horse with a donkey to get a mule.", "minecraft:lead", "goal",
                            {"mule": {"trigger": "minecraft:bred_animals", "conditions": {"child": {
                                "type": "minecraft:entity_properties", "entity": "this",
                                "predicate": {"minecraft:entity_type": "minecraft:mule"}}}}}),
    }
    for unlock in pastures:
        animal = unlock["id"].removeprefix("pasture_")
        title, icon, feature = TITLES[animal]
        files[animal] = advancement("skyblock:guide/pasture/first", title, feature, icon)
    return files


def biome():
    data = json.loads(PLAINS.read_text(encoding="utf-8"))
    data["features"][9] = ["minecraft:patch_bush", "minecraft:flower_plains", "minecraft:patch_grass_plain"]
    return data


def outputs(pastures=None):
    """Return every generated file as {path: text}."""
    pastures = pastures or layout.load_pastures()
    layout.validate(pastures)
    files = {DATA / "function" / "pasture" / "generated" / f"{name}.mcfunction": "\n".join(lines) + "\n"
             for name, lines in functions(pastures).items()}
    files.update({DATA / "advancement" / "guide" / "pasture" / f"{name}.json": json.dumps(data, indent=2) + "\n"
                  for name, data in advancements(pastures).items()})
    files[DATA / "worldgen" / "biome" / "pasture.json"] = json.dumps(biome(), indent=2) + "\n"
    return files


def main():
    files = outputs()
    for folder in (DATA / "function" / "pasture" / "generated", DATA / "advancement" / "guide" / "pasture"):
        shutil.rmtree(folder, ignore_errors=True)
    for path, text in files.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8", newline="\n")
    print(f"Wrote {len(files)} files under {DATA.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
