"""Generate block-coordinate pasture blueprints from the progression definitions."""

from collections import Counter
from html import escape
from itertools import permutations
from pathlib import Path
import tomllib

from preview_geometry import cuboid


ROOT = Path(__file__).resolve().parents[1]
DEFINITIONS = ROOT / "research" / "progression" / "10-overworld-biomes.toml"
OUTPUT = ROOT / "research" / "structures" / "pasture-previews.html"
ANIMALS = ("cow", "pig", "sheep", "chicken", "horse", "donkey")

# Positions are (x, y, z), with north at negative z and the pen floor at y=0.
FLOOR = {(x, 0, z) for x in range(2) for z in range(4)}
RING = (
    {(x, 0, z) for x in range(-1, 3) for z in (-1, 4)}
    | {(x, 0, z) for x in (-1, 2) for z in range(4)}
)
PORCH = {(x, 0, -2) for x in range(-1, 3)}
SUPPORT = RING | PORCH
# The drawn trough; trough_variants() lists every accepted spot.
TROUGH_STAIRS = {
    (3, 1, 1): "facing=east,half=bottom,shape=straight,waterlogged=true",
}
TROUGH_TRAPDOORS = {
    (3, 1, 0): "facing=north,open=true",
    (3, 1, 2): "facing=south,open=true",
}
GATES = {(0, 1, 4), (1, 1, 4)}
FEATURE_SLOTS = {(x, y, -2) for x in range(-1, 3) for y in (1, 2)}

LABELS = {
    "support": ("S", "Solid support", "#b9956c"),
    "pasture_floor": ("D", "Dirt or grass", "#6b9b54"),
    "waterlogged_oak_stairs": ("W", "Waterlogged oak stairs", "#5a9ed0"),
    "trough_trapdoor": ("R", "Open oak trapdoor", "#b38550"),
    "oak_fence": ("F", "Oak fence", "#af8252"),
    "oak_fence_gate": ("G", "Oak fence gate", "#966b43"),
    "hay_block": ("H", "Hay block", "#d0b53b"),
    "oak_slab": ("L", "Oak slab, bottom", "#cfaa78"),
    "composter": ("C", "Composter", "#94683b"),
    "oak_trapdoor": ("T", "Closed oak trapdoor", "#b38550"),
    "white_wool_stairs": ("A", "White wool stairs", "#ebe8da"),
    "oak_log": ("O", "Oak log, vertical", "#947041"),
    "chest": ("B", "Chest", "#bd8a42"),
}


def load_pastures(path=DEFINITIONS):
    with path.open("rb") as source:
        unlocks = tomllib.load(source)["unlock"]
    by_id = {unlock["id"]: unlock for unlock in unlocks}
    return [by_id[f"pasture_{animal}"] for animal in ANIMALS]


def shared_blocks():
    """The layout every pen has in the same place, without the trough."""
    blocks = {pos: ("support", "") for pos in SUPPORT}
    blocks.update({pos: ("pasture_floor", "") for pos in FLOOR})
    for x, _, z in RING:
        pos = (x, 1, z)
        blocks[pos] = ("oak_fence_gate", "facing=north|south,open=false") if pos in GATES else ("oak_fence", "")
    return blocks


def trough_variants():
    """The trough on either long side, beside one of the two middle floor rows; the drawn one first.

    Each variant includes its support block and the fence it leans on, which must stay dry.
    """
    variants = []
    for west in (False, True):
        for row in (1, 2):
            def place(x, y, z):
                return (1 - x if west else x), y, z + row - 1

            blocks = {}
            for block, entries in (("waterlogged_oak_stairs", TROUGH_STAIRS), ("trough_trapdoor", TROUGH_TRAPDOORS)):
                for pos, state in entries.items():
                    blocks[place(*pos)] = (block, state.replace("east", "west") if west else state)
            blocks[place(3, 0, 1)] = ("support", "")
            blocks[place(2, 1, 1)] = ("oak_fence", "waterlogged=false")
            variants.append(blocks)
    return variants


def common_blocks(trough=0):
    return shared_blocks() | trough_variants()[trough]


def blocks_for(unlock):
    blocks = common_blocks()
    seen = set()
    for entry in unlock["decoration"]:
        pos = tuple(entry["pos"])
        block = entry["block"]
        if pos not in FEATURE_SLOTS or pos in seen or pos in blocks:
            raise ValueError(f"{unlock['id']}: invalid or duplicate feature position {pos}")
        if block not in LABELS:
            raise ValueError(f"{unlock['id']}: unsupported feature block {block}")
        seen.add(pos)
        blocks[pos] = (block, entry.get("state", ""))
    return blocks


def porch_variants(unlock):
    """Every left-to-right order of the four porch columns, the drawn layout first."""
    wanted = {tuple(entry["pos"]): entry["block"] for entry in unlock["decoration"]}
    columns = [tuple(wanted.get((x, y, -2)) for y in (1, 2)) for x in range(-1, 3)]
    return [{(x, y, -2): block for x, column in enumerate(order, -1) for y, block in enumerate(column, 1) if block}
            for order in dict.fromkeys(permutations(columns))]


def validate(pastures):
    signatures = set()
    common_requirements = {
        "dirt|grass_block", "oak_planks|cobblestone", "oak_fence", "oak_fence_gate",
        "water_bucket", "oak_stairs", "oak_trapdoor",
    }
    for unlock in pastures:
        blocks = blocks_for(unlock)
        feature = {blocks[pos][0] for pos in FEATURE_SLOTS if pos in blocks}
        expected = common_requirements | feature
        if set(unlock["build"]) != expected:
            raise ValueError(f"{unlock['id']}: build requirements do not match its layout")
        signature = frozenset(Counter(
            tuple(blocks.get((x, y, -2), ("air",))[0] for y in (1, 2)) for x in range(-1, 3)).items())
        if signature in signatures:
            raise ValueError(f"{unlock['id']}: duplicate feature signature")
        signatures.add(signature)


def material_list(blocks):
    counts = Counter(block for block, _ in blocks.values())
    counts["oak_trapdoor"] += counts.pop("trough_trapdoor", 0)
    order = ("pasture_floor", "support", "oak_fence", "oak_fence_gate", "waterlogged_oak_stairs", "oak_trapdoor",
             "hay_block", "oak_slab", "composter", "white_wool_stairs",
             "oak_log", "chest")
    materials = [(counts[block], "Oak trapdoor" if block == "oak_trapdoor" else LABELS[block][1])
                 for block in order if counts[block]]
    materials.append((counts["waterlogged_oak_stairs"], "Water source placement"))
    return materials


def render_block(pos, block, blocks):
    x, y, z = pos
    color = LABELS[block][2]
    if block == "oak_fence":
        shapes = [cuboid(x + .375, y, z + .375, .25, 1, .25, color)]
        for dx, dz in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            other = blocks.get((x + dx, y, z + dz), ("air", ""))[0]
            if other in {"oak_fence", "oak_fence_gate", "oak_log", "hay_block", "composter"}:
                for height in (.35, .7):
                    if dx:
                        shapes.append(cuboid(x + (.5 if dx > 0 else 0), y + height, z + .44, .5, .12, .12, color))
                    else:
                        shapes.append(cuboid(x + .44, y + height, z + (.5 if dz > 0 else 0), .12, .12, .5, color))
        return "".join(shapes)
    if block == "oak_fence_gate":
        return "".join([
            cuboid(x + .03, y, z + .4, .14, 1, .2, color),
            cuboid(x + .83, y, z + .4, .14, 1, .2, color),
            cuboid(x + .1, y + .35, z + .44, .8, .12, .12, color),
            cuboid(x + .1, y + .7, z + .44, .8, .12, .12, color),
        ])
    if block == "oak_slab":
        return cuboid(x, y, z, 1, .5, 1, color)
    if block == "oak_trapdoor":
        return cuboid(x, y, z, 1, .1875, 1, color)
    if block == "trough_trapdoor":
        state = blocks[pos][1]
        if "facing=north" in state:
            return cuboid(x, y, z + .8125, 1, 1, .1875, color)
        if "facing=south" in state:
            return cuboid(x, y, z, 1, 1, .1875, color)
        if "facing=east" in state:
            return cuboid(x, y, z, .1875, 1, 1, color)
        return cuboid(x + .8125, y, z, .1875, 1, 1, color)
    if block == "waterlogged_oak_stairs":
        wood, water = "#cfaa78", color
        base = cuboid(x, y, z, 1, .5, 1, wood)
        if "facing=west" in blocks[pos][1]:
            return base + cuboid(x, y + .5, z, .5, .5, 1, wood) + cuboid(x + .5, y + .5, z, .5, .4, 1, water)
        return base + cuboid(x, y + .5, z, .5, .4, 1, water) + cuboid(x + .5, y + .5, z, .5, .5, 1, wood)
    if block == "white_wool_stairs":
        return cuboid(x, y, z, 1, .5, 1, color) + cuboid(x, y + .5, z + .5, 1, .5, .5, color)
    if block == "chest":
        return cuboid(x + .06, y, z + .06, .88, .88, .88, color)
    return cuboid(x, y, z, 1, 1, 1, color)


def isometric(blocks, animal):
    # Back-to-front ordering is schematic; the labelled layer maps remain authoritative.
    ordered = sorted(blocks, key=lambda p: (p[0] + p[2], p[1], p[0]))
    shapes = "".join(render_block(pos, blocks[pos][0], blocks) for pos in ordered)
    return (f'<svg class="iso" viewBox="0 0 390 315" role="img" '
            f'aria-label="Schematic isometric view of the {animal} pasture">{shapes}</svg>')


def layer(blocks, y):
    cells = []
    for z in range(-2, 5):
        cells.append(f'<span class="coord">{z}</span>')
        for x in range(-1, 5):
            block, state = blocks.get((x, y, z), ("air", ""))
            if block == "air":
                cells.append('<span class="cell air" aria-label="air or not specified">·</span>')
            else:
                symbol, title, color = LABELS[block]
                cells.append(f'<span class="cell" style="background:{color}" title="{escape(title + (": " + state if state else ""))}">{symbol}</span>')
    header = '<span class="coord">z\\x</span>' + "".join(f'<span class="coord">{x}</span>' for x in range(-1, 5))
    return f'<div class="grid">{header}{"".join(cells)}</div>'


def render_card(unlock):
    animal = unlock["id"].removeprefix("pasture_")
    blocks = blocks_for(unlock)
    materials = "".join(f"<li>{count} {escape(name)}</li>" for count, name in material_list(blocks))
    positions = "".join(
        f'<tr><td><code>{escape(str(tuple(entry["pos"])))}</code></td>'
        f'<td>{escape(entry["block"].replace("_", " "))}</td>'
        f'<td>{escape(entry.get("state", "any"))}</td></tr>'
        for entry in unlock["decoration"]
    )
    layers = "".join(f'<div><h4>y = {y}</h4>{layer(blocks, y)}</div>' for y in (0, 1, 2))
    return f"""
<section class="pen" id="{animal}">
  <h2>{animal.title()}</h2>
  <p>{escape(unlock["summary"])}</p>
  <div class="overview">{isometric(blocks, animal)}
    <div><h3>Materials</h3><ul>{materials}</ul></div>
  </div>
  <h3>Exact layers <small>(north at the top; dots are air or unspecified)</small></h3>
  <div class="layers">{layers}</div>
  <h3>Porch feature as drawn <small>(columns may be in any order; block states are free)</small></h3>
  <div class="table-wrap"><table><thead><tr><th>(x, y, z)</th><th>Block</th><th>Drawn state</th></tr></thead><tbody>{positions}</tbody></table></div>
</section>"""


def render(pastures):
    validate(pastures)
    legend = "".join(
        f'<span><b style="background:{color}">{symbol}</b> {escape(name)}</span>'
        for symbol, name, color in LABELS.values()
    )
    cards = "".join(render_card(unlock) for unlock in pastures)
    trough_rows = "".join(
        f'<tr><td><code>{escape(str(pos))}</code></td><td>{name}</td><td>{escape(state)}</td></tr>'
        for name, entries in (("Oak stairs", TROUGH_STAIRS), ("Oak trapdoor", TROUGH_TRAPDOORS))
        for pos, state in entries.items()
    )
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Pasture blueprints</title>
<style>
body {{ font: 16px/1.45 system-ui, sans-serif; color: #242a24; background: #f3f5ef; margin: 0; }}
main {{ max-width: 1150px; margin: auto; padding: 1.5rem; }}
h1, h2, h3, h4 {{ line-height: 1.2; }} h2 {{ text-transform: capitalize; }}
nav a {{ display:inline-block; margin: .25rem .8rem .25rem 0; color:#265b3b; }}
.intro, .pen {{ background:#fff; border: 1px solid #d5ddcf; border-radius: 10px; padding: 1.25rem; margin: 1rem 0; }}
.note {{ border-left: 4px solid #cb9632; padding-left: 1rem; }}
.overview {{ display:flex; flex-wrap:wrap; align-items:center; gap:1.5rem; }}
.iso {{ width:min(390px, 100%); background:#e9f1e4; border-radius:8px; }}
.overview li {{ margin:.2rem 0; }} .layers {{ display:flex; flex-wrap:wrap; gap:1.4rem; }}
.grid {{ display:grid; grid-template-columns:repeat(7, 2.3rem); gap:2px; font-size:.8rem; }}
.grid span {{ display:grid; place-items:center; height:2rem; }}
.cell {{ color:#1e1d19; border:1px solid #8e8879; font-weight:700; }} .air {{ background:#f7f8f6; color:#aaa; border-color:#edf0eb; }}
.coord {{ color:#657064; }} small {{ font-weight:normal; color:#5e6b5c; }}
.legend {{ display:flex; flex-wrap:wrap; gap:.45rem 1rem; }} .legend b {{ display:inline-grid; place-items:center; width:1.6rem; height:1.6rem; color:#1e1d19; border:1px solid #8e8879; }}
.table-wrap {{ max-width:100%; overflow-x:auto; }}
table {{ border-collapse:collapse; }} th, td {{ text-align:left; border-bottom:1px solid #d5ddcf; padding:.35rem 1rem .35rem 0; }}
code {{ white-space:nowrap; }} a {{ color:#265b3b; }}
</style></head><body><main>
<h1>Six pasture blueprints</h1>
<div class="intro">
<p class="note"><strong>Implemented in the datapack; these are schematics, not in-game screenshots.</strong>
The coordinate layers and block states specify the build.</p>
<nav aria-label="Pastures">{''.join(f'<a href="#{animal}">{animal.title()}</a>' for animal in ANIMALS)}</nav>
<p>Each pen has eight separate dirt/grass floor blocks, 21 solid supports (oak planks and/or cobblestone),
14 boundary fences, two closed gates, and an elevated trough made from one waterlogged oak stair
against the fence and two upright oak trapdoors. The gates face north or south in this orientation.
Its mandatory feature adds the materials listed
for that animal. Place either gate last to request activation.</p>
<p>Coordinates use x east, z south and y up. The porch is the eight feature slots at x = -1..2,
z = -2, y = 1..2. Its columns may be in any order and only the block types count; unused slots
must be air. The floor space at x = 0..1,
z = 0..3 must be air at y = 1 and 2.</p>
<p>The trough may sit on <strong>either long side</strong>, beside one of the <strong>two middle floor
rows</strong> (z = 1 or 2). It is drawn at x = 3, z = 1 on a solid block at (3, 0, 1). On the other side,
mirror it to x = -2 with the stair facing west. Two pens can then share a fence row, with both troughs outside.</p>
<details><summary>Trough positions and states as drawn</summary>
<p>Place the stair against the fence with its full side facing away from the fence. Keep the
adjacent fence at (2, 1, 1) dry; attach and open each trapdoor against the stair's side,
then waterlog the stair. Trapdoor half and waterlogged state are not restricted.
Containment must still be checked in-game.</p>
<div class="table-wrap"><table><thead><tr><th>(x, y, z)</th><th>Block</th><th>Required state</th></tr></thead><tbody>{trough_rows}</tbody></table></div></details>
<p><strong>Legend:</strong> <span class="legend">{legend}</span></p>
</div>{cards}
<p>Generated by <code>python tools\\pasture_previews.py</code> from the pasture progression definitions.
See the pasture design note for construction, activation and implementation rules.</p>
</main></body></html>
"""


def main():
    OUTPUT.write_text(render(load_pastures()), encoding="utf-8")
    print(f"Wrote {OUTPUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
