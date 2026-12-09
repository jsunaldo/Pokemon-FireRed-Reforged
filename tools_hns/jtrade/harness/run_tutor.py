"""Goldenrod move tutor tests (+ Rock Slide tutor regression after the TUTOR_MOVE renumbering)."""
import sys
sys.path.insert(0, '/private/tmp/claude-501/-Users-jsun-Library-CloudStorage-Dropbox-Claude/8057a47b-98a9-4ded-a7e7-bc7717d74870/scratchpad/jtrade/h')
from run_jtrade import *
JBADGES = ['FLAG_BADGE_JOHTO_' + n for n in 'ZEPHYR HIVE PLAIN FOG STORM MINERAL GLACIER RISING'.split()]
def badges(n):
    for i, b in enumerate(JBADGES): (setflag if i < n else clrflag)(b)
def coin_case(on): command(12, IT['COIN_CASE'], 1, 1 if on else 0)
def coins(n): command(25, n)
def tutor_present():
    s = S(); return (26, 31) in live_objs()
def wait_party(timeout=30):
    t0 = time.time()
    while time.time() - t0 < timeout:
        if in_party(): time.sleep(1.0); return True
        time.sleep(0.2)
    return False
def talk_to_tutor():
    goto('GoldenrodCity', 26, 30, 'DOWN'); time.sleep(0.4)
    tap(A, 0.4); SEEN.clear()
def lesson(move_idx, party_keys=(A,), shot=None):
    """talk -> (page) -> yes -> pick move move_idx -> party menu open"""
    talk_to_tutor()
    time.sleep(2.0); tap(A, 0.4)                    # page 1 -> page 2 (YES/NO)
    time.sleep(2.0); tap(A, 0.4)                    # YES
    time.sleep(2.0)                                 # 'Which move' + the list
    for _ in range(move_idx): tap(DOWN, 0.4)
    tap(A, 0.4)
    okp = wait_party()
    if shot: ht.shot(shot)
    return okp
def finish():
    return mash(lambda: True, timeout=60)
def main():
    jt.start(2391); boot(); command(1)
    try:
        # hidden without badges / coin case
        clear_party(); G('CHARIZARD', 70); badges(0); coin_case(True); coins(3000)
        goto('GoldenrodCity', 30, 33, 'DOWN'); time.sleep(1.0)
        check('tutor_hidden_0_badges', not tutor_present(), 'objs ok')
        badges(6); goto('GoldenrodCity', 30, 33, 'DOWN'); time.sleep(1.0)
        check('tutor_hidden_6_badges', not tutor_present(), '')
        badges(7); coin_case(False); goto('GoldenrodCity', 30, 33, 'DOWN'); time.sleep(1.0)
        check('tutor_hidden_no_coin_case', not tutor_present(), '')
        coin_case(True); goto('GoldenrodCity', 30, 33, 'DOWN'); time.sleep(1.0)
        check('tutor_present_7_badges_coin_case', tutor_present(), '')
        # --- Flamethrower -> Charizard (knows only 3 non-Flamethrower moves)
        clear_party(); G('CHARIZARD', 70); SM(0, 'SCRATCH', 'GROWL', 'EMBER'); coins(3000)
        ok = lesson(0, shot=SHOTS + '/tutor_party_menu.png')
        tap(A, 0.5)                                   # pick slot 0
        time.sleep(2.5); ht.shot(SHOTS + '/tutor_learned_flamethrower.png')
        SEEN.clear(); ok2 = finish()
        d = inspect(0); st = state()
        check('tutor_flamethrower_taught', ok and ok2 and MOVES['FLAMETHROWER'] in d['moves'] and st['coins'] == 2000, f'moves={d["moves"]} coins={st["coins"]} pages={SEEN[-2:]}')
        # --- Thunderbolt -> Raichu
        clear_party(); G('RAICHU', 60); SM(0, 'THUNDER_WAVE', 'GROWL', 'QUICK_ATTACK'); coins(3000)
        ok = lesson(1); tap(A, 0.5); SEEN.clear(); ok2 = finish(); d = inspect(0); st = state()
        check('tutor_thunderbolt_taught', ok and ok2 and MOVES['THUNDERBOLT'] in d['moves'] and st['coins'] == 2000, f'moves={d["moves"]} coins={st["coins"]}')
        # --- Ice Beam -> Jynx
        clear_party(); G('JYNX', 60); SM(0, 'POUND', 'LOVELY_KISS', 'LICK'); coins(3000)
        ok = lesson(2); tap(A, 0.5); SEEN.clear(); ok2 = finish(); d = inspect(0); st = state()
        check('tutor_icebeam_taught', ok and ok2 and MOVES['ICE_BEAM'] in d['moves'] and st['coins'] == 2000, f'moves={d["moves"]} coins={st["coins"]}')
        # --- incompatible: Magikarp cannot learn Flamethrower; then B out of the party menu: no charge
        clear_party(); G('MAGIKARP', 20); SM(0, 'SPLASH'); coins(3000)
        ok = lesson(0, shot=None)
        tap(A, 0.6); time.sleep(0.8)
        shot_txt = text()
        ht.shot(SHOTS + '/tutor_incompatible.png')
        tap(A, 0.4); time.sleep(0.5); tap(B, 0.6)
        SEEN.clear(); ok2 = finish(); d = inspect(0); st = state()
        check('tutor_refuses_incompatible', ok and ok2 and d['moves'][0] == MOVES['SPLASH'] and MOVES['FLAMETHROWER'] not in d['moves'] and st['coins'] == 3000 and has('no charge'), f'moves={d["moves"]} coins={st["coins"]} pages={SEEN[-2:]}')
        # --- already knows the move: not taught twice, no charge
        clear_party(); G('CHARIZARD', 70); SM(0, 'SCRATCH', 'FLAMETHROWER'); coins(3000)
        ok = lesson(0); tap(A, 0.6); time.sleep(0.6); tap(A, 0.4); time.sleep(0.4); tap(B, 0.6)
        SEEN.clear(); ok2 = finish(); st = state()
        check('tutor_known_move_no_charge', ok and ok2 and st['coins'] == 3000, f'coins={st["coins"]}')
        # --- not enough coins
        clear_party(); G('CHARIZARD', 70); coins(500)
        talk_to_tutor(); SEEN.clear(); ok = mash(lambda: True, timeout=40); st = state()
        check('tutor_not_enough_coins', ok and has('1,000 coins') and st['coins'] == 500 and not in_party(), f'coins={st["coins"]} pages={SEEN[-1:]}')
        # --- decline at the first question
        coins(3000); talk_to_tutor()
        time.sleep(2.0); tap(A, 0.4); time.sleep(2.0); tap(B, 0.4)
        time.sleep(1.5); txt = text(); tap(A, 0.4); wait_idle(); st = state()
        check('tutor_decline', 'amazing' in txt and st['coins'] == 3000, f'coins={st["coins"]} text={txt!r}')
        # --- reachable: warp to the standing tile in front of him and the NPC tile is not on the door approach
        # --- Rock Slide tutor regression (renumbered TUTOR_MOVE_*)
        command(5, val('FLAG_TUTOR_ROCK_SLIDE'))
        clear_party(); G('ONIX', 40); SM(0, 'TACKLE', 'SCREECH', 'BIND')
        goto('RockTunnel_B1F', 2, 30, 'UP'); time.sleep(0.4); tap(A, 0.4); SEEN.clear()
        t0 = time.time()
        while time.time() - t0 < 40 and not in_party():
            tap(A, 0.3)
        okp = in_party(); time.sleep(1.0); tap(A, 0.6); ok2 = finish(); d = inspect(0)
        check('rockslide_tutor_regression', okp and ok2 and MOVES['ROCK_SLIDE'] in d['moves'] and flag('FLAG_TUTOR_ROCK_SLIDE') == 1, f'moves={d["moves"]}')
    finally:
        pass
    bad = [k for k, v in ht.RES.items() if not v['ok']]
    log('TUTOR DONE %d checks, %d failed %s' % (len(ht.RES), len(bad), bad))
try:
    main()
finally:
    jt.stop()
