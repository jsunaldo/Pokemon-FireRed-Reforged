#!/usr/bin/env python3
"""Render Route119_SecretBase: Emerald-semantics render of the design (original tileset files) vs FireRed-semantics render of the
registered map (converted files, as the build includes them) - must match pixel for pixel - then interior.png (2x) + annotated copy.
    python3 tools_hns/sbase_render.py OUTDIR"""
import json, struct, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, str(Path(__file__).resolve().parent))
import hoenn_render as R
import hoenn_int_render as IR          # patches R.fr_tileset_paths to read the hoenn_int_* headers
import sbase_design as SD

EM = R.EM


def emerald_render(d):
    pd, sd = EM / "data/tilesets/primary/secret_base", EM / "data/tilesets/secondary/secret_base"
    vd = sd / "blue_cave"
    pt, st = R.read_tiles(pd / "tiles.png"), R.read_tiles(vd / "tiles.png")
    pm, sm = (pd / "metatiles.bin").read_bytes(), (sd / "metatiles.bin").read_bytes()
    ppal = [R.read_pal(pd / "palettes" / ("%02d.pal" % i)) for i in range(16)]
    spal = [R.read_pal(vd / "palettes" / ("%02d.pal" % i)) for i in range(16)]
    meta = lambda m: (struct.unpack_from("<8H", pm, m * 16) if (m + 1) * 16 <= len(pm) else None) if m < 512 else struct.unpack_from("<8H", sm, (m - 512) * 16)
    tile = lambda t: (pt[t] if t < len(pt) else None) if t < 512 else (st[t - 512] if t - 512 < len(st) else None)
    color = lambda p, i: (ppal[p] if p < 6 else spal[p])[i]
    blocks = [d["ids"][y][x] for y in range(d["H"]) for x in range(d["W"])]
    img, errs = R.draw(blocks, d["W"], d["H"], meta, tile, color)
    return img, errs


def font(n):
    for p in ("/System/Library/Fonts/Helvetica.ttc", "/System/Library/Fonts/Supplemental/Arial.ttf"):
        try:
            return ImageFont.truetype(p, n)
        except Exception:
            pass
    return ImageFont.load_default()


def annotate(img, d, S=2):
    T = 16 * S
    im = Image.fromarray(img).resize((img.shape[1] * S, img.shape[0] * S), Image.NEAREST).convert("RGBA")
    ov = Image.new("RGBA", im.size, (0, 0, 0, 0))
    g = ImageDraw.Draw(ov)
    f, fs = font(11 * S // 2 + 3), font(9 * S // 2 + 2)

    def box(x, y, col, label):
        g.rectangle([x * T + 1, y * T + 1, x * T + T - 2, y * T + T - 2], outline=col + (255,), width=3, fill=col + (70,))
        g.text((x * T + T // 2, y * T + T // 2), label, fill=(255, 255, 255, 255), font=f, anchor="mm", stroke_width=2, stroke_fill=(0, 0, 0, 255))
    for i, (x, y) in enumerate(d["dolls"]):
        box(x, y, (255, 60, 200), "D%d" % (i + 1))
    box(*d["trainer"], (255, 170, 0), "T")
    tx, ty = d["trainer"]
    g.line([tx * T + T // 2, ty * T + T - 2, tx * T + T // 2, (ty + 1) * T + 4], fill=(255, 170, 0, 255), width=3)
    box(*d["exit"], (60, 200, 255), "EXIT")
    ex, ey = d["exit"]
    g.polygon([(ex * T + T // 2, (ey + 1) * T + T - 2), (ex * T + 4, (ey + 1) * T + 4), (ex * T + T - 4, (ey + 1) * T + 4)], fill=(60, 200, 255, 255))
    box(*d["pc"], (90, 255, 90), "PC")
    out = Image.alpha_composite(im, ov)
    bar = Image.new("RGBA", (out.width, 30 * S // 2 + 6), (20, 20, 20, 255))
    b = ImageDraw.Draw(bar)
    items = [((255, 60, 200), "D1-D4 Poke Doll spots"), ((255, 170, 0), "T trainer (faces down)"), ((60, 200, 255), "EXIT warp mat"), ((90, 255, 90), "PC")]
    x = 6
    for col, t in items:
        b.rectangle([x, 8, x + 12, 20], fill=col + (255,))
        b.text((x + 17, 14), t, fill=(235, 235, 235, 255), font=fs, anchor="lm")
        x += 17 + int(b.textlength(t, font=fs)) + 14
    canvas = Image.new("RGBA", (out.width, out.height + bar.height))
    canvas.paste(out, (0, 0))
    canvas.paste(bar, (0, out.height))
    return canvas.convert("RGB")


def main():
    out = Path(sys.argv[1])
    out.mkdir(parents=True, exist_ok=True)
    d = SD.design()
    ei, ee = emerald_render(d)
    fi, fe, fb, fl, _ = R.render_fr("Route119_SecretBase")
    diff = int(np.any(ei != fi, axis=2).sum())
    print("emerald render errors", len(ee), "fr render errors", len(fe), "pixel diff emerald-vs-converted:", diff, "px of", fi.shape[0] * fi.shape[1])
    Image.fromarray(fi).resize((fi.shape[1] * 2, fi.shape[0] * 2), Image.NEAREST).save(out / "interior.png")
    annotate(fi, d).save(out / "interior_annotated.png")
    # also a collision overlay for review
    return diff


if __name__ == "__main__":
    sys.exit(0 if main() == 0 else 1)
