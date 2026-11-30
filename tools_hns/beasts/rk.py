"""rk.py - Raikou summit helpers: render arbitrary block grids (with optional id labels), vanilla crops."""
import sys, struct
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE / "lint" / "crown_v2"))
import kit
import render_maps as RM
from PIL import Image, ImageDraw

_ts = {}
def _load(pair):
    if pair not in _ts:
        _ts[pair] = (RM.load_tileset(pair[0], True), RM.load_tileset(pair[1], False))
    return _ts[pair]

def render_blocks(pair, W, H, blocks, out, scale=2, labels=False, x0=0, y0=0, marks=()):
    (ptiles, pmeta, ppals, pattrs), (stiles, smeta, spals, sattrs) = _load(pair)
    im = Image.new("RGB", (W * 16, H * 16), (30, 30, 40)); px = im.load()
    for by in range(H):
        for bx in range(W):
            mid = blocks[by * W + bx] & 0x3FF
            meta, idx = (pmeta, mid) if mid < 640 else (smeta, mid - 640)
            base = idx * 16
            if base + 16 > len(meta):
                continue
            ent = struct.unpack("<8H", meta[base:base + 16])
            for layer in range(2):
                for sub in range(4):
                    e = ent[layer * 4 + sub]
                    tid, hf, vf, pal = e & 0x3FF, (e >> 10) & 1, (e >> 11) & 1, (e >> 12) & 0xF
                    tiles = ptiles if tid < 640 else stiles
                    ti = tid if tid < 640 else tid - 640
                    if ti >= len(tiles): continue
                    palette = (ppals if pal < 7 else spals).get(pal)
                    if palette is None: continue
                    tile = tiles[ti]; ox, oy = bx * 16 + (sub % 2) * 8, by * 16 + (sub // 2) * 8
                    for y in range(8):
                        sy = 7 - y if vf else y
                        for x in range(8):
                            v = tile[sy][7 - x if hf else x]
                            if layer == 1 and v == 0: continue
                            px[ox + x, oy + y] = palette[v]
    im = im.resize((W * 16 * scale, H * 16 * scale), Image.NEAREST)
    dr = ImageDraw.Draw(im)
    c = 16 * scale
    for (mx, my, col) in marks:
        dr.rectangle([mx * c, my * c, mx * c + c - 1, my * c + c - 1], outline=col, width=2)
    if labels:
        for by in range(H):
            for bx in range(W):
                mid = blocks[by * W + bx] & 0x3FF
                dr.text((bx * c + 1, by * c + 1), f"{mid:03X}", fill=(255, 255, 0))
                dr.text((bx * c + 1, by * c + c - 11), f"{(blocks[by*W+bx]>>10)&3}{blocks[by*W+bx]>>12:X}", fill=(0, 255, 255))
            dr.text((1, by * c + c // 2), str(by + y0), fill=(255, 80, 80))
        for bx in range(W):
            dr.text((bx * c + c // 2, c // 2), str(bx + x0), fill=(255, 80, 80))
        for x in range(0, im.width, c): dr.line([(x, 0), (x, im.height)], fill=(90, 90, 90))
        for y in range(0, im.height, c): dr.line([(0, y), (im.width, y)], fill=(90, 90, 90))
    im.save(out)
    return out

def crop(lid, x0, y0, w, h):
    l = kit.vanilla_layouts()[lid]
    return l.pair, [l.blocks[y * l.W + x] for y in range(y0, y0 + h) for x in range(x0, x0 + w)]

if __name__ == "__main__":
    lid, x0, y0, w, h = sys.argv[1], *map(int, sys.argv[2:6])
    out = sys.argv[6]
    pair, b = crop(lid, x0, y0, w, h)
    render_blocks(pair, w, h, b, out, scale=int(sys.argv[7]) if len(sys.argv) > 7 else 3, labels=True, x0=x0, y0=y0)
