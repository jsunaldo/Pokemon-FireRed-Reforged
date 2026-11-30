"""try a list of candidate edits one by one, keep each that fully succeeds."""
import sys, json, os
sys.path.insert(0, "."); sys.path.insert(0, "raikou_v4"); sys.path.insert(0, "raikou_v5")
import ev, v5, sculpt, lns
ids = ev.load(sys.argv[1]); out = sys.argv[2]
cands = json.loads(sys.argv[3])
for c in cands:
    edits = [tuple(e) for e in c]
    fixed = v5.find_fixed(ids)
    new, rows = sculpt.run(ids, edits, fixed, log=lambda *a: None, rounds=3)
    off = lns.offcells(rows, new)
    print(c, "OK" if not off else f"fail {off[:6]}")
    if not off:
        ids = new
json.dump({f"{x},{y}": v for (x, y), v in ids.items()}, open(out, "w"))
