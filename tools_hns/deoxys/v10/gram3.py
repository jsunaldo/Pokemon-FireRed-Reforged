from gram import ok
W, H = 24, 18
X0, X1, Y0, Y1 = 4, 19, 3, 14
def run(name, fn, A, B):
    line = name + ': '
    for a in A:
        for b in B:
            g = [['#'] * W for _ in range(H)]
            for y in range(Y0, Y1 + 1):
                for x in range(X0, X1 + 1): g[y][x] = '.'
            fn(g, a, b)
            line += '%dx%d=%s ' % (a, b, 'Y' if ok([''.join(r) for r in g]) else '.')
    print(line)
def rect(g, x0, y0, w, h):
    for y in range(y0, y0 + h):
        for x in range(x0, x0 + w): g[y][x] = '#'
run('W-tongue k(cols) x r(rows)', lambda g, k, r: rect(g, X0, 7, k, r), (1, 2, 3, 4), (1, 2, 3, 4))
run('E-tongue', lambda g, k, r: rect(g, X1 - k + 1, 7, k, r), (1, 2, 3, 4), (1, 2, 3, 4))
run('N-tongue w x depth', lambda g, w, d: rect(g, 9, Y0, w, d), (1, 2, 3, 4), (1, 2, 3, 4))
run('S-tongue w x height', lambda g, w, h: rect(g, 9, Y1 - h + 1, w, h), (1, 2, 3, 4), (1, 2, 3, 4))
run('island w x h', lambda g, w, h: rect(g, 9, 7, w, h), (1, 2, 3, 4, 5), (1, 2, 3, 4))
