#!/usr/bin/env python3
"""Append Emerald metatiles that scripts toggle (gym barriers, doors, switches) to an already-pruned Hoenn interior tileset.

The interiors job pruned every secondary tileset to the metatiles its layouts use, so a puzzle's "other" state is missing.
This re-prunes the SAME way (hoenn_batch.prune + hoenn_port_tilesets.convert_secondary) with keep = old keep + extras
(appended, so every existing FR metatile id stays put; layouts are untouched).  The extra ids are recorded in
tools_hns/htrain/tileset_extras.json (source of truth, in order) so a re-run is deterministic.

  python3 -B tools_hns/htrain/extend_tileset.py MapName METATILE_LABEL [METATILE_LABEL ...]
Prints EL id -> FR id for every requested label."""
import os, sys, json, re, struct
from pathlib import Path
HERE = Path(__file__).resolve().parent
WT = HERE.parent.parent
os.environ["HOENN_FR"] = str(WT)
sys.path.insert(0, str(HERE.parent)); sys.path.insert(0, str(HERE))
import hoenn_port_tilesets as T
import hoenn_batch as B
import hoenn_interiors as I
import hoenn_int_render as IR
import el

EXTRAS = HERE / "tileset_extras.json"

def layouts(repo):
    return {l["id"]: l for l in json.load(open("%s/data/layouts/layouts.json" % repo))["layouts"] if l.get("id")}

def sec_used(repo, l):
    blk = struct.unpack("<%dH" % (os.path.getsize("%s/%s" % (repo, l["blockdata_filepath"])) // 2), open("%s/%s" % (repo, l["blockdata_filepath"]), "rb").read())
    brd = struct.unpack("<%dH" % (os.path.getsize("%s/%s" % (repo, l["border_filepath"])) // 2), open("%s/%s" % (repo, l["border_filepath"]), "rb").read())
    return {v & 0x3FF for v in list(blk) + list(brd) if (v & 0x3FF) >= 512}

def extend(frmap, labels):
    ext = json.load(open(EXTRAS)) if EXTRAS.exists() else {}
    fr_l = layouts(str(WT)); el_l = layouts(el.EL)
    mapj = json.load(open("%s/data/maps/%s/map.json" % (WT, frmap)))
    lid = mapj["layout"]
    ssym = fr_l[lid]["secondary_tileset"]; psym_fr = fr_l[lid]["primary_tileset"]
    elmapj = json.load(open("%s/data/maps/%s/map.json" % (el.EL, el.elmap(frmap))))
    el_sec, el_prim = el_l[elmapj["layout"]]["secondary_tileset"], el_l[elmapj["layout"]]["primary_tileset"]
    # every layout that shares this FR secondary tileset contributes to its keep set
    union = set()
    for fid, l in fr_l.items():
        if l["secondary_tileset"] == ssym and fid in el_l:
            union |= sec_used(el.EL, el_l[fid])
    old_keep = sorted(i - 512 for i in union) or [0]
    prior = list(ext.get(ssym, []))   # a copy: the loop below appends to ext[ssym] and the rebuild test compares lengths
    paths = IR.fr_tileset_paths(ssym)
    mdir = paths[2]
    nm_old = os.path.getsize(paths[2] / "metatiles.bin") // 16
    assert nm_old == len(old_keep) + len(prior), (ssym, nm_old, len(old_keep), len(prior))
    consts = el.el_metatile_consts()
    want = []
    for lab in labels:
        eid = consts[lab] if lab in consts else int(lab, 0)
        want.append((lab, eid))
    keep_ids = {k + 512 for k in old_keep} | set(prior)
    for lab, eid in want:
        if eid not in keep_ids and eid not in ext.setdefault(ssym, []):
            ext[ssym].append(eid)
    prior_now = ext.get(ssym, [])
    if len(prior_now) != len(prior):
        symdirs = I.em_tileset_dirs()
        kind, dname = symdirs[el_sec]
        pk, pn = symdirs[el_prim]
        ts = T.Tileset(kind, dname); P = T.Tileset(pk, pn)
        keep = old_keep + [e - 512 for e in prior_now]
        pruned = B.prune(ts, keep)
        conv = T.convert_secondary(pruned, P)
        inf = conv["info"]
        assert inf["tile_limit_ok"] and inf["metatile_limit_ok"], inf
        dirname = mdir.name[len("hoenn_"):]
        T.write_tileset("secondary", dirname, conv, ssym)
        json.dump(ext, open(EXTRAS, "w"), indent=1)
        print("extended", ssym, "metatiles", nm_old, "->", len(keep), "tiles", inf["tiles_out"], "pals", inf["pals_used"], "merge", bool(inf["merge"]))
    order = {e: 640 + len(old_keep) + j for j, e in enumerate(ext.get(ssym, []))}
    old_id = {k + 512: 640 + i for i, k in enumerate(old_keep)}
    res = {}
    for lab, eid in want:
        res[lab] = old_id.get(eid, order.get(eid))
    return res

if __name__ == "__main__":
    print(json.dumps(extend(sys.argv[1], sys.argv[2:]), indent=1))
