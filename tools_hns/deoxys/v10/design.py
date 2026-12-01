"""design.py OUT : SpaceAsteroid v10 class map (40x40). Round lumpy silhouette + serpentine interior climb.
Classes: ' ' void, '#' rock, '.' dirt floor, '=' stairs, 'D' 2x2 grey debris (top-left cell).
Pit grammar (measured with gram*.py): ridges from the east wall >= 3 rows; ridges from the west wall >= 5 rows with
a one-cell step in the floor row above; north tongues >= 3 wide x 2 deep; east tongues >= 2x2; mesas >= 5x5;
2x2 knobs; floors may widen downward freely but narrow from the west only by one-row steps."""
import sys
W, H = 40, 42
g = [[' '] * W for _ in range(H)]
SIL = {2: (14, 24), 3: (11, 27), 4: (9, 29), 5: (7, 30), 6: (6, 31), 7: (5, 32), 8: (4, 33), 9: (4, 33), 10: (3, 34), 11: (3, 34), 12: (2, 35), 13: (2, 35), 14: (2, 35), 15: (2, 36), 16: (2, 36), 17: (2, 37), 18: (2, 37), 19: (2, 37), 20: (2, 37), 21: (2, 36), 22: (3, 36), 23: (3, 36), 24: (3, 36), 25: (3, 37), 26: (2, 37), 27: (2, 37), 28: (2, 37), 29: (2, 37), 30: (3, 36), 31: (3, 36), 32: (3, 36), 33: (3, 36), 34: (3, 35), 35: (3, 35), 36: (4, 35), 37: (4, 34), 38: (5, 33), 39: (7, 31), 40: (10, 28)}
for y, (a, b) in SIL.items():
    for x in range(a, b + 1):
        g[y][x] = '#'
def fl(x0, x1, y, c='.'):
    for x in range(x0, x1 + 1):
        g[y][x] = c
def rows(spec, c='.'):
    for y, (a, b) in spec.items():
        fl(a, b, y, c)
def rect(x0, y0, x1, y1, c):
    for y in range(y0, y1 + 1): fl(x0, x1, y, c)
# summit pit (Deoxys 13,9; meteorite 13,7); two-row face y12-13 with stairs x13-14; 3-wide corridor below
rows({5: (10, 16), 6: (10, 16), 7: (8, 18), 8: (8, 18), 9: (8, 18), 10: (8, 18), 11: (8, 18)})
rect(9, 8, 10, 9, '#'); rect(16, 8, 17, 9, '#')   # two boulders flanking Deoxys
fl(13, 14, 12, '='); fl(13, 14, 13, '=')
rect(12, 14, 14, 15, '.')
# upper terrace U (y16-18) with the alcove (Star Piece) rising from its east end
rect(6, 16, 31, 18, '.')
rect(25, 8, 28, 15, '.')
rect(29, 14, 31, 15, '.')            # the alcove's foot widens east
g[18][6] = '#'                       # step that lets the west ridge attach
# R1: ridge from the west wall y19-23, gap at the east (x29-32)
rect(6, 19, 28, 23, '#')
rect(29, 19, 32, 23, '.')
# middle terrace M (y24-26), a north tongue hanging into it, R2 from the east y27-29 with a west gap (x6-9)
rect(6, 24, 32, 26, '.')
rect(16, 24, 19, 25, '#')
rect(21, 24, 24, 25, '#')            # second tongue: M winds
# lower terrace L (y30-37): a mesa, a knob, the landing pad at the east end
rect(6, 27, 9, 29, '.')              # R2's west gap
rect(7, 30, 32, 37, '.')
rect(11, 31, 16, 35, '#')            # mesa
rect(21, 33, 22, 34, '#')            # knob
rect(30, 30, 32, 31, '#')            # east tongue over the pad
# floating rock chunks (outer-edge pieces only) and small grey debris out in the void
for (x, y, w, h) in ((3, 3, 3, 2), (35, 4, 2, 2), (35, 38, 2, 2)):
    rect(x, y, x + w - 1, y + h - 1, '#')
for (x, y) in ((7, 0), (37, 12), (0, 36), (3, 40)):
    g[y][x] = 'D'
open(sys.argv[1], 'w').write('\n'.join(''.join(r) for r in g) + '\n')
for i, r in enumerate(g): print('%2d|%s|' % (i, ''.join(r)))
