"""check.py DESIGN : marks interior cells whose 3x3 class neighbourhood vanilla never has ('@'), and
interior 2x2 class windows vanilla never has ('!' on the window's top-left)."""
import sys
import solve as S, actx
rows = S.load(sys.argv[1]); C, dom, soft, bad = S.setup(rows)
H, W = len(C), len(C[0]); I = actx.index()
g = lambda x, y: C[y][x] if 0 <= x < W and 0 <= y < H else '~'
badw = set()
for y in range(-1, H):
    for x in range(-1, W):
        k = g(x, y) + g(x + 1, y) + g(x, y + 1) + g(x + 1, y + 1)
        if (x, y) not in soft and k not in I.cw: badw.add((x, y))
out = [list(r) for r in rows]
for (x, y) in bad: out[y][x] = '@'
for (x, y) in badw:
    if 0 <= x < W and 0 <= y < H: out[y][x] = '!'
for i, r in enumerate(out): print('%2d|%s|' % (i, ''.join(r)))
print('bad cells', len(set(bad)), 'bad windows', len(badw))
