from gram import ok
def t(top_gap, bot_gap, left_gap, mw=5, mh=5):
    W, H = 30, 24
    g = [['#'] * W for _ in range(H)]
    for y in range(3, 20):
        for x in range(5, 25): g[y][x] = '.'
    y0 = 3 + top_gap; x0 = 5 + left_gap
    for y in range(y0, y0 + mh):
        for x in range(x0, x0 + mw): g[y][x] = '#'
    # bottom gap: put rock rows below
    for y in range(y0 + mh + bot_gap, 20):
        for x in range(5, 25): g[y][x] = '#'
    return ok([''.join(r) for r in g])
for tg in (1, 2, 3):
    print('top', tg, ' '.join('bot%d=%s' % (bg, 'Y' if t(tg, bg, 6) else '.') for bg in (1, 2, 3)), ' left1=', t(tg, 3, 1), ' left2=', t(tg, 3, 2))
print('mesa 4x5', t(2, 3, 6, 4, 5), '5x4', t(2, 3, 6, 5, 4), '6x6', t(2, 3, 6, 6, 6), '8x5', t(2, 3, 6, 8, 5))
