"""gr.py - render an id grid with the SpaceAsteroid tileset pair (GeneralSpace + SeviiIslands67), with optional
id labels and grid. Also: python3 gr.py vanilla LAYOUT x0 y0 x1 y1 OUT  (crop of a vanilla layout, labelled)."""
import sys, struct
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent)); sys.path.insert(0, str(HERE.parent / "lint" / "crown_v2"))
import render_maps as R
from PIL import Image, ImageDraw
SCR = '/private/tmp/claude-501/-Users-jsun-Library-CloudStorage-Dropbox-Claude/8057a47b-98a9-4ded-a7e7-bc7717d74870/scratchpad/deoxys/'
_T = {}
def ts():
    if not _T:
        _T['p'] = R.load_tileset('gTileset_GeneralSpace', True)
        _T['s'] = R.load_tileset('gTileset_SeviiIslands67', False)
    return _T['p'], _T['s']

def render(grid, labels=False, sc=2, marks=None):
    (ptl, pmeta, ppals, _), (stl, smeta, spals, _) = ts()
    H = len(grid); W = len(grid[0])
    im = Image.new("RGB", (W * 16, H * 16), (30, 30, 40)); out = im.load()
    for by in range(H):
        for bx in range(W):
            mid = grid[by][bx]
            meta, idx = (pmeta, mid) if mid < 640 else (smeta, mid - 640)
            base = idx * 16
            if base + 16 > len(meta): continue
            ent = struct.unpack("<8H", meta[base:base + 16])
            for layer in range(2):
                for sub in range(4):
                    e = ent[layer * 4 + sub]
                    tid, hf, vf, pal = e & 0x3FF, (e >> 10) & 1, (e >> 11) & 1, (e >> 12) & 0xF
                    tiles = ptl if tid < 640 else stl; ti = tid if tid < 640 else tid - 640
                    if ti >= len(tiles): continue
                    palette = (ppals if pal < 7 else spals).get(pal)
                    if palette is None: continue
                    tile = tiles[ti]; ox, oy = bx * 16 + (sub % 2) * 8, by * 16 + (sub // 2) * 8
                    for y in range(8):
                        sy = 7 - y if vf else y
                        for x in range(8):
                            v = tile[sy][7 - x if hf else x]
                            if layer == 1 and v == 0: continue
                            out[ox + x, oy + y] = palette[v]
    im = im.resize((W * 16 * sc, H * 16 * sc), Image.NEAREST)
    if labels:
        d = ImageDraw.Draw(im); c = 16 * sc
        for y in range(H):
            for x in range(W):
                d.rectangle([x * c, y * c, x * c + c, y * c + c], outline=(70, 70, 70))
                if labels == 'ids': d.text((x * c + 2, y * c + 2), '%03X' % grid[y][x], fill=(255, 255, 0))
        for x in range(0, W, 5): d.text((x * c + 2, 0), str(x), fill=(0, 255, 255))
        for y in range(0, H, 5): d.text((0, y * c + 2), str(y), fill=(0, 255, 255))
    if marks:
        d = ImageDraw.Draw(im); c = 16 * sc
        for (x, y) in marks: d.rectangle([x * c + 1, y * c + 1, x * c + c - 2, y * c + c - 2], outline=(255, 0, 0), width=2)
    return im

if __name__ == '__main__' and sys.argv[1] == 'vanilla':
    import kit
    l = kit.vanilla_layouts()[sys.argv[2]]; x0, y0, x1, y1 = map(int, sys.argv[3:7])
    g = [[l.blocks[y * l.W + x] & 0x3ff for x in range(x0, x1)] for y in range(y0, y1)]
    render(g, 'ids', 3).save(SCR + sys.argv[7]); print(SCR + sys.argv[7])
