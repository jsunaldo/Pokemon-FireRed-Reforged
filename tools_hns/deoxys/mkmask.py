"""mkmask.py - draws the SpaceAsteroid class mask (asteroid_mask.txt) from a few shapes.
All walkable ground is Sevault Canyon dirt; the silhouette follows Birth Island's grammar
(flat top, 45-degree roof, vertical flanks, flat cliff base dropping into the void)."""
import os
W, H = 34, 33
g = [["~"] * W for _ in range(H)]
E = lambda k, d: int(os.environ.get(k, d))  # noqa: E731


def fill(x0, y0, x1, y1, c):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            g[y][x] = c


TOP, L0, R0 = 3, 13, 20
for y in range(TOP, 30):
    fill(max(3, L0 - (y - TOP)), y, min(30, R0 + (y - TOP)), y, "#")
ML, MR = E("ML", 2), E("MR", 2)
F = os.environ.get("FEAT", "spmlc")
for y in (range(6, 13) if "s" in F else ()):                       # summit plateau
    fill(max(5, L0 - (y - TOP) + ML), y, min(28, R0 + (y - TOP) - MR), y, ".")
for (sx, sy) in (((12, 8), (20, 8)) if "p" in F else ()):          # pillars flanking Deoxys
    fill(sx, sy, sx + 1, sy + 2, "#")
SX, SW = E("SX", 15), E("SW", 2)
if "s" in F and "m" in F:
    fill(SX, 13, SX + SW - 1, 14, "=")           # upper band rows 13-14
if "m" in F:
  fill(5, 15, 27, 22, ".")                     # middle level rows 15-22
  fill(4, 18, 10, 19, "#")                     # west spur
  fill(11, 17, 18, 20, "#")                    # central mesa
  fill(21, 21, 24, 22, "#")                    # rock above the capsule dock
  for (sx, sy) in ((21, 16), (24, 18)):        # spires on the east climb
    fill(sx, sy, sx + 1, sy + 2, "#")
LX = E("LX", 6)
if "m" in F and "l" in F:
    fill(LX, 23, LX + 1, 24, "=")                # lower band rows 23-24
if "l" in F:
    fill(5, 25, 25, 27, ".")                     # landing rows 25-27
if "l" in F and "c" in F:
    fill(22, 24, 22, 24, ".")                    # capsule dock notch
open("asteroid_mask.txt", "w").write("\n".join("".join(r).replace("~", " ") for r in g) + "\n")
