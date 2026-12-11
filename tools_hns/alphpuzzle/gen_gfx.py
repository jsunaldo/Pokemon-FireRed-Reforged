#!/usr/bin/env python3
"""Ruins of Alph slide puzzle art. Source: pokecrystal gfx/unown_puzzle/*.png (48x48, 2 shades), doubled to 96x96,
each 24x24 piece given a 1px dark border, re-indexed to a 16-colour stone palette.  Output: graphics/unown_puzzle/.
Usage (from the repo root): python3 tools_hns/alphpuzzle/gen_gfx.py"""
import os
from PIL import Image
SRC = os.path.join(os.path.dirname(__file__), '..', '..', '..', 'pokecrystal', 'gfx', 'unown_puzzle')
OUT = os.path.join(os.path.dirname(__file__), '..', '..', 'graphics', 'unown_puzzle')
PAL = [(24, 18, 12), (226, 204, 150), (110, 72, 40), (50, 32, 18), (92, 76, 58), (60, 48, 36), (70, 56, 40), (84, 66, 46),
       (255, 246, 200), (200, 60, 40), (0, 0, 0), (0, 0, 0), (0, 0, 0), (0, 0, 0), (0, 0, 0), (0, 0, 0)]
def pal_img(w, h):
    im = Image.new('P', (w, h), 0)
    flat = []
    for c in PAL: flat += list(c)
    im.putpalette(flat)
    return im
for n in ('kabuto', 'omanyte', 'aerodactyl', 'hooh'):
    s = Image.open(os.path.join(SRC, n + '.png')).convert('L').resize((96, 96), Image.NEAREST)
    im = pal_img(96, 96)
    px = im.load(); sp = s.load()
    for y in range(96):
        for x in range(96):
            v = sp[x, y]
            px[x, y] = 2 if v < 128 else 1
    for py in range(4):
        for pxx in range(4):
            x0, y0 = pxx * 24, py * 24
            for i in range(24):
                for (x, y) in ((x0 + i, y0), (x0 + i, y0 + 23), (x0, y0 + i), (x0 + 23, y0 + i)):
                    px[x, y] = 3
    im.save(os.path.join(OUT, n + '.png'))
# frame tiles: 0 blank/dark, 1 brick wall, 2 ring slot, 3 centre slot
fr = pal_img(32, 8); f = fr.load()
for x in range(32):
    for y in range(8):
        t = x // 8; lx = x % 8
        if t == 0: c = 0
        elif t == 1:
            row = y // 4; off = 0 if row == 0 else 4
            c = 5 if (y % 4 == 3 or (lx + off) % 8 == 7) else 4
        elif t == 2: c = 7 if (lx in (0,) or y == 0) else 5
        else: c = 6 if not (lx == 7 or y == 7) else 5
        f[x, y] = c
fr.save(os.path.join(OUT, 'frame.png'))
with open(os.path.join(OUT, 'palette.pal'), 'w') as fh:
    fh.write('JASC-PAL\n0100\n16\n')
    for c in PAL: fh.write('%d %d %d\n' % c)
