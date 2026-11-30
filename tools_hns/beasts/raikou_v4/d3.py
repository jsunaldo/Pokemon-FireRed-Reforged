"""Design d3: d2's climb, with the three tier links as exact Route 45 corridor-end stair stamps."""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent)); sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import stamps
W, H = 36, 50
g = [["#"] * W for _ in range(H)]
FIX = {}
def span(y, x0, x1, ch="."):
    for x in range(x0, x1 + 1): g[y][x] = ch
def rows(y0, spans, ch="."):
    for i, (a, b) in enumerate(spans): span(y0 + i, a, b, ch)
def box(x0, y0, w, h, ch):
    for y in range(y0, y0 + h): span(y, x0, x0 + w - 1, ch)
def stair(X, Y, corr=2, lowr=None):
    """stairs at (X,Y),(X+1,Y); grass corridor X-1..X+2 above for `corr` rows beyond the stamp; lower row Y+1."""
    box(X - 1, Y - 2 - corr, 4, corr, "g")
    stamps.paint(g, FIX, "r45_stair", X - 3, Y - 2)
    if lowr: span(Y + 1, X + 3, lowr, ".")
# summit crag (rows 2-7)
rows(2, [(15, 18), (13, 20), (11, 22), (10, 23), (10, 24), (11, 23)])
box(12, 4, 2, 2, "#"); box(21, 4, 2, 2, "#")
# tier 2 (rows 12-20)
rows(12, [(13, 24), (12, 25), (11, 26), (10, 27), (10, 28), (11, 28), (12, 28), (13, 28), (14, 28)])
box(19, 14, 3, 2, "g"); box(15, 17, 2, 2, "#"); box(12, 15, 2, 3, "d"); box(22, 12, 2, 3, "d")
# tier 1 (rows 25-34)
rows(25, [(23, 30), (11, 30), (9, 30), (8, 31), (8, 31), (9, 31), (10, 31), (10, 32), (9, 32), (9, 31)])
box(12, 27, 5, 2, "g"); box(25, 28, 4, 2, ",")
span(31, 10, 13, "L"); span(31, 15, 28, "L")
# tier 0 (rows 39-42), cave hill (43-45), apron (46-47), west passage
rows(39, [(9, 29), (9, 29), (9, 29), (9, 29)])
box(16, 40, 4, 2, "g"); box(24, 40, 2, 2, "#")
box(9, 43, 3, 3, ".")
box(9, 46, 21, 2, ",")
g[45][19] = "D"
# tier links (drawn last)
stair(15, 10, corr=1, lowr=25)     # summit -> T2: corridor x14-17 rows 7-9, stairs row 10
stair(25, 23, corr=1, lowr=30)     # T2 -> T1: corridor x24-27 rows 20-22, stairs row 23
stair(10, 37, corr=1, lowr=29)     # T1 -> T0: corridor x9-12 rows 34-36, stairs row 37
out = Path(__file__).with_suffix(".txt")
out.write_text("\n".join("".join(r) for r in g) + "\n")
Path(__file__).with_suffix(".fix.json").write_text(json.dumps({f"{x},{y}": m for (x, y), m in FIX.items()}))
print("\n".join(f"{i:2} " + "".join(r) for i, r in enumerate(g)))
