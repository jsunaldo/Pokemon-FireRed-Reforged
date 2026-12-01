"""design8.py - SpaceAsteroid v8 (regolith; rock-world class grid). Summit behind a two-row cliff, stairs into a
walled 3-wide gate corridor (Sevault Canyon's stair grammar), crater below. 'F' = rock never softened."""
import sys, os
E=lambda k,d:int(os.environ.get(k,d))
W, H = 34, 34
g = [["#"] * W for _ in range(H)]
def fill(x0, y0, x1, y1, c):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            g[y][x] = c
SX=E('SX',16)
fill(E("SL",11), 4, E("SR",22), 9, ",")                          # summit
fill(E("SL",11)-1, 10, E("SR",22)+1, 11, "F")                        # summit two-row face
fill(SX, 10, SX+1, 11, "=")                      # stairs
CL=E('CL',2)
fill(SX-1, 12, SX+1, 11+CL, ",")                 # gate corridor (3 wide)
fill(SX-2, 12, SX-2, 11+CL, "F"); fill(SX+2, 12, SX+2, 11+CL, "F")
CY=12+CL
fill(5, CY, 28, E("CB",30), ",")                         # crater
R1Y=E('R1Y',CY+5); R2Y=E('R2Y',CY+10); RH=E('RH',3)
if E('R1',1): fill(5, R1Y, E('R1X',22), R1Y+RH-1, "#")     # ridge from the west wall, gap at the east
if E('R2',1): fill(E('R2X',11), R2Y, 28, R2Y+RH-1, "#")     # ridge from the east wall, gap at the west
if E('AL',1): fill(E('AX',24), 7, E('AX',24)+3, CY-1, ",")
open(sys.argv[1], "w").write("\n".join("".join(r) for r in g) + "\n")
