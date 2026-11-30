"""Space recolour of the General primary's two water palettes (4 = shallow, 6 = deep).

gTileset_GeneralSpace = gTileset_General with these two palettes recoloured, so open water reads as
the black of space (SpaceAsteroid, the Deoxys trip). Only the blue entries change; rock greys and
sand in palette 4 keep their colours. Both palettes map their blues identically by brightness, so
deep (276) and shallow (273) water render the same dark. The brightest foam entries become a dim
starlight grey, so shore foam reads as dust glinting at the rock's edge.

    python3 spacepal.py          # writes data/tilesets/primary/general_space/palettes/*.pal
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "data/tilesets/primary/general/palettes"
DST = ROOT / "data/tilesets/primary/general_space/palettes"


def lum(c):
    return 0.3 * c[0] + 0.59 * c[1] + 0.11 * c[2]


def is_blue(c):
    return c[2] > c[0] + 25 and c[2] >= c[1]


def space(c):
    L = lum(c)
    if L > 215:
        return (82, 82, 106)
    if L > 190:
        return (34, 34, 54)
    if L > 150:
        return (14, 14, 30)
    return (6, 6, 16)


def recolour(pal, idx):
    out = list(pal)
    if idx not in (4, 6):
        return out
    for i, c in enumerate(pal):
        if i == 0:
            continue
        if is_blue(c) or (i in (1, 8, 9) and lum(c) > 190):
            out[i] = space(c)
    return out


def load(p):
    return [tuple(int(v) for v in ln.split()) for ln in p.read_text().splitlines()[3:19]]


def main():
    DST.mkdir(parents=True, exist_ok=True)
    for i in range(16):
        pal = recolour(load(SRC / f"{i:02d}.pal"), i)
        (DST / f"{i:02d}.pal").write_text("JASC-PAL\r\n0100\r\n16\r\n" + "".join(f"{r} {g} {b}\r\n" for r, g, b in pal))


if __name__ == "__main__":
    main()
