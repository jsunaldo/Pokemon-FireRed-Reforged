#!/usr/bin/env python3
"""v3 Hoenn Trick House (step 1): rebuild the Trick House puzzle tileset with ALL of Emerald Legacy's 189 metatiles in their ORIGINAL order.

The interiors job had pruned the tileset to the metatiles Puzzle 1 uses (+ the stairs added by htrain/extend_tileset.py).  Puzzles 2-8 need every
door / button / arrow / ice metatile, and Puzzle 7's rotating-tile engine does arithmetic on the arrow rows (5 colours x 8 tiles starting at
Emerald 0x298), so the tileset is rebuilt unpruned: FR id = EL id + 128 (FR secondary starts at 640, EL at 512).  Puzzle 1's layout is remapped
from the old pruned ids; tileset_extras.json loses its Trick House entry.   Idempotent: re-running detects the rebuilt tileset and stops.
Run from the worktree root:  python3 -B tools_hns/htrick/tileset_step.py"""
import os, sys, json, struct
from pathlib import Path
HERE = Path(__file__).resolve().parent
WT = HERE.parent.parent
os.environ["HOENN_FR"] = str(WT)
sys.path.insert(0, str(HERE.parent)); sys.path.insert(0, str(HERE.parent / "htrain"))
import hoenn_port_tilesets as T
import hoenn_batch as B
import hoenn_interiors as I
import el

SYM = "gTileset_HoennIntTrickHousePuzzleBuilding"
DIR = WT / "data/tilesets/secondary/hoenn_int_trick_house_puzzle_building"
EXTRAS = HERE.parent / "htrain/tileset_extras.json"
SHIFT = 640 - 512


def blocks(p):
    b = Path(p).read_bytes()
    return list(struct.unpack("<%dH" % (len(b) // 2), b))


def main():
    ext = json.load(open(EXTRAS))
    if SYM not in ext:
        print("already rebuilt (no extras entry)")
        return
    prior = ext[SYM]
    L = {l["id"]: l for l in json.load(open(el.EL + "/data/layouts/layouts.json"))["layouts"]}
    p1 = L["LAYOUT_ROUTE110_TRICK_HOUSE_PUZZLE1"]
    used = {v & 0x3FF for v in blocks(el.EL + "/" + p1["blockdata_filepath"]) + blocks(el.EL + "/" + p1["border_filepath"]) if (v & 0x3FF) >= 512}
    old_keep = sorted(used)
    order = old_keep + list(prior)                      # old FR id 640+k  ->  EL id order[k]
    assert (os.path.getsize(DIR / "metatiles.bin") // 16) == len(order), "tileset is not in the expected pruned state"
    symdirs = I.em_tileset_dirs()
    kind, dname = symdirs["gTileset_TrickHousePuzzle"]
    pk, pn = symdirs["gTileset_Building"]
    ts = T.Tileset(kind, dname)
    P = T.Tileset(pk, pn)
    n = len(ts.metatiles)
    pruned = B.prune(ts, list(range(n)))
    conv = T.convert_secondary(pruned, P)
    inf = conv["info"]
    assert inf["tile_limit_ok"] and inf["metatile_limit_ok"], inf
    T.write_tileset("secondary", "int_trick_house_puzzle_building", conv, SYM)
    print("tileset rebuilt: %d metatiles, %d tiles, pals %s" % (n, inf["tiles_out"], inf["pals_used"]))
    # puzzle 1 layout: old pruned FR id -> EL id -> new FR id
    d = WT / "data/layouts/Route110_TrickHousePuzzle1"
    remap = {640 + k: el_id + SHIFT for k, el_id in enumerate(order)}
    for f in ("map.bin", "border.bin"):
        bl = blocks(d / f)
        out = [(v & 0xFC00) | remap.get(v & 0x3FF, v & 0x3FF) for v in bl]
        (d / f).write_bytes(b"".join(struct.pack("<H", v) for v in out))
    del ext[SYM]
    json.dump(ext, open(EXTRAS, "w"), indent=1)
    print("puzzle 1 layout remapped; stairs id is now", 523 + SHIFT)


main()
