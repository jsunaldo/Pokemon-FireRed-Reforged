"""Design d4: diagonal climb, cave meadow (SE, bottom) -> T1 -> T2 -> summit crag (NW, top).
Each tier link is the Route 45 corridor-end stair stamp sitting at the upper tier's bottom-right corner, with a
tall-grass run flush against the corridor's right wall (the only way vanilla opens such a corridor upward)."""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent)); sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import stamps
W, H = 44, 46
g = [["#"] * W for _ in range(H)]
FIX = {}
def span(y, x0, x1, ch="."):
    for x in range(x0, x1 + 1): g[y][x] = ch
def rows(y0, spans, ch="."):
    for i, (a, b) in enumerate(spans): span(y0 + i, a, b, ch)
def box(x0, y0, w, h, ch):
    for y in range(y0, y0 + h): span(y, x0, x0 + w - 1, ch)
def stair(X, Y, grass_above=2):
    box(X - 1, Y - 2 - grass_above, 4, grass_above, "g")
    stamps.paint(g, FIX, "r45_stair", X - 3, Y - 2)
# summit crag rows 2-10 (right edge x14 at the bottom, where its corridor drops)
rows(2, [(7, 10), (5, 12), (4, 13), (3, 14), (3, 14), (3, 14), (4, 14), (5, 14), (6, 14)])
box(4, 5, 2, 2, "#")
# tier 2 rows 14-23
rows(14, [(11, 26), (10, 26), (9, 26), (8, 26), (8, 26), (8, 26), (8, 26), (9, 26), (10, 26), (12, 26)])
box(14, 16, 4, 3, "g")
# tier 1 rows 27-35: east pocket up top, west pocket below, corridor down at the bottom-right (x27-30)
rows(27, [(23, 38), (20, 39), (17, 40), (15, 40), (14, 40), (13, 40), (13, 30), (14, 30), (16, 30)])
box(17, 30, 5, 2, "g"); box(36, 28, 3, 3, "g")
span(32, 14, 18, "L")
# tier 0 rows 40-44: cave meadow east of the stair landing; cave in its north wall
rows(40, [(27, 40), (27, 41), (27, 41), (27, 41), (28, 40)])
box(33, 42, 4, 2, "g")
g[39][37] = "D"
# tier links
stair(12, 13)     # summit -> T2 (corridor x11-14)
stair(24, 26)     # T2 -> T1 (corridor x23-26)
stair(28, 39, 3)  # T1 -> T0 (corridor x27-30)
Path(__file__).with_suffix(".txt").write_text("\n".join("".join(r) for r in g) + "\n")
Path(__file__).with_suffix(".fix.json").write_text(json.dumps({f"{x},{y}": m for (x, y), m in FIX.items()}))
print("\n".join(f"{i:2} " + "".join(r) for i, r in enumerate(g)))
