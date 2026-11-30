#!/usr/bin/env python3
"""Contact sheet of the ported HnS art, rendered from the PNG index data + the emitted JASC .pal (index 0 transparent)."""
from pathlib import Path
from PIL import Image, ImageDraw
ROOT = Path(__file__).resolve().parent.parent.parent
FP = ROOT / "graphics/trainers"
OW = ROOT / "graphics/object_events"
PICS = ["elite_four_will", "elite_four_karen", "eusine", "kimono_girl", "leader_falkner", "leader_bugsy",
        "leader_whitney", "leader_morty", "leader_chuck", "leader_jasmine", "leader_pryce", "leader_clair"]
OWS = ["e4_will", "e4_karen", "eusine", "kimono_girl"]
BG = (120, 160, 120)

def pal(p):
    L = p.read_text().split("\n")[3:19]
    return [tuple(int(x) for x in l.split()) for l in L]

def render(png, palf):
    im = Image.open(png)
    assert im.mode == "P"
    P = pal(palf)
    px = im.load()
    out = Image.new("RGBA", im.size, BG + (255,))
    o = out.load()
    for y in range(im.size[1]):
        for x in range(im.size[0]):
            i = px[x, y]
            if i != 0:
                o[x, y] = P[i] + (255,)
    return out

S = 2
W = 4 * 64 * S + 5 * 8
cols = 4
rows_pics = 3
H_pics = rows_pics * (64 * S + 22) + 8
H_ow = len(OWS) * (32 * S + 22) + 8
sheet = Image.new("RGB", (max(W, 9 * 16 * S + 16), 24 + H_pics + 24 + H_ow), (30, 30, 30))
d = ImageDraw.Draw(sheet)
d.text((8, 6), "FRONT PICS (64x64, x2)", fill=(255, 255, 255))
for k, n in enumerate(PICS):
    im = render(FP / "front_pics" / f"{n}_front_pic.png", FP / "palettes" / f"{n}.pal").resize((64 * S, 64 * S), Image.NEAREST)
    x = 8 + (k % cols) * (64 * S + 8)
    y = 24 + (k // cols) * (64 * S + 22)
    sheet.paste(im, (x, y))
    d.text((x, y + 64 * S + 4), n, fill=(255, 255, 255))
y0 = 24 + H_pics
d.text((8, y0), "OVERWORLD FRAMES (16x32 x9, x2): S, N, W, walkS1, walkS2, walkN1, walkN2, walkW1, walkW2", fill=(255, 255, 255))
for r, n in enumerate(OWS):
    im = render(OW / "pics/people" / f"{n}.png", OW / "palettes" / f"{n}.pal").resize((144 * S, 32 * S), Image.NEAREST)
    y = y0 + 20 + r * (32 * S + 22)
    sheet.paste(im, (8, y))
    d.text((8, y + 32 * S + 4), n, fill=(255, 255, 255))
out = ROOT / "tools_hns/art/contact_sheet.png"
sheet.save(out)
print(out, sheet.size)
