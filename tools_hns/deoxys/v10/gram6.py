from gram import ok
W, H = 26, 22
X0, X1, Y0, Y1 = 5, 20, 3, 17
def mk(fn):
    g = [['#'] * W for _ in range(H)]
    for y in range(Y0, Y1 + 1):
        for x in range(X0, X1 + 1): g[y][x] = '.'
    fn(g); return ok([''.join(r) for r in g])
def rect(g, x0, y0, w, h, c='#'):
    for y in range(y0, y0 + h):
        for x in range(x0, x0 + w): g[y][x] = c
