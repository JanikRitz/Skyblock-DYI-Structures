"""Generate camp, mineshaft and village blueprints from the existing datapack."""

from collections import Counter
import gzip
from html import escape
from io import BytesIO
from pathlib import Path
import re
import struct

from preview_geometry import cuboid, project
import village_datapack as village


ROOT = Path(__file__).resolve().parents[1]
TEMPLATE = ROOT / "skyblock_datapack" / "data" / "skstru_world" / "structure" / "skyblock_tent.nbt"
MINESHAFT_CHECK = ROOT / "skyblock_datapack" / "data" / "skyblock" / "function" / "mineshaft" / "check.mcfunction"
OUTPUT = ROOT / "research" / "structures"

LABELS = {
    "dirt": ("D", "Dirt", "#96714e"),
    "grass_block": ("G", "Grass block", "#6b9b54"),
    "oak_log": ("O", "Oak log", "#947041"),
    "oak_leaves": ("L", "Oak leaves", "#6f9c50"),
    "white_wool_stairs": ("W", "White wool stairs", "#ebe8da"),
    "oak_fence": ("F", "Oak fence", "#af8252"),
    "chest": ("C", "Chest", "#bd8a42"),
    "campfire": ("B", "Campfire", "#a86e3c"),
    "red_cushion": ("R", "Red cushion entity", "#b95650"),
    "crafting_table": ("T", "Crafting table", "#a97846"),
    "stone": ("S", "Stone", "#a9aaa5"),
    "lodestone": ("A", "Lodestone anchor", "#798490"),
    "cobblestone": ("S", "Cobblestone", "#a3a39d"),
    "oak_planks": ("P", "Oak planks", "#c39a63"),
    "oak_stairs": ("R", "Oak stairs", "#b08350"),
    "oak_door": ("D", "Oak door, placed last", "#8f6236"),
    "window": ("W", "Window: glass pane or wooden fence", "#bcd9e0"),
    "farmland": ("L", "Farmland", "#7a5636"),
    "water": ("~", "Water source", "#5a9ed0"),
    "composter": ("K", "Composter", "#94683b"),
    "bell": ("B", "Bell, placed by the datapack", "#e0b83f"),
    "white_bed": ("E", "Bed, any colour", "#e6e2dc"),
    "wall_torch": ("T", "Torch or lantern", "#f0b04a"),
}
CHECK_LINE = re.compile(
    r"^\$?execute unless block \^(-?\d+) \^(-?\d+) \^(-?\d+) "
    r"(\$\(shell\)|minecraft:oak_fence|minecraft:oak_log) run "
)


def read_nbt(path):
    """Read the gzip-compressed, big-endian NBT used by the island template."""
    data = gzip.decompress(path.read_bytes())
    stream = BytesIO(data)

    def read(size):
        value = stream.read(size)
        if len(value) != size:
            raise ValueError(f"{path}: truncated NBT")
        return value

    def unpack(fmt):
        return struct.unpack(">" + fmt, read(struct.calcsize(fmt)))[0]

    def string():
        return read(unpack("H")).decode("utf-8")

    def count():
        value = unpack("i")
        if value < 0:
            raise ValueError(f"{path}: negative NBT length")
        return value

    def payload(kind):
        numbers = {1: "b", 2: "h", 3: "i", 4: "q", 5: "f", 6: "d"}
        if kind in numbers:
            return unpack(numbers[kind])
        if kind == 7:
            return read(count())
        if kind == 8:
            return string()
        if kind == 9:
            item_kind, length = unpack("B"), count()
            return [payload(item_kind) for _ in range(length)]
        if kind == 10:
            result = {}
            while True:
                child_kind = unpack("B")
                if child_kind == 0:
                    return result
                name = string()
                result[name] = payload(child_kind)
        if kind in (11, 12):
            return [unpack("i" if kind == 11 else "q") for _ in range(count())]
        raise ValueError(f"{path}: unsupported NBT tag {kind}")

    if unpack("B") != 10:
        raise ValueError(f"{path}: NBT root must be a compound")
    string()
    result = payload(10)
    if stream.read(1):
        raise ValueError(f"{path}: trailing NBT data")
    return result


def camp_template(path=TEMPLATE):
    data = read_nbt(path)
    blocks = {}
    for entry in data["blocks"]:
        state = data["palette"][entry["state"]]
        name = state["id"].removeprefix("minecraft:")
        if name == "air":
            continue
        if name not in LABELS:
            raise ValueError(f"Unsupported camp block: {name}")
        pos = tuple(entry["pos"])
        if pos in blocks:
            raise ValueError(f"Duplicate camp position: {pos}")
        blocks[pos] = (name, state.get("properties", {}))
    for entity in data["entities"]:
        if entity["nbt"]["id"] != "minecraft:cushion" or entity["nbt"]["color"] != "red":
            raise ValueError("Unsupported camp entity")
        pos = tuple(entity["blockPos"])
        if pos in blocks:
            raise ValueError(f"Cushion overlaps a block: {pos}")
        blocks[pos] = ("red_cushion", {})
    return blocks


def restored_camp(initial):
    blocks = dict(initial)
    campfire = (2, 2, 3)
    table = (1, 2, 4)
    if blocks.get(campfire, (None,))[0] != "campfire" or table in blocks:
        raise ValueError("Camp template no longer matches the restoration example")
    if blocks.get((table[0], table[1] - 1, table[2]), (None,))[0] != "grass_block":
        raise ValueError("The example crafting table has no grass support")
    name, properties = blocks[campfire]
    blocks[campfire] = (name, {**properties, "lit": "true"})
    blocks[table] = ("crafting_table", {})
    return blocks


def mineshaft_blocks(path=MINESHAFT_CHECK):
    blocks = {(0, 0, 0): ("lodestone", {})}
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.lstrip("$").startswith("execute unless block ^"):
            continue
        match = CHECK_LINE.match(line)
        if not match:
            raise ValueError(f"Unsupported mineshaft check: {line}")
        x, y, z = (int(value) for value in match.group(1, 2, 3))
        name = match.group(4)
        name = "stone" if name == "$(shell)" else name.removeprefix("minecraft:")
        pos = (x, y, z)
        if pos in blocks:
            raise ValueError(f"Duplicate mineshaft position: {pos}")
        blocks[pos] = (name, {})
    if len(blocks) == 1:
        raise ValueError("No mineshaft block checks found")
    return blocks


def rotate_camp_view(blocks):
    opposite = {"north": "south", "south": "north", "east": "west", "west": "east"}
    rotated = {}
    for (x, y, z), (name, state) in blocks.items():
        properties = {opposite.get(key, key): value for key, value in state.items()}
        if "facing" in properties:
            properties["facing"] = opposite.get(properties["facing"], properties["facing"])
        rotated[(-x - 1, y, -z - 1)] = (name, properties)
    return rotated


def render_block(pos, blocks):
    x, y, z = pos
    name, state = blocks[pos]
    color = LABELS[name][2]
    if name == "oak_fence":
        pieces = [cuboid(x + .375, y, z + .375, .25, 1, .25, color)]
        for dx, dz, direction in ((1, 0, "east"), (-1, 0, "west"), (0, 1, "south"), (0, -1, "north")):
            neighbour = blocks.get((x + dx, y, z + dz), ("air", {}))[0]
            connected = state.get(direction) == "true" if direction in state else neighbour in {"oak_fence", "stone"}
            if connected:
                for height in (.35, .7):
                    if dx:
                        pieces.append(cuboid(x + (.5 if dx > 0 else 0), y + height, z + .44, .5, .12, .12, color))
                    else:
                        pieces.append(cuboid(x + .44, y + height, z + (.5 if dz > 0 else 0), .12, .12, .5, color))
        return "".join(pieces)
    if name == "white_wool_stairs":
        base = cuboid(x, y, z, 1, .5, 1, color)
        if state.get("facing") == "west":
            return base + cuboid(x, y + .5, z, .5, .5, 1, color)
        if state.get("facing") == "east":
            return base + cuboid(x + .5, y + .5, z, .5, .5, 1, color)
        raise ValueError(f"Unsupported camp stair orientation: {state}")
    if name == "chest":
        return cuboid(x + .06, y, z + .06, .88, .88, .88, color)
    if name == "red_cushion":
        return cuboid(x + .12, y, z + .12, .76, .2, .76, color)
    if name == "campfire":
        base = cuboid(x + .1, y, z + .1, .8, .25, .8, color)
        flame = "#e9963f" if state.get("lit") == "true" else "#77736d"
        return base + cuboid(x + .38, y + .25, z + .38, .24, .38, .24, flame)
    if name == "oak_stairs":
        dx, dz, width, depth = {"north": (0, 0, 1, .5), "south": (0, .5, 1, .5),
                                "west": (0, 0, .5, 1), "east": (.5, 0, .5, 1)}[state["facing"]]
        return cuboid(x, y, z, 1, .5, 1, color) + cuboid(x + dx, y + .5, z + dz, width, .5, depth, color)
    if name == "oak_door":
        return cuboid(x, y, z + .8, 1, 1, .2, color)
    if name == "window":
        return cuboid(x + .4, y, z, .2, 1, 1, color) if x in (0, 4) else cuboid(x, y, z + .4, 1, 1, .2, color)
    if name == "white_bed":
        return cuboid(x, y, z, 1, .55, 1, color)
    if name == "wall_torch":
        return cuboid(x + .42, y + .2, z + .75, .16, .6, .16, color)
    if name == "bell":
        return cuboid(x + .25, y, z + .25, .5, .8, .5, color)
    if name in {"farmland", "water"}:
        return cuboid(x, y, z, 1, .9, 1, color)
    shape = cuboid(x, y, z, 1, 1, 1, color)
    return f'<g opacity=".65">{shape}</g>' if name == "oak_leaves" else shape


def isometric(blocks, description, hide=None):
    shown = [pos for pos in blocks if hide is None or not hide(pos, blocks[pos][0])]
    points = [project(x + dx, y + dy, z + dz)
              for x, y, z in shown for dx in (0, 1) for dy in (0, 1) for dz in (0, 1)]
    min_x, max_x = min(x for x, _ in points) - 12, max(x for x, _ in points) + 12
    min_y, max_y = min(y for _, y in points) - 12, max(y for _, y in points) + 12
    ordered = sorted(shown, key=lambda p: (p[0] + p[2], p[1], p[0]))
    shapes = "".join(render_block(pos, blocks) for pos in ordered)
    return (f'<svg class="iso" viewBox="{min_x:g} {min_y:g} {max_x-min_x:g} {max_y-min_y:g}" '
            f'role="img" aria-label="{escape(description)}">{shapes}</svg>')


def cell(block, state):
    if block is None:
        return '<span class="cell empty">·</span>'
    symbol, label, color = LABELS[block]
    details = ", ".join(f"{key}={value}" for key, value in state.items())
    return (f'<span class="cell" style="background:{color}" '
            f'title="{escape(label + (": " + details if details else ""))}">{symbol}</span>')


def camp_layer(blocks, y):
    header = '<span class="coord">z\\x</span>' + "".join(f'<span class="coord">{x}</span>' for x in range(7))
    rows = []
    for z in range(8):
        rows.append(f'<span class="coord">{z}</span>')
        for x in range(7):
            name, state = blocks.get((x, y, z), (None, {}))
            rows.append(cell(name, state))
    return f'<div class="grid camp-grid">{header}{"".join(rows)}</div>'


def mineshaft_slice(blocks, z):
    header = '<span class="coord">y\\x</span>' + "".join(f'<span class="coord">{x}</span>' for x in range(-2, 3))
    rows = []
    for y in range(4, -1, -1):
        rows.append(f'<span class="coord">{y}</span>')
        for x in range(-2, 3):
            name, state = blocks.get((x, y, z), (None, {}))
            rows.append(cell(name, state))
    return f'<div class="grid mine-grid">{header}{"".join(rows)}</div>'


def legend(names):
    return "".join(f'<span><b style="background:{LABELS[name][2]}">{LABELS[name][0]}</b> '
                   f'{escape(LABELS[name][1])}</span>' for name in names)


STYLE = """
body { font:16px/1.45 system-ui,sans-serif; color:#242a24; background:#f3f5ef; margin:0; }
main { max-width:1150px; margin:auto; padding:1.5rem; }
h1,h2,h3,h4 { line-height:1.2; }
.intro,.panel { background:#fff; border:1px solid #d5ddcf; border-radius:10px; padding:1.25rem; margin:1rem 0; }
.note { border-left:4px solid #cb9632; padding-left:1rem; }
.overview { display:flex; flex-wrap:wrap; align-items:center; gap:1.5rem; }
.overview > div { flex:1 1 270px; min-width:0; }
.iso { width:min(480px,100%); background:#e9f1e4; border-radius:8px; }
.layers { display:flex; flex-wrap:wrap; gap:1.4rem; overflow-x:auto; }
.grid { display:grid; gap:2px; font-size:.8rem; }
.camp-grid { grid-template-columns:repeat(8,2rem); } .mine-grid { grid-template-columns:repeat(6,2.3rem); }
.grid span { display:grid; place-items:center; height:2rem; }
.cell { color:#1e1d19; border:1px solid #8e8879; font-weight:700; }
.empty { background:#f7f8f6; color:#aaa; border-color:#edf0eb; }
.coord,small { color:#657064; } small { font-weight:normal; }
.legend { display:flex; flex-wrap:wrap; gap:.45rem 1rem; }
.legend b { display:inline-grid; place-items:center; width:1.6rem; height:1.6rem; color:#1e1d19; border:1px solid #8e8879; }
nav a { display:inline-block; margin:.25rem .8rem .25rem 0; color:#265b3b; }
"""


def page(title, body):
    return (f'<!doctype html><html lang="en"><head><meta charset="utf-8">'
            f'<meta name="viewport" content="width=device-width, initial-scale=1">'
            f'<title>{escape(title)}</title><style>{STYLE}</style></head>'
            f'<body><main><h1>{escape(title)}</h1>{body}</main></body></html>\n')


def camp_card(title, blocks, description, detail):
    layers = "".join(f'<div><h4>y = {y}</h4>{camp_layer(blocks, y)}</div>' for y in (1, 2, 3))
    view = rotate_camp_view(blocks)
    cutaway = isometric(view, f"{title}, with tent roof and leaves hidden",
                        lambda pos, name: name in {"white_wool_stairs", "oak_leaves"})
    return (f'<section class="panel"><h2>{escape(title)}</h2><p>{escape(description)}</p>'
            f'<div class="overview">{isometric(view, title)}<div>{detail}</div></div>'
            f'<h3>Camp cutaway</h3><p>Tent stairs and tree leaves are hidden to reveal the campsite.</p>{cutaway}'
            f'<h3>Island layers <small>(north at the top; dots are air)</small></h3>'
            f'<div class="layers">{layers}</div></section>')


def render_camp(initial):
    counts = Counter(name for name, _ in initial.values())
    counts_text = "".join(f"<li>{counts[name]} {escape(LABELS[name][1])}</li>"
                          for name in ("dirt", "grass_block", "oak_log", "oak_leaves", "white_wool_stairs", "oak_fence"))
    intro = f"""
<div class="intro"><p class="note"><strong>Implemented tier-0 milestone.</strong>
The island geometry comes from the structure template, which starts with an empty chest.</p>
<p>Coordinates are relative to the template, with x east, z south and y up. The cushion is an
entity. The isometric view looks from the opposite side to show the camp; north remains at
the top of the layer maps. Leaves are translucent; the drawings are schematic, not screenshots.</p>
<p><strong>Legend:</strong> <span class="legend">{legend(("dirt", "grass_block", "oak_log", "oak_leaves", "white_wool_stairs", "oak_fence", "chest", "campfire", "red_cushion", "crafting_table"))}</span></p></div>"""
    before = camp_card("Starting island", initial,
                       "The template starts with an extinguished campfire and the tent shown here.",
                       f"<h3>Template resources</h3><ul>{counts_text}</ul>")
    after = camp_card(
        "Restored camp", restored_camp(initial),
        "Place a crafting table, then a new lit campfire last. The red cushion and one single chest must be "
        "in the 5x5 area around the fire; the illustrated table position is an example.",
        "<h3>One-time chest reward</h3><ul><li>1 lava bucket</li><li>1 ice block</li>"
        "<li>1 oak sapling</li></ul><p>The chest needs three free slots.</p>",
    )
    return page("Phase 0: Abandoned camp", intro + before + after)


def render_mineshaft(blocks):
    counts = Counter(name for name, _ in blocks.values())
    materials = "".join(f"<li>{counts[name]} {escape(LABELS[name][1])}</li>"
                        for name in ("stone", "oak_fence", "oak_log", "lodestone"))
    slices = "".join(f'<div><h4>forward = {z}</h4>{mineshaft_slice(blocks, z)}</div>' for z in (-1, 0, 1))
    cutaway = lambda pos, name: name == "stone" and (pos[1] == 4 or (pos[0] == 2 and pos[1] > 0))
    body = f"""
<div class="intro"><p><strong>Implemented tier-1 module.</strong> The layout below is extracted
from the datapack's block checks; the lodestone is the anchor.</p>
<p>Coordinates are local to the anchor: x is left/right, y is up, and z is forward along the tunnel.
The checks try both tunnel axes. Dots in the slices mean <strong>unchecked</strong>, not required air.</p>
<p><strong>Legend:</strong> <span class="legend">{legend(("stone", "oak_fence", "oak_log", "lodestone"))}</span></p></div>
<section class="panel"><h2>Three-slice mineshaft</h2>
<p>The schematic is a cutaway: the ceiling and right-hand stone wall are hidden for visibility,
but both are required. The interior is shown empty only as an example.</p>
<div class="overview">{isometric(blocks, "Cutaway of the mineshaft module", cutaway)}
<div><h3>Required materials</h3><ul>{materials}</ul>
<p>The lodestone anchor registers the module; the build is rechecked once per second.
Active shell stone can convert to coal or iron ore.</p></div></div>
<h3>Exact cross-sections <small>(looking along the tunnel)</small></h3>
<div class="layers">{slices}</div></section>"""
    return page("Phase 1: Mineshaft", body)


def village_blocks():
    blocks = {}
    for pos, (category, block, state) in village.shell().items():
        blocks[pos] = ("window" if category == "window" else block, state)
    blocks.update(village.furniture())
    blocks[village.DOOR] = ("oak_door", "facing=north,half=lower")
    blocks[(village.DOOR[0], village.DOOR[1] + 1, village.DOOR[2])] = ("oak_door", "facing=north,half=upper")
    blocks[village.BELL] = ("bell", "")
    return {pos: (name, dict(part.split("=") for part in state.split(",")) if state else {})
            for pos, (name, state) in blocks.items()}


def village_materials(blocks):
    counts = Counter(name for name, _ in blocks.values())
    counts["oak_door"] //= 2
    counts["white_bed"] //= 2
    del counts["bell"]
    return counts


def village_layer(blocks, y):
    header = '<span class="coord">z\\x</span>' + "".join(f'<span class="coord">{x}</span>' for x in range(-1, 6))
    rows = []
    for z in range(-1, 9):
        rows.append(f'<span class="coord">{z}</span>')
        rows += [cell(*blocks.get((x, y, z), (None, {}))) for x in range(-1, 6)]
    return f'<div class="grid camp-grid">{header}{"".join(rows)}</div>'


def render_village(blocks):
    counts = village_materials(blocks)
    names = ("cobblestone", "oak_log", "oak_planks", "oak_stairs", "window", "oak_door", "white_bed", "chest",
             "wall_torch", "farmland", "water", "composter")
    materials = "".join(f"<li>{counts[name]} {escape(LABELS[name][1])}</li>" for name in names)
    layers = "".join(f'<div><h4>y = {y}</h4>{village_layer(blocks, y)}</div>' for y in range(7))
    inside = lambda pos, name: pos[1] > 3 or (pos[1] > 0 and (pos[2] == 4 or pos[0] == 4) and pos[2] < 5)
    body = f"""
<div class="intro"><p><strong>Implemented tier-1 milestone.</strong> The layout below is the source of
the datapack's block checks. Build everything, then hang the door last.</p>
<p>Coordinates use x east, z south and y up. The house may face any direction. Only block types
count: stairs, logs and the door may be turned freely, and other woods work. Not drawn: one solid
block below the water at (0, -1, 7). Dots are unchecked, except the two blocks behind the door
(x = 2, z = 2..3), which must be free.</p>
<p><strong>Legend:</strong> <span class="legend">{legend(names + ("bell",))}</span></p></div>
<section class="panel"><h2>First village house</h2>
<div class="overview">{isometric(blocks, "Village house with farm plot and meeting place")}
<div><h3>Example materials</h3><ul>{materials}</ul></div></div>
<h3>Cutaway</h3><p>The roof, front and right-hand wall are hidden. The two beds, single chest and light may be
anywhere inside the house; this arrangement is an example.</p>
{isometric(blocks, "Cutaway of the village house", inside)}
<h3>Accepted blocks</h3><ul>
<li>Floor, walls and solid bases: cobblestone, planks or logs</li>
<li>Corner posts: any logs</li>
<li>Roof: wooden stairs, wooden slabs, planks or cobblestone stairs</li>
<li>Windows: glass panes, glass or wooden fences</li>
<li>Path and meeting place: cobblestone, gravel, dirt path, stone, stone bricks or planks</li></ul>
<h3>Exact layers <small>(north at the top)</small></h3><div class="layers">{layers}</div></section>"""
    return page("Phase 1: First village house", body)


def main():
    outputs = {
        OUTPUT / "camp-preview.html": render_camp(camp_template()),
        OUTPUT / "mineshaft-preview.html": render_mineshaft(mineshaft_blocks()),
        OUTPUT / "village-preview.html": render_village(village_blocks()),
    }
    for path, content in outputs.items():
        path.write_text(content, encoding="utf-8")
        print(f"Wrote {path.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
