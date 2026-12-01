#!/usr/bin/env python3
"""show.py MAP [x0 y0 x1 y1] [--state] : ASCII dump of one map with reach overlay (. reached, # blocked, ~ water, W warp, o object)."""
import sys
sys.path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parent))
import region_reach as R
def main(a):
    a = list(a)
    if '--hoenn' in a:
        a.remove('--hoenn'); R.set_region('hoenn'); R.START = ('SlateportCity_Harbor', 10, 13)
    name = a[0]
    w = R.World(npcs='block', virtual=R.load_virtual(R.GROUPS == R.HOENN_GROUPS))
    res = w.run([R.START])
    m = w.by_name[name]
    x0, y0, x1, y1 = (int(v) for v in a[1:5]) if len(a) >= 5 else (0, 0, m.W - 1, m.H - 1)
    x1 = min(x1, m.W - 1); y1 = min(y1, m.H - 1)
    T = res.tiles.get(m.i, set())
    objs = {(o['x'], o['y']): o for o in m.objs}
    print('   ' + ''.join(str(x % 10) for x in range(x0, x1 + 1)))
    for y in range(y0, y1 + 1):
        row = ''
        for x in range(x0, x1 + 1):
            b = m.beh[y][x]; c = m.col[y][x]
            ch = '#' if c else ('~' if b in R.kit.MB_SURFABLE else ' ')
            if b == 0x13: ch = 'F'
            if b in R.ICE: ch = 'i'
            if (x, y) in T: ch = ',' if ch == ' ' else ('+' if ch == '~' else ch.lower() if ch == 'F' else ch)
            if (x, y) in m.warp_at: ch = 'W'
            if (x, y) in objs: ch = 'o'
            row += ch
        print('%3d' % y + row)
main(sys.argv[1:])
