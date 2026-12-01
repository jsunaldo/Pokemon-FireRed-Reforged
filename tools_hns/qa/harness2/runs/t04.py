from common import *
from music import playing
sys_path = __import__('sys').path
import walk as WK   # loads the reach world (beh grids)
def grass(mname):
    m = WK.W.by_name[mname]
    return [(x, y) for y in range(m.H) for x in range(m.W) if m.beh[y][x] == 2 and not m.col[y][x]]
def fight_trainer(mp, pos_, face, label):
    goto(mp, pos_[0], pos_[1], face); command(3, FACE[face]); tap(A, 0.3)
    t0 = time.time(); s = S()
    while not s['battle'] and time.time() - t0 < 40:
        tap(A, 0.3); s = S()
    time.sleep(1.5); s = S()
    lv = [s['eFirst'][i] for i in range(6) if s['eSp'][i]]; sp = [s['eSp'][i] for i in range(6) if s['eSp'][i]]
    log(label, 'species', sp, 'levels', lv)
    return lv, sp
jt.start(2352)
try:
    jt.boot(); post_e4(); hoenn_badges(0)
    # (4) route trainers: level scale with Hoenn badge count
    out = {}
    for nb in (0, 3):
        hoenn_badges(nb)
        for (nm, tr, pos_, face) in (('Rick', 'Route102', (25, 16), 'UP'), ('Calvin', 'Route102', (33, 15), 'UP')):
            command(1); hoenn_badges(nb)
            lv, sp = fight_trainer(tr, pos_, face, '%s@%dbadges' % (nm, nb))
            out[(nm, nb)] = lv
            if nb == 0 and nm == 'Rick': shotn('t04_a_rick_battle')
            finish_battle()
            wait_idle()
    # forget trainers is not needed (different badge count -> trainers already defeated for second pass?)  fall back
    log('OUT', out)
finally:
    jt.stop()
