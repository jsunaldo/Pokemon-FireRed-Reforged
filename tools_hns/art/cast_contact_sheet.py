#!/usr/bin/env python3
"""Contact sheet: current stand-in battle pics vs GBC options vs HnS leader references."""
from pathlib import Path
from PIL import Image, ImageDraw
ROOT = Path(__file__).resolve().parent.parent.parent
d = ROOT / "graphics/trainers/front_pics"
items = [("Youngster (Gold now)", "youngster"), ("Ninja Boy (Silver now)", "ninja_boy"), ("Scientist (Elm now)", "scientist"),
         ("GBC Gold (chris)", "gold_gbc"), ("GBC Silver (rival2)", "silver_gbc"),
         ("HnS Clair (ref)", "leader_clair"), ("HnS Falkner (ref)", "leader_falkner")]
S = 3
W = Image.new("RGB", (len(items) * 64 * S + 10, 64 * S + 30), (136, 153, 170))
dr = ImageDraw.Draw(W)
for k, (lab, f) in enumerate(items):
    p = Image.open(d / f"{f}_front_pic.png")
    rgb = p.convert("RGB")
    idx = list(p.getdata())
    a = Image.new("L", p.size)
    a.putdata([0 if v == 0 else 255 for v in idx])
    rgb = rgb.convert("RGBA"); rgb.putalpha(a)
    rgb = rgb.resize((64 * S, 64 * S), Image.NEAREST)
    W.paste(rgb, (5 + k * 64 * S, 25), rgb)
    dr.text((8 + k * 64 * S, 8), lab, fill="white")
W.save(ROOT / "docs/art/cast_battle_pics_contact_sheet.png")
