#!/usr/bin/env python3
"""viz.py MAP [OUT.png] [scale]: render the map with the reach overlay.  red = floor the BFS never stood on, green outline = warp, yellow = object."""
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE / "lint" / "crown_v2"))
import kit
import region_reach as R
from PIL import Image, ImageDraw

def main(a):
    name = a[0]
    out = a[1] if len(a) > 1 else "/tmp/reachwork/img/%s_reach.png" % name
    sc = int(a[2]) if len(a) > 2 else 2
    w = R.World(npcs="block", virtual=R.load_virtual())
    res = w.run([R.START])
    m = w.by_name[name]
    kit.render(name, out, scale=sc, grid=False)
    im = Image.open(out).convert("RGBA")
    ov = Image.new("RGBA", im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    T = res.tiles.get(m.i, set())
    c = 16 * sc
    for y in range(m.H):
        for x in range(m.W):
            if (x, y) in m.warp_at:
                d.rectangle([x * c, y * c, x * c + c - 1, y * c + c - 1], outline=(0, 255, 0, 255), width=2)
            if not m.col[y][x] and (x, y) not in T and m.beh[y][x] not in R.kit.MB_SURFABLE and m.beh[y][x] < 0x80:
                d.rectangle([x * c, y * c, x * c + c - 1, y * c + c - 1], fill=(255, 0, 0, 90))
            elif (x, y) in T and (x, y) not in m.warp_at:
                d.rectangle([x * c + c // 3, y * c + c // 3, x * c + 2 * c // 3, y * c + 2 * c // 3], fill=(0, 120, 255, 70))
    for o in m.objs:
        d.rectangle([o["x"] * c + 2, o["y"] * c + 2, o["x"] * c + c - 3, o["y"] * c + c - 3], outline=(255, 255, 0, 255), width=2)
    for x in range(0, m.W, 5):
        for y in range(0, m.H, 5):
            d.text((x * c + 1, y * c), "%d,%d" % (x, y), fill=(255, 255, 255, 255))
    Image.alpha_composite(im, ov).convert("RGB").save(out)
    print(out)
main(sys.argv[1:])
