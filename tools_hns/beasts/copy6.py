"""copy6.py MAP - classify the map's copy6x6 hits: 'straight' if the 6x6 shows at most two terrain classes split by
one straight horizontal or vertical line (a plain edge strip), else 'feature'."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent / "lint" / "crown_v2"))
import kit, numpy as np
name = sys.argv[1]
mj = kit.map_json(name); lay = kit.current_layout(mj["layout"])
a = np.array(lay.blocks, dtype=np.uint16).reshape(lay.H, lay.W) & 0x3FF
idx = kit.originality_index()
TREE = {0x12,0x13,0x14,0x15,0x1A,0x1B,0x1C,0x1D,0x22,0x23,0x24,0x25,0x18,0x19}
WATER = set(range(0x122,0x132))
def cls(v):
    if v in TREE: return "T"
    if v in WATER: return "W"
    if 0x68 <= v <= 0xBB: return "R"
    if v in (0x308,0x309,0x310,0x311): return "I"
    return "G"
hits = []
for (x, y, key) in kit.windows6(lay):
    if key in idx:
        c = [[cls(int(a[y+j, x+i])) for i in range(6)] for j in range(6)]
        rows = ["".join(r) for r in c]
        cols = ["".join(c[j][i] for j in range(6)) for i in range(6)]
        straight = (all(len(set(r)) == 1 for r in rows) or all(len(set(cc)) == 1 for cc in cols))
        hits.append((x, y, "straight" if straight else "feature", idx[key], rows))
fe = [h for h in hits if h[2] == "feature"]
print(len(hits), "hits;", len(hits) - len(fe), "straight;", len(fe), "feature")
for h in fe:
    print(h[0], h[1], h[3], "|".join(h[4]))
