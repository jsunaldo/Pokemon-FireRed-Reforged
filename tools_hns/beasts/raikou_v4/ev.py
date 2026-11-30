"""Evaluate a solved tiling: class map, BFS from the door (engine rules), copy6x6 hits."""
import sys, json; sys.path.insert(0, ".")
import ctxdom as C, lib
from ctxdom import kit
import numpy as np
def load(p):
    return {tuple(map(int, k.split(","))): v for k, v in json.load(open(p)).items()}
def blocks(ids, W, H):
    out = []
    for y in range(H):
        for x in range(W):
            m = ids[(x, y)]
            col, el = (0, 3) if m == 0x0A9 else C.attr_for(m)
            out.append(lib.raw(m, col, el))
    return out
def layout(ids, W, H):
    b = blocks(ids, W, H)
    return kit.Layout("X", W, H, C.PAIR[0], C.PAIR[1], b, [0x071] * 4, 2, 2)
def reach(ids, W, H, start):
    return kit.reach(layout(ids, W, H), [start], surf=False)
def copyhits(ids, W, H):
    idx = kit.originality_index()
    a = np.zeros((H, W), dtype=np.uint16)
    for (x, y), m in ids.items(): a[y, x] = m
    return [(x, y) for x, y, k in kit._windows6(a) if k in idx]
if __name__ == "__main__":
    ids = load(sys.argv[1]); W = max(x for x, y in ids) + 1; H = max(y for x, y in ids) + 1
    door = [c for c, v in ids.items() if v == 0x0A9]
    print("doors", door)
    r = reach(ids, W, H, door[0]) if door else {}
    for y in range(H):
        print(f"{y:2} " + "".join(("o" if (x, y) in r else C.cls(ids[(x, y)])) for x in range(W)))
    print("reachable", len(r), "copy6x6", copyhits(ids, W, H))
