"""Rebuild graphics/object_events/pics/misc/whirlpool.png as a smooth 16-frame spin.
Source art = frame 0 of the previous sheet (git show 2c8a7d123:graphics/object_events/pics/misc/whirlpool.png);
the old 5 frames were near-identical and frame 4 sat 8 px left of the rest (a jerk every loop).
Each frame is frame 0 rotated counter-clockwise (inward flow) about the whirlpool's centre, 22.5 deg per frame, 4x4 supersampled,
using only the sheet's own palette indices. Usage: python3 make_whirlpool.py SRC.png OUT.png [contact.png]"""
import sys, math
import numpy as np
from PIL import Image
N = 16; CX, CY = 41.5, 47.5; SS = 4
src = Image.open(sys.argv[1]); pal = src.getpalette(); a = np.array(src)
f0 = a[:, :64]
def rot(deg):
    if deg == 0: return f0.copy()
    t = math.radians(deg); c, s = math.cos(t), math.sin(t)
    out = np.zeros((64, 64), np.uint8)
    off = (np.arange(SS) + 0.5) / SS - 0.5
    for y in range(64):
        for x in range(64):
            votes = {}
            for oy in off:
                for ox in off:
                    vx, vy = x + ox - CX, -(y + oy - CY)            # math coords, y up
                    sx, sy = c * vx + s * vy, -s * vx + c * vy       # inverse of CCW rotation by t
                    ix, iy = int(math.floor(sx + CX + 0.5 - 0.0)), int(math.floor(-sy + CY + 0.5 - 0.0))
                    ix, iy = int(round(sx + CX)), int(round(-sy + CY))
                    v = int(f0[iy, ix]) if 0 <= ix < 64 and 0 <= iy < 64 else 0
                    votes[v] = votes.get(v, 0) + 1
            opaque = SS * SS - votes.get(0, 0)
            if opaque * 2 > SS * SS:
                out[y, x] = max(((n, v) for v, n in votes.items() if v), key=lambda t: t[0])[1]
    return out
frames = [rot(i * 360.0 / N) for i in range(N)]
sheet = np.concatenate(frames, axis=1)
im = Image.fromarray(sheet, 'P'); im.putpalette(pal); im.info['transparency'] = 0
im.save(sys.argv[2], transparency=0)
print('frames', N, 'opaque px', [int((f != 0).sum()) for f in frames], 'bbox clip', [int((f[0] | f[:, 0] | f[-1] | f[:, -1]).any()) for f in frames])
if len(sys.argv) > 3:
    rgb = Image.open(sys.argv[2]).convert('RGBA'); rows = 2; W = N // rows
    bg = Image.new('RGBA', (W * 64, rows * 64), (60, 90, 160, 255))
    for i in range(N):
        bg.alpha_composite(rgb.crop((i * 64, 0, i * 64 + 64, 64)), ((i % W) * 64, (i // W) * 64))
    bg.convert('RGB').resize((W * 256, rows * 256), Image.NEAREST).save(sys.argv[3])
