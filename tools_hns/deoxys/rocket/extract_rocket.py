"""extract_rocket.py - builds the SpaceAsteroid landing-craft sprites from REAL game art: the Space Center rocket
on Mossdeep City's launch gantry (gTileset_HoennMossdeep, MossdeepCity layout cells x63-64, y2-7, top layer only;
originally Pokemon Emerald's Mossdeep secondary tileset). Pixels are copied 1:1 (no redraw, no scaling):
  pics/misc/space_rocket_lower.png  64x64  (rocket rows 32..95 of the 32x96 cut, centred)
  pics/misc/space_rocket_upper.png  32x32  (rocket rows 0..31 = the nose)
  palettes/space_rocket.pal         the rocket's own 7 colours + transparent index 0
The two are placed as two objects, upper exactly 4 tiles above lower, so they join into one 85px rocket."""
import sys, struct
from pathlib import Path
from PIL import Image
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent)); sys.path.insert(0, str(HERE.parent / 'lint' / 'crown_v2'))
import render_maps as R, kit
ROOT = HERE.parents[2]
L = {l["id"]: l for l in kit.layouts_json()["layouts"] if l}
lay = L[kit.map_json('MossdeepCity')['layout']]
P = R.load_tileset(lay['primary_tileset'], True); S = R.load_tileset(lay['secondary_tileset'], False)
W, H = lay['width'], lay['height']
blocks = struct.unpack(f"<{W*H}H", (R.FR / lay['blockdata_filepath']).read_bytes()[:W * H * 2])
X0, Y0, X1, Y1 = 63, 2, 65, 8
cut = [[None] * 32 for _ in range(96)]
for by in range(Y0, Y1):
    for bx in range(X0, X1):
        mid = blocks[by * W + bx] & 0x3ff
        meta, idx = (P[1], mid) if mid < 640 else (S[1], mid - 640)
        ent = struct.unpack("<8H", meta[idx * 16:idx * 16 + 16])
        for sub in range(4):
            e = ent[4 + sub]                      # top layer: the rocket, nothing of the sky/grass behind it
            tid, hf, vf, pal = e & 0x3ff, (e >> 10) & 1, (e >> 11) & 1, (e >> 12) & 0xf
            tiles = P[0] if tid < 640 else S[0]; ti = tid if tid < 640 else tid - 640
            palette = (P[2] if pal < 7 else S[2]).get(pal); tile = tiles[ti]
            ox, oy = (bx - X0) * 16 + (sub % 2) * 8, (by - Y0) * 16 + (sub // 2) * 8
            for y in range(8):
                for x in range(8):
                    v = tile[7 - y if vf else y][7 - x if hf else x]
                    if v: cut[oy + y][ox + x] = tuple(c >> 3 for c in palette[v])   # back to GBA 5-bit
cols = sorted({c for r in cut for c in r if c})
assert len(cols) <= 15, cols
pal5 = [(31, 0, 31)] + cols + [(0, 0, 0)] * (15 - len(cols))
flat = [v * 8 for c in pal5 for v in c]
def img(w, h, rows, xoff, yoff):
    im = Image.new('P', (w, h), 0); im.putpalette(flat + [0] * (768 - len(flat)))
    for y, r in enumerate(rows):
        for x, c in enumerate(r):
            if c: im.putpixel((x + xoff, y + yoff), 1 + cols.index(c))
    return im
pics = ROOT / 'graphics/object_events/pics/misc'
img(64, 64, cut[32:96], 16, 0).save(pics / 'space_rocket_lower.png')
img(32, 32, cut[0:32], 0, 0).save(pics / 'space_rocket_upper.png')
(ROOT / 'graphics/object_events/palettes/space_rocket.pal').write_text(
    'JASC-PAL\r\n0100\r\n16\r\n' + ''.join('%d %d %d\r\n' % tuple(v * 8 for v in c) for c in pal5))
print('colours', len(cols), 'rocket rows', min(y for y in range(96) if any(cut[y])), '-', max(y for y in range(96) if any(cut[y])))
