import faulthandler
faulthandler.dump_traceback_later(600, repeat=True, file=open('/private/tmp/claude-501/-Users-jsun-Library-CloudStorage-Dropbox-Claude/8057a47b-98a9-4ded-a7e7-bc7717d74870/scratchpad/qa/fh8.txt', 'w'))
from walk import *
import json
B1 = fl('FLAG_BADGE01_GET')
def warp_xy(mapname, idx):
    w = json.load(open(WT + '/data/maps/%s/map.json' % mapname))['warp_events'][idx]; return w['x'], w['y']
CHAIN = [('Route41', 0, 'WhirlIslands_1F'), ('WhirlIslands_1F', 5, 'WhirlIslands_B1F'), ('WhirlIslands_B1F', 3, 'WhirlIslands_B1F_Inner'),
         ('WhirlIslands_B1F_Inner', 3, 'WhirlIslands_B2F'), ('WhirlIslands_B2F', 0, 'WhirlIslands_B3F'), ('WhirlIslands_B3F', 1, 'WhirlIslands_Descent'),
         ('WhirlIslands_Descent', 3, 'WhirlIslands_LugiaChamber')]
jt.start(2352)
try:
    jt.boot(); jt.command(1); command(26)
    for i in range(8): setflag(B1 + i)
    setflag('FLAG_SYS_GAME_CLEAR')
    additem('ITEM_WHIRL_PADDLE'); additem('ITEM_SILVER_WING')
    # ---- Dragon's Den whirlpool: slide north across the 2x2 patch at (24..25, 21..22)
    goto('DragonsDen_Cavern', 24, 23, 'UP')
    log('Den: surfing', surfing(), pos())
    shotn('w_den_before')
    tap(UP, 0.4); tap(A, 0.4); mash_idle(40)
    p = pos(); shotn('w_den_after')
    check('dragons_den_whirlpool_crossed', p[0] == 'DragonsDen_Cavern' and p[1] == 24 and p[2] == 20, 'pos %s (start 24,23 facing up, slides 3)' % (p,))
    # ---- Route 41 -> Lugia chamber, walking, no warps
    goto('Route41', 0, 56, 'RIGHT')
    log('Route41 start surfing', surfing(), pos())
    wait_idle()
    for (mn, wi, dest) in CHAIN:
        wx, wy = warp_xy(mn, wi)
        s = S(); here = (s['x'], s['y'])
        if mapname_of(s) != mn:
            check('whirl_chain_at_' + mn, False, 'expected %s, in %s' % (mn, mapname_of(s))); break
        ok, why = walk(mn, here, (wx, wy), maxsteps=500, interact=True)
        time.sleep(1.5)
        try: wait_idle(timeout=40)
        except Exception: mash_idle(40)
        m, p = cur()
        check('whirl_walk_%s_to_%s' % (mn, dest), m == dest, '%s; now %s %s' % (why, m, p))
        if m != dest: break
    m, p = cur()
    if m == 'WhirlIslands_LugiaChamber':
        shotn('w_lugia_chamber')
        check('whirl_islands_lugia_chamber_reached_by_walking', True, 'arrived at %s' % (p,))
finally:
    jt.stop()
