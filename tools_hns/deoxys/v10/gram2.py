import gram
from gram import ok
def box(spec, W=20, H=14):
    g = [['#'] * W for _ in range(H)]
    for y, (a, b) in spec.items():
        for x in range(a, b + 1): g[y][x] = '.'
    return [''.join(r) for r in g]
X0, X1, Y0, Y1 = 5, 14, 3, 10
for corner in ('NW', 'NE', 'SW', 'SE'):
    line = corner + ': '
    for r in (1, 2, 3):
        for k in (1, 2, 3, 4):
            sp = {y: (X0, X1) for y in range(Y0, Y1 + 1)}
            ys = range(Y0, Y0 + r) if corner[0] == 'N' else range(Y1 - r + 1, Y1 + 1)
            for y in ys:
                a, b = sp[y]
                sp[y] = (a + k, b) if corner[1] == 'W' else (a, b - k)
            line += 'r%dk%d=%s ' % (r, k, 'Y' if ok(box(sp)) else '.')
    print(line)
