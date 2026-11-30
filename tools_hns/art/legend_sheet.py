#!/usr/bin/env python3
"""Contact sheet of the ported HnS legendary overworld sheets, rendered from the PNG index data + the emitted JASC .pal."""
from pathlib import Path
from PIL import Image, ImageDraw
ROOT = Path(__file__).resolve().parent.parent.parent
PICS = ROOT / "graphics/object_events/pics/pokemon"
PALS = ROOT / "graphics/object_events/palettes"
NAMES = [("suicune", 32), ("raikou", 32), ("entei", 32), ("celebi", 32), ("ho_oh", 64), ("lugia", 64)]
LABELS = ["S idle", "S walk", "N idle", "N walk", "W idle", "W walk"]
BG = (120, 160, 120)

def pal(p):
    return [tuple(int(x) for x in l.split()) for l in p.read_text().split("\n")[3:19]]

def render(n):
    im = Image.open(PICS / f"{n}.png"); assert im.mode == "P"
    P = pal(PALS / f"{n}.pal"); px = im.load()
    out = Image.new("RGBA", im.size, BG + (255,)); o = out.load()
    for y in range(im.size[1]):
        for x in range(im.size[0]):
            if px[x, y]: o[x, y] = P[px[x, y]] + (255,)
    return out

S = 2
W = 6 * 64 * S + 7 * 6
rows = [32 * S + 24] * 4 + [64 * S + 24] * 2
sheet = Image.new("RGB", (W, 22 + sum(rows) + 8), (30, 30, 30))
d = ImageDraw.Draw(sheet); y = 4
d.text((6, y), "HnS legendaries, in-game palettes (x2). Frame order: S idle, S walk, N idle, N walk, W idle, W walk (east = flip W)", fill=(255, 255, 255)); y += 18
for (n, px), h in zip(NAMES, rows):
    d.text((6, y), f"{n}  {px}x{px}", fill=(255, 255, 0)); y += 12
    im = render(n).resize((px * 6 * S, px * S), Image.NEAREST)
    sheet.paste(im, (6, y))
    for i in range(6):
        d.text((6 + i * px * S + 2, y + px * S + 1), LABELS[i], fill=(200, 200, 200))
    y += px * S + 12
sheet.save(ROOT / "tools_hns/art/legend_sheet.png")
