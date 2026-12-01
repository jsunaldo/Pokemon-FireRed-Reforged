from gram import ok
import gram3
W, H = 24, 20
X0, X1, Y0, Y1 = 5, 18, 3, 15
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
run('ridge from W (gap g, height h)', lambda g, gap, h: rect(g, X0, 8, X1 - X0 + 1 - gap, h), (2, 3, 4), (1, 2, 3, 4))
run('ridge from E', lambda g, gap, h: rect(g, X0 + gap, 8, X1 - X0 + 1 - gap, h), (2, 3, 4), (1, 2, 3, 4))
run('ridge floating (gap each side)', lambda g, gap, h: rect(g, X0 + gap, 8, X1 - X0 + 1 - 2 * gap, h), (2, 3, 4), (1, 2, 3, 4))
run('W-tongue', lambda g, k, r: rect(g, X0, 7, k, r), (1, 2, 3, 4, 5, 6), (2, 3, 4))
run('S-tongue', lambda g, w, h: rect(g, 9, Y1 - h + 1, w, h), (2, 3, 4, 5, 6), (1, 2, 3))
run('island', lambda g, w, h: rect(g, 9, 7, w, h), (2, 3, 4, 5, 6), (2, 3, 4, 5))
