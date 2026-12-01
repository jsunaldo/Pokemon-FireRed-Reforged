from qa import *
VR = val('VAR_ROCKET_ARC')
def hold(key, secs):
    poke(GKEYS, key.to_bytes(2, 'little')); time.sleep(secs); poke(GKEYS, b'\0\0')
def pos(): s = S(); return (mapname(s['group'], s['num']), s['x'], s['y'])
def quiet(s): return s['idle'] and not s['battle']
jt.start(2352)
try:
    jt.boot(); jt.command(1)
    for i in range(4): setflag(val('FLAG_BADGE_JOHTO_FIRST') + i)
    setflag('FLAG_SYS_GAME_CLEAR')
    # ---- Archer: lose, re-enter, retry
    jt.command(1)
    setvar(VR, 4); command(25, 5); command(27)   # one Lv 5 mon: cannot win, the loss is a straight whiteout
    forget('TRAINER_ROCKET_RT_ARCHER')
    goto('GoldenrodCity_RadioTower_5F', 25, 13, 'UP')
    tap(A, 0.3)
    t0 = time.time(); lost = False; seen_battle = False; n_taps = 0
    while time.time() - t0 < 240:
        s = S()
        if s['battle']: seen_battle = True; sp0 = s['eSp'][:5]; lv0 = s['eFirst'][:5]
        m = pos()[0]
        if seen_battle and not s['battle'] and m != 'GoldenrodCity_RadioTower_5F': lost = True; break
        n_taps += 1
        tap(DOWN if n_taps % 3 == 0 else A, 0.3)
    mash_idle(90, battles=False)
    check('archer_battle_started', seen_battle, 'species %s levels %s' % (sp0 if seen_battle else None, lv0 if seen_battle else None))
    check('archer_loss_sends_player_away', lost, 'after loss at %s, VAR=%d' % (pos(), getvar(VR)))
    check('archer_loss_keeps_state', getvar(VR) == 4, 'VAR_ROCKET_ARC=%d (4 = card key, Archer not beaten)' % getvar(VR))
    # re-enter and retry with a healthy party
    command(1)
    goto('GoldenrodCity_RadioTower_5F', 25, 13, 'UP')
    tap(A, 0.3)
    t0 = time.time(); seen2 = False
    while time.time() - t0 < 90:
        s = S()
        if s['battle']: seen2 = True; break
        tap(A, 0.3)
    check('archer_retry_battle_starts', seen2, 'second attempt after re-entry')
    mash_idle(timeout=600)
    check('archer_retry_win_advances', getvar(VR) >= 5, 'VAR_ROCKET_ARC=%d' % getvar(VR))
finally:
    jt.stop()
