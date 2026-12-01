from gram import ok
def t(wl, nn, ee, ss):
    fw, fh = 10, 8
    W, H = wl + fw + ee + 2, nn + fh + ss + 2
    g = [[' '] * W for _ in range(H)]
    for y in range(1, H - 1):
        for x in range(1, W - 1): g[y][x] = '#'
    for y in range(1 + nn, 1 + nn + fh):
        for x in range(1 + wl, 1 + wl + fw): g[y][x] = '.'
    return ok([''.join(r) for r in g])
for side in range(4):
    line = 'WNES'[side] + ': '
    for k in (1, 2, 3, 4, 5):
        v = [5, 5, 5, 5]; v[side] = k
        line += '%d=%s ' % (k, 'Y' if t(*v) else '.')
    print(line)
