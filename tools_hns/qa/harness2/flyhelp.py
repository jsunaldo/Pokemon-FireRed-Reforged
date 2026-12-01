import subprocess, re, struct
from qa import *
WT = '/Users/jsun/Library/CloudStorage/Dropbox/Claude/FireRed Legacy/wt-qa2'
NM = subprocess.run(['arm-none-eabi-nm', jt.CL + '/pokefirered_modern.elf'], capture_output=True, text=True).stdout
SMC = int(re.search(r'^([0-9a-f]+) b sMapCursor$', NM, re.M).group(1), 16)
def layout(fname, arr):
    t = open(WT + '/src/data/region_map/' + fname).read()
    i = t.index('[LAYER_MAP] ='); j = t.index('[LAYER_DUNGEON]', i)
    rows = re.findall(r'\{((?:MAPSEC_\w+(?:, )?)+)\}', t[i:j])
    return [[c.strip() for c in r.split(',')] for r in rows]
LAY = {'JOHTO': layout('region_map_layout_johto.h', 'x'), 'HOENN': layout('region_map_layout_hoenn.h', 'x')}
def target_tile(page, sec):
    for y, row in enumerate(LAY[page]):
        for x, c in enumerate(row):
            if c == sec: return (x, y)
def cursor():
    p = u(peek(SMC, 4), 0, 4)
    b = peek(p, 24); return struct.unpack_from('<hh', b, 0), u(b, 20, 2)
def cursor_to(page, sec, maxk=80):
    tx, ty = target_tile(page, sec)
    for k in range(maxk):
        (x, y), ms = cursor()
        if (x, y) == (tx, ty): return True, (x, y), ms
        key = RIGHT if x < tx else LEFT if x > tx else DOWN if y < ty else UP
        tap(key, 0.28)
    (x, y), ms = cursor(); return (x, y) == (tx, ty), (x, y), ms
def fly(page, sec, rpresses, expect_map, name, frm=('PalletTown', 6, 9)):
    goto(*frm)
    command(11); time.sleep(4.5)
    for _ in range(rpresses): tap(R, 0.6); time.sleep(2.2)
    shotn('f_%s_page' % name)
    ok, xy, ms = cursor_to(page, sec)
    time.sleep(0.6); shotn('f_%s_cursor' % name)
    log('cursor at', xy, 'mapsec', ms, 'target', sec, ok)
    tap(A, 0.5); time.sleep(6.0)
    s = wait_idle(timeout=90)
    m = mapname(s['group'], s['num'])
    shotn('f_%s_arrived' % name)
    check('fly_to_%s' % name, ok and m == expect_map, 'cursor %s on %s; arrived %s at (%d,%d)' % (xy, ms, m, s['x'], s['y']))
    return s
