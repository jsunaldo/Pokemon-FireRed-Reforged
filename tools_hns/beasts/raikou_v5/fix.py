"""Region re-solve: force class edits inside a rectangle and re-pick ids in the rectangle + a class-preserving ring.
Exact 2x2 windows kept. Deep rock prefers plain 071; other cells prefer their current id.
    python3 raikou_v5/fix.py IN.json OUT.json "x0,y0,x1,y1" [ring] [x,y,ch ...]
"""
import sys, json
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent)); sys.path.insert(0, str(HERE.parent / "raikou_v4")); sys.path.insert(0, str(HERE))
import ev, ctxdom as C, csolve, tilesolve as T, lns, v5
P = T.Pair(C.PAIR)
CLS = dict(lns.CLS)


def resolve(ids, box, edits=None, ring=2, nodes=3000, keepcls=True):
    W = max(x for x, y in ids) + 1; H = max(y for x, y in ids) + 1
    x0, y0, x1, y1 = box
    cls = {c: (C.cls(v) if v not in C.GREEN else ".") for c, v in ids.items()}
    for c, ch in (edits or {}).items():
        cls[c] = ch
    fixed = v5.find_fixed(ids)
    def deep(x, y):
        return all(cls.get((x + a, y + b), "#") == "#" for a in (-1, 0, 1) for b in (-1, 0, 1))
    dom = {}
    for (x, y), v in ids.items():
        inside = x0 <= x <= x1 and y0 <= y <= y1
        near = x0 - ring <= x <= x1 + ring and y0 - ring <= y <= y1 + ring
        if (x, y) in fixed:
            dom[(x, y)] = {fixed[(x, y)]}
        elif inside:
            dom[(x, y)] = set(CLS[cls[(x, y)]])
        elif near:
            k = cls[(x, y)]
            dom[(x, y)] = set(CLS[k]) if keepcls else set(CLS[k]) | {v}
        else:
            dom[(x, y)] = {v}
    def wt(x, y, v):
        if cls[(x, y)] == "#" and deep(x, y):
            return 100 if v == 0x071 else 0
        s = 10 if v == ids[(x, y)] else 0
        if cls[(x, y)] in ".s" and v in C.SAND:
            s += 3
        return s
    return csolve.solve(P, W, H, dom, (0x71,) * 4, max_nodes=nodes, weight=wt, log=lambda *a: None)


if __name__ == "__main__":
    ids = ev.load(sys.argv[1])
    box = tuple(map(int, sys.argv[3].split(",")))
    ring = int(sys.argv[4]) if len(sys.argv) > 4 else 2
    edits = {}
    for a in sys.argv[5:]:
        x, y, ch = a.split(","); edits[(int(x), int(y))] = ch
    try:
        new = resolve(ids, box, edits, ring)
    except csolve.Unsat as e:
        print("UNSAT", e); sys.exit(1)
    json.dump({f"{x},{y}": v for (x, y), v in new.items()}, open(sys.argv[2], "w"))
    print("ok")
