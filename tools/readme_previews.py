"""Export drawings from the HTML blueprints as the SVG images shown in README.md.

GitHub shows HTML files as source code only. Run this after the other preview generators.
"""

import re

from structure_previews import OUTPUT as BLUEPRINTS, ROOT


OUTPUT = ROOT / "docs" / "previews"
BACKGROUND = "#e9f1e4"
DRAWING = re.compile(r'<svg class="iso" viewBox="([^"]+)" role="img" aria-label="([^"]+)">(.*?)</svg>', re.S)

# Image name: (blueprint page, label of the drawing on that page)
IMAGES = {
    "camp": ("camp-preview.html", "Restored camp"),
    "camp-cutaway": ("camp-preview.html", "Restored camp, with tent roof and leaves hidden"),
    "mineshaft": ("mineshaft-preview.html", "Cutaway of the mineshaft module"),
    "village": ("village-preview.html", "Village house with farm plot and meeting place"),
    "village-cutaway": ("village-preview.html", "Cutaway of the village house"),
    "beach": ("beach-preview.html", "Phase 1: Beach"),
    "beach-cutaway": ("beach-preview.html", "Phase 1: Beach, cutaway"),
    "trail-ruins": ("trail-ruins-preview.html", "Phase 1: Trail Ruins"),
    "trail-ruins-cutaway": ("trail-ruins-preview.html", "Phase 1: Trail Ruins, cutaway"),
} | {
    f"pasture-{animal}": ("pasture-previews.html", f"Schematic isometric view of the {animal} pasture")
    for animal in ("cow", "pig", "sheep", "chicken", "horse", "donkey")
}


def outputs():
    pages = {page: {label: (view, shapes) for view, label, shapes in
                    DRAWING.findall((BLUEPRINTS / page).read_text(encoding="utf-8"))}
             for page in {page for page, _ in IMAGES.values()}}
    images = {}
    for name, (page, label) in IMAGES.items():
        view, shapes = pages[page][label]
        x, y, width, height = view.split()
        images[OUTPUT / f"{name}.svg"] = (
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{view}" width="{width}" height="{height}" '
            f'role="img" aria-label="{label}">'
            f'<rect x="{x}" y="{y}" width="{width}" height="{height}" rx="8" fill="{BACKGROUND}"/>{shapes}</svg>\n')
    return images


def main():
    OUTPUT.mkdir(parents=True, exist_ok=True)
    for path, text in outputs().items():
        path.write_text(text, encoding="utf-8", newline="\n")
        print(f"Wrote {path.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
