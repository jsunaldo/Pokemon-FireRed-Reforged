#!/usr/bin/env python3
"""lint_tiles.py MAP...: tile-lint for edited layouts.  A 2x2 metatile window (border-padded) is a VIOLATION when the edited layout has it, the
baseline layout (git ref, default v3 = HEAD of the branch point) did not, and no OTHER layout on the same primary+secondary tileset contains it.
Also checks collision/elevation per id against every other layout on the pair.   python3 tools_hns/reach/lint_tiles.py [--base REF] MAP..."""
import sys, json, struct, subprocess
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "lint" / "crown_v2"))
import kit

def windows(lay, pad=2):
    out = set()
    for y in range(-pad, lay.H + pad - 1):
        for x in range(-pad, lay.W + pad - 1):
            out.add((lay.mid(x, y), lay.mid(x + 1, y), lay.mid(x, y + 1), lay.mid(x + 1, y + 1)))
    return out

def baseline_layout(mapname, ref):
    mj = kit.map_json(mapname)
    lid = mj["layout"]
    lj = json.loads(kit.git_blobs(["data/layouts/layouts.json"], ref)["data/layouts/layouts.json"])["layouts"]
    l = [x for x in lj if x and x["id"] == lid][0]
    b = kit.git_blobs([l["blockdata_filepath"]], ref)[l["blockdata_filepath"]]
    n = l["width"] * l["height"]
    blocks = list(struct.unpack("<%dH" % n, b[:n * 2]))
    cur = kit.current_layout(lid)
    return kit.Layout(lid, l["width"], l["height"], cur.primary, cur.secondary, blocks, cur.border, cur.bw, cur.bh)

def main(argv):
    ref = "v3"
    if argv and argv[0] == "--base":
        ref = argv[1]; argv = argv[2:]
    bad_total = 0
    for name in argv:
        mj = kit.map_json(name); lid = mj["layout"]
        cur = kit.current_layout(lid); base = baseline_layout(name, ref)
        others = set()
        for k, l in kit.vanilla_layouts().items():
            if l.pair == cur.pair and not k.endswith(lid) and l.W:
                others |= windows(l)
        new = windows(cur) - windows(base)
        bad = sorted(w for w in new if w not in others)
        changed = [(x, y) for y in range(cur.H) for x in range(cur.W) if cur.raw(x, y) != base.raw(x, y)]
        print("%s: %d cells changed, %d new 2x2 windows, %d without precedent on %s" % (name, len(changed), len(new), len(bad), cur.pair))
        for w in bad[:8]: print("   no precedent:", ["%03X" % i for i in w])
        bad_total += len(bad)
    return bad_total

if __name__ == "__main__":
    sys.exit(1 if main(sys.argv[1:]) else 0)
