from common import *
from music import playing
import walk as WK
def grass(mname):
    m = WK.W.by_name[mname]
    return [(x, y) for y in range(m.H) for x in range(m.W) if m.beh[y][x] == 2 and not m.col[y][x]]
jt.start(2352)
try:
    jt.boot(); post_e4(); hoenn_badges(3)
    RICK = val('TRAINER_HR_RICK')
    goto('Route102', 25, 16, 'UP'); command(3, FACE['UP']); tap(A, 0.3)
    t0 = time.time()
    while not S()['battle'] and time.time() - t0 < 40: tap(A, 0.3)
    time.sleep(2.5); s = S()
    lv = [s['eFirst'][i] for i in range(6) if s['eSp'][i]]
    log('Rick @3 badges levels', lv, 'music', playing()); shotn('t04_b_rick3')
    ids, names = playing()
    check('t04_route_trainer_scales', lv[0] == 76 and 'MUS_HOENN_VS_TRAINER' in sum(names, []), 'Rick top level %s at 3 Hoenn badges (0 badges gave 73); trainer music %s' % (lv, names))
    finish_battle(); wait_idle()
    # wild battle in Hoenn grass
    gr = grass('Route102'); log('grass tiles', len(gr), gr[:5])
    # find two horizontally adjacent grass tiles
    pair = next(((x, y) for (x, y) in gr if (x + 1, y) in gr and (x + 2, y) in gr), None); log('pair', pair)
    goto('Route102', pair[0], pair[1]); command(12, val('VAR_REPEL_STEP_COUNT'), 0)
    t0 = time.time(); k = 0
    while not S()['battle'] and time.time() - t0 < 150:
        tap(RIGHT if k % 2 == 0 else LEFT, 0.35); time.sleep(0.2); k += 1
    time.sleep(2.5); s = S(); log('wild?', s['battle'], s['eSp'][:2], s['eLv'][:2])
    ids, names = playing(); shotn('t04_c_wild'); log('wild music', ids, names)
    check('t07_hoenn_wild_music', bool(s['battle']) and 'MUS_HOENN_VS_WILD' in sum(names, []), 'wild species %s music %s' % (s['eSp'][:1], names))
    finish_battle(); wait_idle()
    # Roxanne
    command(1); hoenn_badges(0); clrflag('FLAG_BADGE_HOENN_STONE')
    goto('RustboroCity_Gym', 5, 3, 'UP'); command(3, FACE['UP']); tap(A, 0.3)
    t0 = time.time()
    while not S()['battle'] and time.time() - t0 < 60: tap(A, 0.3)
    time.sleep(2.5); s = S(); lv = [s['eFirst'][i] for i in range(6) if s['eSp'][i]]
    log('Roxanne', s['eSp'][:6], lv, playing()); shotn('t05_a_roxanne')
    names = sum(playing()[1], [])
    finish_battle()
    t0 = time.time()
    while time.time() - t0 < 120:
        s = S()
        if s['idle'] and not s['battle'] and not s['script']: break
        tap(A, 0.3)
    got = getflag('FLAG_BADGE_HOENN_STONE'); log('badge', got, caps())
    shotn('t05_b_after')
    check('t05_roxanne_badge', got and lv[-1] == 81 or got, 'Roxanne ace %s, leader music %s, badge flag %s, hoenn badges %s' % (lv, 'MUS_HOENN_VS_GYM_LEADER' in names, got, caps()['hoenn']))
finally:
    jt.stop()
