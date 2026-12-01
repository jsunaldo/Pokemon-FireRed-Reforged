from qa import *
B1, JF, HARD = fl('FLAG_BADGE01_GET', 'FLAG_BADGE_JOHTO_FIRST', 'FLAG_HARD_MODE')
def set_prog(kanto, johto, clear):
    for i in range(8):
        (setflag if i < kanto else clrflag)(B1 + i)
        (setflag if i < johto else clrflag)(JF + i)
    (setflag if clear else clrflag)('FLAG_SYS_GAME_CLEAR')
def fight(mapname, pos, face, trainer):
    wait_idle(); command(1); forget(trainer)
    goto(mapname, pos[0], pos[1], face)
    command(3, FACE[face]); tap(A, 0.3)
    t0 = time.time(); s = S()
    while not s['battle'] and time.time() - t0 < 60:
        tap(A, 0.3); s = S()
    time.sleep(1.0); s = S()
    if not s['battle']: return None
    lv = [s['eFirst'][i] for i in range(6) if s['eSp'][i]]
    finish_battle()
    return lv
jt.start(2352)
try:
    jt.boot(); jt.command(1)
    setflag(HARD)
    # A: no clear, 0 badges: cap 12, a Johto route trainer must be held at the cap
    set_prog(0, 0, False); c = caps(); log('A caps', c)
    lv = fight('Route30', (19, 28), 'RIGHT', 'TRAINER_JR_JOEY')
    check('hard_route_trainer_held_at_cap_12', lv is not None and max(lv) == 12 == c['levelcap'], 'levels %s caps %s' % (lv, c))
    # B: game cleared, 2 Johto badges: cap 68, route trainer top = 65+2+1-8 = 60 (under the cap)
    set_prog(8, 2, True); c = caps(); log('B caps', c)
    lv = fight('Route30', (19, 28), 'RIGHT', 'TRAINER_JR_JOEY')
    check('hard_route_trainer_below_cap_60', lv is not None and max(lv) == 60 and max(lv) <= c['levelcap'], 'levels %s caps %s' % (lv, c))
    # C: leaders sit at the cap (first Johto gym: 0 badges -> 66; then 3 badges -> 69)
    for (jb, exp) in ((0, 66), (3, 69)):
        set_prog(8, jb, True); c = caps(val('TRAINER_JOHTO_LEADER_FALKNER'))
        lv = fight('VioletCity_Gym', (9, 5), 'UP', 'TRAINER_JOHTO_LEADER_FALKNER')
        check('hard_leader_at_cap_%d' % exp, lv is not None and max(lv) == exp == c['levelcap'], 'Falkner levels %s caps %s' % (lv, c))
    # D: normal mode, same Falkner fight: cap is 100 but the leader stays on the ladder
    clrflag(HARD); set_prog(8, 3, True); c = caps()
    lv = fight('VioletCity_Gym', (9, 5), 'UP', 'TRAINER_JOHTO_LEADER_FALKNER')
    check('normal_leader_on_ladder_69', lv is not None and max(lv) == 69 and c['levelcap'] == 100, 'Falkner levels %s caps %s' % (lv, c))
finally:
    jt.stop()
