#!/usr/bin/env python3
"""Port the Emerald Secret Base tilesets (primary secret_base + blue_cave secondary, pruned to the metatiles the map uses) into this
worktree and append their headers to the hoenn_int_* generated headers (idempotent; never regenerates the existing entries).

    python3 tools_hns/sbase_port.py            # writes data/tilesets/{primary,secondary}/hoenn_int_secret_base*, headers
Prints / writes the Emerald->FireRed metatile id map to tools_hns/sbase/idmap.json."""
import json, os, shutil, sys, tempfile
from pathlib import Path
WT = Path(__file__).resolve().parent.parent
os.environ["HOENN_FR"] = str(WT)
sys.path.insert(0, str(Path(__file__).resolve().parent))
import hoenn_port_tilesets as T
import hoenn_batch as B
import sbase_design as SD

EM = T.EM
PRIM_DIR, SEC_DIR = "int_secret_base", "int_secret_base_blue_cave"
PRIM_SYM, SEC_SYM = "IntSecretBase", "IntSecretBaseBlueCave"


def used_ids(d):
    s = {v for row in d["ids"] for v in row} | {0x210}      # border = 0x210 void
    return sorted(i for i in s if i >= 512)


def main():
    d = SD.design()
    used = used_ids(d)
    tmp = Path(tempfile.mkdtemp())
    p = tmp / "data/tilesets/primary/secret_base"
    shutil.copytree(EM / "data/tilesets/primary/secret_base", p)
    s = tmp / "data/tilesets/secondary/sb_blue"
    (s).mkdir(parents=True)
    src = EM / "data/tilesets/secondary/secret_base"
    shutil.copy(src / "metatiles.bin", s / "metatiles.bin")
    shutil.copy(src / "metatile_attributes.bin", s / "metatile_attributes.bin")
    shutil.copy(src / "blue_cave/tiles.png", s / "tiles.png")
    shutil.copytree(src / "blue_cave/palettes", s / "palettes")
    P = T.Tileset("primary", "secret_base", tmp)
    Sx = T.Tileset("secondary", "sb_blue", tmp)
    keep = [i - 512 for i in used]
    pruned = B.prune(Sx, keep)
    pconv = T.convert_primary(P)
    sconv = T.convert_secondary(pruned, P)
    inf = sconv["info"]
    assert inf["tile_limit_ok"] and inf["metatile_limit_ok"], inf
    T.write_tileset("primary", PRIM_DIR, pconv, PRIM_SYM)
    T.write_tileset("secondary", SEC_DIR, sconv, SEC_SYM)
    idmap = {str(i): 640 + n for n, i in enumerate(used)}
    out = Path(__file__).resolve().parent / "sbase"
    out.mkdir(exist_ok=True)
    (out / "idmap.json").write_text(json.dumps({"emerald_to_fr": idmap, "tileset_info": {k: v for k, v in inf.items() if k != "dup_tile_map"}}, indent=1, default=str))
    # headers (append once)
    gd = T.GEN_DIR
    for e in ({"kind": "primary", "dir": PRIM_DIR, "sym": PRIM_SYM}, {"kind": "secondary", "dir": SEC_DIR, "sym": SEC_SYM}):
        rel = "data/tilesets/%s/hoenn_%s" % (e["kind"], e["dir"])
        sym = e["sym"]
        g = 'const u32 gTilesetTiles_Hoenn%s[] = INCBIN_U32("%s/tiles.4bpp.lz");\nconst u16 gTilesetPalettes_Hoenn%s[][16] =\n{\n' % (sym, rel, sym)
        g += "".join('    INCBIN_U16("%s/palettes/%02d.gbapal"),\n' % (rel, i) for i in range(16)) + "};\n\n"
        m = ('const u16 gMetatiles_Hoenn%s[] = INCBIN_U16("%s/metatiles.bin");\nconst u32 gMetatileAttributes_Hoenn%s[] = INCBIN_U32("%s/metatile_attributes.bin");\n\n'
             % (sym, rel, sym, rel))
        h = ("const struct Tileset gTileset_Hoenn%s =\n{\n    .isCompressed = TRUE,\n    .isSecondary = %s,\n    .tiles = gTilesetTiles_Hoenn%s,\n"
             "    .palettes = gTilesetPalettes_Hoenn%s,\n    .metatiles = gMetatiles_Hoenn%s,\n    .metatileAttributes = gMetatileAttributes_Hoenn%s,\n"
             "    .callback = NULL,\n};\n\n" % (sym, "TRUE" if e["kind"] == "secondary" else "FALSE", sym, sym, sym, sym))
        for fn, blk, key in (("hoenn_int_graphics.h", g, "gTilesetTiles_Hoenn%s[]" % sym), ("hoenn_int_metatiles.h", m, "gMetatiles_Hoenn%s[]" % sym),
                             ("hoenn_int_headers.h", h, "gTileset_Hoenn%s =" % sym)):
            f = gd / fn
            t = f.read_text()
            if key not in t:
                f.write_text(t.rstrip("\n") + "\n\n" + blk.rstrip("\n") + "\n")
    print("used secondary ids:", len(used), "pruned metatiles", len(pruned.metatiles), "tiles", len(pruned.tiles))
    print("info:", {k: v for k, v in inf.items() if k not in ("dup_tile_map",)})


if __name__ == "__main__":
    main()
