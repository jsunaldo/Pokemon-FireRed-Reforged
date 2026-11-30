"""Sculpt a valid tiling: design = the tiling's own class map + rectangle edits; LNS pulls the tiling to it.
    python3 sculpt.py IN.json OUT.json "x0,y0,x1,y1,ch" ...      (ch: # . g L d)  [FIX=stampfile]
Every accepted step is a full exact tiling (every 2x2 window vanilla)."""
import sys, os, json, time; sys.path.insert(0, "."); sys.path.insert(0, "raikou_v4")
import ctxdom as C, lns, ev, rk
def run(ids, edits, fixed=None, log=print, rounds=2):
    W = max(x for x, y in ids) + 1; H = max(y for x, y in ids) + 1
    g = [[C.cls(ids[(x, y)]) for x in range(W)] for y in range(H)]
    for (x0, y0, x1, y1, ch) in edits:
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1):
                g[y][x] = ch
    rows = ["".join(r).replace("?", "#").replace("T", "#") for r in g]
    fixed = fixed or {}
    lns.FIXED.clear(); lns.FIXED.update(fixed)
    ids = lns.repair(rows, dict(ids), fixed, rounds=rounds, log=log)
    return ids, rows
if __name__ == "__main__":
    src, dst = sys.argv[1], sys.argv[2]
    edits = []
    for a in sys.argv[3:]:
        p = a.split(","); edits.append((int(p[0]), int(p[1]), int(p[2]), int(p[3]), p[4]))
    ids = ev.load(src)
    fx = {}
    if os.environ.get("FIX"):
        fx = {tuple(map(int, k.split(","))): v for k, v in json.load(open(os.environ["FIX"])).items()}
    t = time.time()
    ids, rows = run(ids, edits, fx, rounds=int(os.environ.get("ROUNDS", "2")))
    off = lns.offcells(rows, ids)
    print(f"sculpt {time.time()-t:.0f}s, unmet: {off}")
    json.dump({f"{x},{y}": v for (x, y), v in ids.items()}, open(dst, "w"))
    W = max(x for x, y in ids) + 1; H = max(y for x, y in ids) + 1
    rk.render_blocks(C.PAIR, W, H, [ids[(x, y)] for y in range(H) for x in range(W)], dst.replace(".json", ".png"), scale=1)
