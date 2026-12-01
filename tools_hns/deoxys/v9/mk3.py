"""mk3.py OUT : SpaceAsteroid v9 design (hand-drawn spans). Regolith shelf (Tanoby sand) around a rock massif
(Tanoby slopes), a dirt climb inside it (Sevault grammar), drifting rocks in space."""
import sys
W = H = 38
g = [[' '] * W for _ in range(H)]
MASSIF = {4: (13, 23), 5: (11, 25), 6: (10, 26), 7: (9, 27), 8: (8, 28), 9: (7, 29), 10: (6, 30), 11: (5, 30),
          12: (5, 31), 13: (4, 31), 14: (4, 32), 15: (4, 32), 16: (4, 32), 17: (3, 32), 18: (3, 32), 19: (3, 32),
          20: (4, 32), 21: (4, 32), 22: (4, 32), 23: (4, 32), 24: (5, 31), 25: (5, 31), 26: (6, 30), 27: (7, 29),
          28: (17, 29), 29: (17, 28), 30: (18, 26)}
EXTRA = {31: (7, 31), 32: (8, 30), 33: (10, 28), 34: (13, 25)}     # the south landing shelf
for y, (a, b) in MASSIF.items():
    for x in range(a, b + 1): g[y][x] = '#'
rock = {(x, y) for y in range(H) for x in range(W) if g[y][x] == '#'}
for (x, y) in rock:
    for dx in (-2, -1, 0, 1, 2):
        for dy in (-2, -1, 0, 1, 2):
            if abs(dx) + abs(dy) <= 3 and 0 <= x + dx < W and 0 <= y + dy < H and g[y + dy][x + dx] == ' ':
                g[y + dy][x + dx] = 's'
for y, (a, b) in EXTRA.items():
    for x in range(a, b + 1):
        if g[y][x] == ' ': g[y][x] = 's'
def fl(y, a, b, c='.'):
    for x in range(a, b + 1): g[y][x] = c
ROOMS = [
    (6, 15, 20), (7, 14, 21), (8, 13, 22), (9, 13, 22), (10, 14, 21),          # summit
    (15, 10, 21), (16, 9, 27), (17, 9, 28),                                     # upper terrace
    (12, 23, 25), (13, 23, 25), (14, 23, 25),                                   # star-piece alcove
    (21, 7, 15), (22, 7, 26), (23, 7, 26), (24, 9, 13), (25, 10, 12),          # lower canyon
]
for (y, a, b) in ROOMS: fl(y, a, b)
fl(11, 17, 18, '='); fl(12, 17, 18, '=')          # summit two-row face + stairs
fl(13, 16, 18); fl(14, 16, 18)                    # gate corridor
fl(18, 24, 25, '='); fl(19, 24, 25, '=')          # mid stairs
fl(20, 23, 25); fl(21, 23, 25)                    # corridor below them (joins the canyon at y22)
fl(26, 10, 12, '='); fl(27, 10, 12, '=')          # shelf stairs into the massif
open(sys.argv[1], 'w').write('\n'.join(''.join(r) for r in g) + '\n')
for y, r in enumerate(g): print('%2d|' % y + ''.join(r) + '|')
