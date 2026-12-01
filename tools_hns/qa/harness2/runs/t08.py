from common import *
from flyhelp import *
import shutil
VJ, VH = fl('VAR_UI_JOHTO_FLY'), fl('VAR_UI_HOENN_FLY')
jt.start(2352)
try:
    jt.boot(); post_e4(); setvar(VJ, 0); setvar(VH, 0)
    goto('LittlerootTown', 5, 9); goto('LilycoveCity', 24, 15); goto('GoldenrodCity', 16, 14)
    # (7b) fly to a visited Hoenn town from inside Hoenn (Slateport)
    s = fly('HOENN', 'MAPSEC_LILYCOVE_CITY', 0, 'LilycoveCity', 'lilycove', frm=('SlateportCity', 28, 13))
    check('t07_fly_hoenn_town', pos()[0] == 'LilycoveCity', str(pos()))
    # (8) save in Hoenn
    goto('SlateportCity_Harbor', 10, 13)
    command(9); time.sleep(2); ok = S()['res'][0]; time.sleep(3)
    shutil.copy(H + '/test_2352.sav', H + '/t08_saved.sav')
    check('t08_save_in_hoenn', ok == 1, 'TrySavingData=%d' % ok)
finally:
    jt.stop()
time.sleep(2)
shutil.copy(H + '/t08_saved.sav', H + '/test_2352.sav')
jt.start(2352, keep_sav=True)
try:
    s = jt.boot(); m = mapname(s['group'], s['num'])
    check('t08_reload_in_hoenn', m == 'SlateportCity_Harbor', '%s (%d,%d); tickets %d/%d; badges %s' % (m, s['x'], s['y'], count('ITEM_HOENN_TICKET'), count('ITEM_JOHTO_TICKET'), caps()))
    # ship back to Vermilion via the real harbor sailor
    goto('SlateportCity_Harbor', 10, 13, 'UP'); command(3, FACE['UP']); tap(A, 0.4)
    for k in range(12):
        time.sleep(0.8); shotn('t08_ship%d' % k) if k in (1,) else None
        tap(A, 0.4)
        if mapname(S()['group'], S()['num']) != 'SlateportCity_Harbor': break
    t0 = time.time()
    while time.time() - t0 < 90:
        s = S(); m = mapname(s['group'], s['num'])
        if m == 'VermilionCity' and s['idle']: break
        time.sleep(1); tap(A, 0.3)
    wait_idle(); shotn('t08_vermilion'); log(pos())
    check('t08_ship_back_vermilion', pos()[0] == 'VermilionCity', str(pos()))
    # Fly to a Johto town (Goldenrod visited earlier, bit persisted by the save)
    s = fly('JOHTO', 'MAPSEC_GOLDENROD_CITY', 1, 'GoldenrodCity', 'goldenrod', frm=('VermilionCity', 23, 34))
    check('t08_fly_johto_after_reload', pos()[0] == 'GoldenrodCity', str(pos()))
finally:
    jt.stop()
