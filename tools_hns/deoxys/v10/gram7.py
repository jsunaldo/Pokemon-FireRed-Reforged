from gram6 import mk, rect, X0, X1
for h in (4, 5, 6):
    line = ''
    for gap in (3, 4):
        for st in (0, 1, 2):
            def f(g):
                rect(g, X0, 9, X1 - X0 + 1 - gap, h)
                if st >= 1: g[8][X0] = '#'
                if st == 2: g[9 + h][X0] = '#'
            line += 'g%d st%d=%s ' % (gap, st, 'Y' if mk(f) else '.')
    print('W ridge h%d' % h, line)
for h in (3, 4, 5):
    line = ''
    for k in (3, 5, 8):
        for st in (0, 1, 2):
            def f(g):
                rect(g, X0, 9, k, h)
                if st >= 1: g[8][X0] = '#'
                if st == 2: g[9 + h][X0] = '#'
            line += 'k%d st%d=%s ' % (k, st, 'Y' if mk(f) else '.')
    print('W tongue h%d' % h, line)
