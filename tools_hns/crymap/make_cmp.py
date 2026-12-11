#!/usr/bin/env python3
"""Three-panel comparison (Before / New / Crystal) at 16 px per tile: python3 make_cmp.py MapName before.png out.png"""
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import crylib as C
name, before, out = sys.argv[1:4]
panels = [("Before", Image.open(before).convert("RGB")), ("New", Image.fromarray(C.our_render(name))), ("Crystal", Image.fromarray(C.cry_render(name)).resize((0, 0)) if False else Image.fromarray(C.cry_render(name)))]
# Crystal blocks are 32 px for 2x2 steps = 16 px per step: native scale matches our 16 px/tile
try: f = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 28)
except Exception: f = ImageFont.load_default()
gap, top = 24, 48
Wd = sum(p.width for _, p in panels) + gap * (len(panels) + 1)
Hh = max(p.height for _, p in panels) + top + gap
im = Image.new("RGB", (Wd, Hh), (24, 24, 24)); d = ImageDraw.Draw(im)
x = gap
for t, p in panels:
    d.text((x, 8), "%s  (%dx%d tiles)" % (t, p.width // 16, p.height // 16), fill=(255, 255, 255), font=f)
    im.paste(p, (x, top)); x += p.width + gap
im.save(out); print(out, im.size)
