"""Layouts and blueprints for the Beach and the Trail Ruins; neither is implemented yet.

When a structure is implemented, its layout moves into a datapack generator like village_datapack.py.
"""

from collections import Counter
from html import escape

from structure_previews import LABELS, OUTPUT, ROOT, cell, isometric, legend, page


LABELS.update({
    "shore": ("H", "Shore: cobblestone, erodes to sand", "#d9cb95"),
    "seabed": ("U", "Seabed: cobblestone, erodes to gravel or clay", "#8f8f98"),
    "solid": ("S", "Pond wall: any solid block", "#a3a39d"),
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

# Positions are (x, y, z): x east, y up, z south.
BARREL = (0, 2, 1)
TURTLES = ((1, 1, 4), (3, 1, 4))
LOOM = (6, 1, 2)


def beach():
    """A pond of 5x3 water, three deep, open to a 5x3 shore; y=0 is the water surface and the sand."""
    blocks = {}
    for x in range(5):
        for z in range(3):
            blocks[(x, -4, z)] = "support"
            blocks[(x, -3, z)] = "seabed"
            for y in (-2, -1, 0):
                blocks[(x, y, z)] = "water"
        for y in (-2, -1, 0):
            blocks[(x, y, -1)] = "solid"
            if y < 0:
                blocks[(x, y, 3)] = "solid"
        for z in (3, 4, 5):
            blocks[(x, 0, z)] = "shore"
            if z > 3:
                blocks[(x, -1, z)] = "support"
    for z in range(3):
        for y in (-2, -1, 0):
            blocks[(-1, y, z)] = blocks[(5, y, z)] = "solid"
    for z in (1, 2, 3):
        blocks[(-1, 1, z)] = blocks[(0, 1, z)] = "oak_planks"
    for z in (1, 2):
        blocks[(-1, 2, z)] = "oak_fence"
    blocks[BARREL] = "barrel"
    return blocks


def trail_ruins():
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


def layer(blocks, y):
    xs = range(min(x for x, _, _ in blocks), max(x for x, _, _ in blocks) + 1)
    zs = range(min(z for _, _, z in blocks), max(z for _, _, z in blocks) + 1)
    cells = ['<span class="coord">z\\x</span>'] + [f'<span class="coord">{x}</span>' for x in xs]
    for z in zs:
        cells.append(f'<span class="coord">{z}</span>')
        cells += [cell(blocks.get((x, y, z)), {}) for x in xs]
    return (f'<div><h4>y = {y}</h4><div class="grid" style="grid-template-columns:repeat({len(xs) + 1},2rem)">'
            f'{"".join(cells)}</div></div>')


def render(title, blocks, names, intro, cutaway_text, hide):
    drawn = {pos: (name, {}) for pos, name in blocks.items()}
    counts = Counter(blocks.values())
    materials = "".join(f"<li>{counts[name]} {escape(LABELS[name][1])}</li>" for name in names)
    levels = sorted({y for _, y, _ in blocks}, reverse=True)
    body = f"""
<div class="intro"><p class="note"><strong>Draft; not in the datapack yet.</strong></p>{intro}
<p><strong>Legend:</strong> <span class="legend">{legend(names)}</span></p></div>
<section class="panel"><div class="overview">{isometric(drawn, title)}
<div><h3>Materials</h3><ul>{materials}</ul></div></div>
<h3>Cutaway</h3><p>{escape(cutaway_text)}</p>{isometric(drawn, title + ", cutaway", hide)}
<h3>Exact layers <small>(north at the top; dots are unchecked)</small></h3>
<div class="layers">{"".join(layer(blocks, y) for y in levels)}</div></section>"""
    return page(title, body)


def outputs():
    return {
        OUTPUT / "beach-preview.html": render(
            "Draft: Beach", beach(),
            ("water", "shore", "seabed", "solid", "oak_planks", "oak_fence", "barrel", "support"),
            "<p>Fill the pond, then put the barrel on the end of the dock. Four buckets per layer are enough: at "
            "(0, 0), (2, 0), (4, 0) and (0, 2) in x and z. The sea slowly erodes the shore to "
            "sand and the seabed to gravel and clay. Build it at island height: the water surface (y = 0 here) "
            "must be between world y = 51 and 64, or no fish can spawn.</p>",
            "The right-hand and front walls are hidden to show the water, the seabed and its support.",
            lambda pos, name: name in ("solid", "support") and pos[1] > -4 and (pos[0] == 5 or pos[2] > 2)),
        OUTPUT / "trail-ruins-preview.html": render(
            "Draft: Trail Ruins", trail_ruins(),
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
