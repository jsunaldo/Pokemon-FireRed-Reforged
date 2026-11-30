"""embermask.py - derive a hollow mask from Mt Ember Exterior's grass pocket (walkability only, not tiles).
    python3 embermask.py EX0 EX1 EY0 EY1 DX DY OUT   -> mask rows starting at our row KEEP"""
import sys
sys.path.insert(0, "lint/crown_v2")
import kit
ex0, ex1, ey0, ey1, dx, dy = [int(v) for v in sys.argv[1:7]]
out = sys.argv[7]
keep = 29
W = 29
l = kit.current_layout(kit.map_json("MtEmber_Exterior")["layout"])
rows = []
for y in range(keep, ey1 - dy + 3):
    r = []
    for x in range(W):
        exx, eyy = x - dx, y + dy
        ch = "#"
        if ex0 <= exx <= ex1 and ey0 <= eyy <= ey1:
            m = l.mid(exx, eyy)
            if m in (0x91, 0x89):
                ch = "s"
            elif m == 0xD:
                ch = "g"
            elif m in (8, 9, 0x10, 0x11):
                ch = "."
        r.append(ch)
    rows.append("".join(r))
open(out, "w").write("\n".join(rows) + "\n")
print("\n".join(rows))
