"""reachlib.py - small editing helpers for the v3-johto-reach fixes (map.json, layouts, warp removal). Python 3.9."""
import json, re, struct, glob
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]

def mpath(name): return ROOT / "data/maps" / name / "map.json"
def load_map(name): return json.loads(mpath(name).read_text())
def save_map(name, mj): mpath(name).write_text(json.dumps(mj, indent=2) + "\n")

def layout_entry(lid):
    lj = json.loads((ROOT / "data/layouts/layouts.json").read_text())
    return [l for l in lj["layouts"] if l and l["id"] == lid][0]

def read_blocks(mapname):
    l = layout_entry(load_map(mapname)["layout"])
    n = l["width"] * l["height"]
    b = (ROOT / l["blockdata_filepath"]).read_bytes()
    return l, list(struct.unpack("<%dH" % n, b[:n * 2]))

def write_blocks(l, blocks):
    (ROOT / l["blockdata_filepath"]).write_bytes(struct.pack("<%dH" % len(blocks), *blocks))

def map_const(name): return load_map(name)["id"]

def remove_warps(mapname, idxs, force=False):
    """delete warp events `idxs` of mapname and renumber every dest_warp_id that points at this map (error if a removed one is still targeted)."""
    mj = load_map(mapname); cid = mj["id"]
    idxs = sorted(set(idxs))
    keep = [i for i in range(len(mj["warp_events"])) if i not in idxs]
    newidx = {old: new for new, old in enumerate(keep)}
    for f in glob.glob(str(ROOT / "data/maps/*/map.json")):
        nm = Path(f).parent.name
        m = json.loads(Path(f).read_text()); ch = False
        for w in m.get("warp_events", []):
            if w["dest_map"] == cid:
                old = int(str(w["dest_warp_id"]), 0)
                if old in idxs and force: continue
                if old in idxs: raise SystemExit("%s warp still targets removed %s#%d" % (nm, mapname, old))
                if old in newidx and newidx[old] != old:
                    w["dest_warp_id"] = str(newidx[old]); ch = True
        if nm == mapname:
            m["warp_events"] = [m["warp_events"][i] for i in keep]; ch = True
        if ch: Path(f).write_text(json.dumps(m, indent=2) + "\n")
    # scripts naming warp ids of this map
    pat = re.compile(r"\b%s,\s*(\d+)\b" % re.escape(cid))
    for f in list(glob.glob(str(ROOT / "data/**/*.inc"), recursive=True)) + [str(ROOT / "data/event_scripts.s")]:
        s = Path(f).read_text()
        for m_ in pat.finditer(s):
            if int(m_.group(1)) in idxs or (int(m_.group(1)) in newidx and newidx[int(m_.group(1))] != int(m_.group(1)) and int(m_.group(1)) != 255):
                raise SystemExit("script %s references %s warp %s" % (f, cid, m_.group(1)))
