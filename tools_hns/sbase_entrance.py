#!/usr/bin/env python3
"""entrance.png: crop of v3 Route 119 (FireRed render of the converted map) around the secret-base spot, entrance circled.
    python3 tools_hns/sbase_entrance.py OUTDIR"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, str(Path(__file__).resolve().parent))
import hoenn_render as R
EX, EY = 26, 81            # the indent metatile (0x1B0, "BlueCaveIndent") - the player stands on (26, 82) and faces north
X0, Y0, X1, Y1 = 14, 74, 38, 92
S = 3


def main():
    out = Path(sys.argv[1])
    img, errs, blocks, l, _ = R.render_fr("Route119")
    assert not errs
    from PIL import Image as I
    im = I.fromarray(img).crop((X0 * 16, Y0 * 16, X1 * 16, Y1 * 16)).resize(((X1 - X0) * 16 * S, (Y1 - Y0) * 16 * S), I.NEAREST).convert("RGBA")
    T = 16 * S
    ov = Image.new("RGBA", im.size, (0, 0, 0, 0))
    g = ImageDraw.Draw(ov)
    cx, cy = (EX - X0) * T + T // 2, (EY - Y0) * T + T // 2
    r = int(T * 1.15)
    g.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(255, 40, 40, 255), width=5)
    g.rectangle([(EX - X0) * T, (EY + 1 - Y0) * T, (EX - X0) * T + T, (EY + 1 - Y0) * T + T], outline=(255, 230, 0, 255), width=3)
    try:
        f = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 15)
    except Exception:
        f = ImageFont.load_default()
    g.text((cx + r + 8, cy - 22), "secret base entrance (26,81)", fill=(255, 255, 255, 255), font=f, stroke_width=3, stroke_fill=(0, 0, 0, 255))
    g.text((cx + r + 8, cy + 2), "stand here (26,82), face north", fill=(255, 230, 0, 255), font=f, stroke_width=3, stroke_fill=(0, 0, 0, 255))
    Image.alpha_composite(im, ov).convert("RGB").save(out / "entrance.png")
    print("ok")


if __name__ == "__main__":
    main()
