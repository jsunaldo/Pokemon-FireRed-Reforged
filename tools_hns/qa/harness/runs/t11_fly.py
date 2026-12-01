import subprocess, re, struct
from qa import *
WT = '/Users/jsun/Library/CloudStorage/Dropbox/Claude/FireRed Legacy/wt-qa'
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
def fly(page, sec, rpresses, expect_map, name):
    goto('PalletTown', 6, 9)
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
jt.start(2352)
try:
    jt.boot(); jt.command(1)
    setflag('FLAG_SYS_GAME_CLEAR'); setflag('FLAG_GOT_JOHTO_TICKET'); setflag('FLAG_GOT_HOENN_TICKET')
    VJ, VH = fl('VAR_UI_JOHTO_FLY'), fl('VAR_UI_HOENN_FLY')
    setvar(VJ, 0); setvar(VH, 0)
    # visit by loading the towns' maps (RegionMap_NoteVisit on map load)
    goto('GoldenrodCity', 16, 14); goto('EcruteakCity', 18, 28)
    goto('LittlerootTown', 5, 9); goto('LilycoveCity', 24, 15); goto('MossdeepCity', 28, 17)
    log('visit bits johto %x hoenn %x' % (getvar(VJ), getvar(VH)))
    check('fly_visit_bits_set_by_loading_maps', (getvar(VJ) >> 4) & 1 and (getvar(VJ) >> 5) & 1 and getvar(VH) & 1 and (getvar(VH) >> 12) & 1 and (getvar(VH) >> 13) & 1,
          'johto %x (Goldenrod bit4, Ecruteak bit5) hoenn %x (Littleroot bit0, Lilycove bit12, Mossdeep bit13)' % (getvar(VJ), getvar(VH)))
    fly('JOHTO', 'MAPSEC_GOLDENROD_CITY', 1, 'GoldenrodCity', 'goldenrod')
    fly('JOHTO', 'MAPSEC_ECRUTEAK_CITY', 1, 'EcruteakCity', 'ecruteak')
    fly('HOENN', 'MAPSEC_LITTLEROOT_TOWN', 2, 'LittlerootTown', 'littleroot')
    fly('HOENN', 'MAPSEC_LILYCOVE_CITY', 2, 'LilycoveCity', 'lilycove')
    fly('HOENN', 'MAPSEC_MOSSDEEP_CITY', 2, 'MossdeepCity', 'mossdeep')
finally:
    jt.stop()
