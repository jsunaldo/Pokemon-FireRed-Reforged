#!/usr/bin/env python3
"""Contact sheet for the v3 Johto cast battle pics (HGSS vs GBC vs stand-in vs HnS leaders; Elm vs overworld vs Scientist). Run from worktree root."""
from pathlib import Path
from PIL import Image, ImageDraw
R = Path(".")
F = R / "graphics/trainers/front_pics"
HNS = Path("/Users/jsun/Library/CloudStorage/Dropbox/Claude/FireRed Legacy/pokemonHnS/graphics/object_events/pics/people/special/elm.png")
BG = (140, 190, 150, 255)

def load(p, crop=None):
    im = Image.open(p)
    pal = im.getpalette()
    im = im.convert("RGBA")
    if im.mode == "RGBA" and pal:
        # idx0 -> transparent
        i0 = Image.open(p)
        px = im.load(); q = i0.load()
        for y in range(im.height):
            for x in range(im.width):
                if q[x, y] == 0: px[x, y] = (0, 0, 0, 0)
    return im.crop(crop) if crop else im

rows = [
    ("Gold", [("HGSS (new)", load(F / "gold_hgss_front_pic.png")), ("GBC", load(F / "gold_gbc_front_pic.png")),
              ("stand-in Youngster", load(F / "youngster_front_pic.png")), ("HnS Falkner", load(F / "leader_falkner_front_pic.png")),
              ("HnS Clair", load(F / "leader_clair_front_pic.png"))]),
    ("Silver", [("HGSS (new)", load(F / "silver_hgss_front_pic.png")), ("GBC", load(F / "silver_gbc_front_pic.png")),
                ("stand-in Ninja Boy", load(F / "ninja_boy_front_pic.png")), ("HnS Falkner", load(F / "leader_falkner_front_pic.png")),
                ("HnS Clair", load(F / "leader_clair_front_pic.png"))]),
    ("Elm", [("PROF_ELM (new)", load(F / "prof_elm_front_pic.png")), ("HnS overworld", load(HNS, (0, 0, 16, 32)).resize((32, 64), 0)),
             ("stand-in Scientist", load(F / "scientist_front_pic.png")), ("source: FR Oak", load(F / "professor_oak_front_pic.png"))]),
]
S = 3; cw = 64 * S + 16
sheet = Image.new("RGBA", (cw * 5 + 90, len(rows) * (64 * S + 50) + 10), (30, 30, 30, 255))
d = ImageDraw.Draw(sheet)
for r, (name, items) in enumerate(rows):
    y0 = 10 + r * (64 * S + 50)
    d.text((6, y0 + 90), name, fill=(255, 255, 255, 255))
    for c, (lab, im) in enumerate(items):
        x0 = 80 + c * cw
        d.rectangle((x0, y0, x0 + 64 * S, y0 + 64 * S), fill=BG)
        im = im.resize((im.width * S, im.height * S), 0)
        sheet.paste(im, (x0 + (64 * S - im.width) // 2, y0 + 64 * S - im.height), im)
        d.text((x0, y0 + 64 * S + 4), lab, fill=(255, 255, 255, 255))
Path("docs/art").mkdir(exist_ok=True)
sheet.convert("RGB").save("docs/art/cast_battle_pics_v2_contact_sheet.png")
