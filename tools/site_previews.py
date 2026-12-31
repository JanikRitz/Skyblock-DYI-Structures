"""Generate the Beach and Trail Ruins blueprints from the layouts in site_datapack.py."""

from collections import Counter
from html import escape

from site_datapack import BEACH, BEACH_MAX, BEACH_MIN, RUINS, beach_blocks
from structure_previews import LABELS, OUTPUT, ROOT, cell, isometric, legend, page


LABELS.update({
    "shore": ("H", "Shore: cobblestone, erodes to sand", "#d9cb95"),
    "seabed": ("U", "Seabed: cobblestone, erodes to gravel or clay", "#8f8f98"),
    "solid": ("S", "Bank: anything that holds the water, not checked", "#a3a39d"),
    "support": ("+", "Support: any solid block, not checked", "#d5d6d0"),
    "barrel": ("B", "Barrel, placed last", "#8a6238"),
    "ruin_wall": ("M", "Mud bricks or bricks", "#9a6b52"),
    "tower_terracotta": ("T", "Tower: terracotta, any colour", "#4f5d86"),
    "room_terracotta": ("R", "Room: terracotta, any colour", "#a2503c"),
    "glazed": ("Z", "Glazed terracotta, any colour", "#e6bd3f"),
    "fill": ("V", "Gravel, coarse dirt or dirt", "#8b7d6c"),
    "road": ("C", "Road: cobblestone, stone or stone bricks", "#aaaaa4"),
    "dig_common": ("g", "Dig site: gravel, common finds", "#97918f"),
    "dig_rare": ("G", "Dig site: gravel, common and rare finds", "#6f6a6e"),
    "loom": ("L", "Loom, placed last", "#cbb79a"),
})


def layer(blocks, y):
    xs = range(min(x for x, _, _ in blocks), max(x for x, _, _ in blocks) + 1)
    zs = range(min(z for _, _, z in blocks), max(z for _, _, z in blocks) + 1)
    cells = ['<span class="coord">z\\x</span>'] + [f'<span class="coord">{x}</span>' for x in xs]
    for z in zs:
        cells.append(f'<span class="coord">{z}</span>')
        cells += [cell(blocks.get((x, y, z)), {}) for x in xs]
    return (f'<div><h4>y = {y}</h4><div class="grid" style="grid-template-columns:repeat({len(xs) + 1},2rem)">'
            f'{"".join(cells)}</div></div>')


def render(title, blocks, names, intro, cutaway_text, hide, more=""):
    drawn = {pos: (name, {}) for pos, name in blocks.items()}
    counts = Counter(blocks.values())
    materials = "".join(f"<li>{counts[name]} {escape(LABELS[name][1])}</li>" for name in names)
    levels = sorted({y for _, y, _ in blocks}, reverse=True)
    body = f"""
<div class="intro"><p><strong>Implemented tier-1 milestone.</strong> The layout below is the source of
the datapack's block checks. It may face any direction.</p>{intro}
<p><strong>Legend:</strong> <span class="legend">{legend(names)}</span></p></div>
<section class="panel"><div class="overview">{isometric(drawn, title)}
<div><h3>Materials</h3><ul>{materials}</ul></div></div>
<h3>Cutaway</h3><p>{escape(cutaway_text)}</p>{isometric(drawn, title + ", cutaway", hide)}
<h3>Exact layers <small>(north at the top; dots are unchecked)</small></h3>
<div class="layers">{"".join(layer(blocks, y) for y in levels)}</div></section>{more}"""
    return page(title, body)


def beach_sizes():
    rows = "".join(f"<tr><td>{name}</td><td>{low}</td><td>{high}</td></tr>" for name, low, high in zip(
        ("Water, along the shore", "Water, out to sea", "Water depth", "Shore, away from the water"),
        BEACH_MIN, BEACH_MAX))
    largest = {pos: (name, {}) for pos, name in beach_blocks(*BEACH_MAX, dock=6).items()}
    return f"""<section class="panel"><h2>Larger and natural beaches</h2>
<p>The layout above is the smallest beach. Each measure can be chosen freely; the depth below the dock sets the level
of the seabed. The banks can have any shape and may also reach into the pond, as long as 15 blocks of water stay as
deep as below the dock. The dock keeps its size: it may stand anywhere along the shore, with its fences on either side.
Larger beaches erode more blocks at a time.</p>
<table><thead><tr><th>Blocks</th><th>Smallest</th><th>Largest</th></tr></thead><tbody>{rows}</tbody></table>
<h3>Largest size, dock in the middle</h3>{isometric(largest, "Largest beach with the dock in the middle")}</section>"""


def outputs():
    return {
        OUTPUT / "beach-preview.html": render(
            "Phase 1: Beach", BEACH.blocks,
            ("water", "shore", "seabed", "solid", "oak_planks", "oak_fence", "barrel", "support"),
            "<p>Fill the pond, then put the barrel on the end of the dock. Four buckets per layer are enough: at "
            "(0, 0), (2, 0), (4, 0) and (0, 2) in x and z. The sea slowly erodes the shore to "
            "sand and the seabed to gravel and clay. Build it at island height: the water surface (y = 0 here) "
            "must be between world y = 51 and 64, or no fish can spawn. The sea adds missing supports itself.</p>",
            "The right-hand and front walls are hidden to show the water, the seabed and its support.",
            lambda pos, name: name in ("solid", "support") and pos[1] > -4 and (pos[0] == 5 or pos[2] > 2),
            beach_sizes()),
        OUTPUT / "trail-ruins-preview.html": render(
            "Phase 1: Trail Ruins", RUINS.blocks,
            ("ruin_wall", "tower_terracotta", "room_terracotta", "glazed", "fill", "road", "dig_common",
             "dig_rare", "loom", "support"),
            "<p>A small version of a vanilla ruin: the broken tower, a room next to it and a piece of the main "
            "road. Set the loom into the middle of the room last. The dig-site gravel slowly turns suspicious; "
            "brush it from above. Step in over the broken front wall; from its top you reach the tower.</p>",
            "The room's front and right-hand walls are hidden to show the dig site around the loom.",
            lambda pos, name: pos[1] > 0 and (pos[0] == 8 or (pos[0] > 4 and pos[2] == 4))),
    }


def main():
    for path, text in outputs().items():
        path.write_text(text, encoding="utf-8", newline="\n")
        print(f"Wrote {path.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
