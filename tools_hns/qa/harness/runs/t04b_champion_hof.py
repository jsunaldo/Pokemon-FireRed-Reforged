import faulthandler
faulthandler.dump_traceback_later(900, repeat=True, file=open('/private/tmp/claude-501/-Users-jsun-Library-CloudStorage-Dropbox-Claude/8057a47b-98a9-4ded-a7e7-bc7717d74870/scratchpad/qa/fh4.txt', 'w'))
from walk import *
B1, JF = fl('FLAG_BADGE01_GET'), fl('FLAG_BADGE_JOHTO_FIRST')
_TS, _TE, _TL = val('TRAINER_FLAGS_START', 'TRAINER_FLAGS_EXT_START', 'TRAINER_FLAGS_LEGACY_COUNT')
def tflag(trainer):
    i = val(trainer) if isinstance(trainer, str) else trainer; return _TS + i if i < _TL else _TE + i - _TL
def post():
    k = 0
    for i in range(80):
        tap(B if i < 50 else A, 0.3)
        s = S(); k = k + 1 if (s['idle'] and not s['battle']) else 0
        if k >= 4: return
def fight_room(room, trainer, stand, expect_ace, nxt_door):
    """arrival already done. walk to `stand` (tile below the E4 member), talk, win, then walk to the exit door."""
    s = S(); log('in', room, 'at', (s['x'], s['y']))
    shotn('i_%s_enter' % room)
    ok, why = walk(room, (s['x'], s['y']), stand)
    log('walk to member', ok, why)
    command(3, FACE['UP']); wait_idle(); command(1)
    command(3, FACE['UP']); tap(A, 0.3)
    t0 = time.time(); seen = False
    while time.time() - t0 < 90:
        s = S()
        if s['battle']: seen = True; break
        tap(A, 0.3)
    time.sleep(1.0); s = S()
    lv = [s['eFirst'][i] for i in range(6) if s['eSp'][i]]
    check('indigo_%s_battle' % room, seen and max(lv) == expect_ace, 'levels %s expected ace %d' % (lv, expect_ace))
    finish_battle(); post(); wait_idle(timeout=60)
    shotn('i_%s_won' % room)
    s = S(); ok, why = walk(room, (s['x'], s['y']), nxt_door)
    m, p = cur()
    return ok, why, m
jt.start(2352)
try:
    jt.boot(); jt.command(1)
    for i in range(8): setflag(B1 + i); setflag(JF + i)
    setflag('FLAG_SYS_GAME_CLEAR')
    for f in ('FLAG_DEFEATED_LORELEI', 'FLAG_DEFEATED_BRUNO', 'FLAG_DEFEATED_AGATHA', 'FLAG_DEFEATED_LANCE', 'FLAG_DEFEATED_CHAMP', 'FLAG_E4_ROUND2_CLEARED', 'FLAG_GOT_HOENN_TICKET'): clrflag(f)
    for t in ('TRAINER_E4R2_WILL', 'TRAINER_E4R2_KOGA', 'TRAINER_E4R2_BRUNO', 'TRAINER_E4R2_KAREN', 'TRAINER_E4R2_LANCE'): clrflag(tflag(t))
    setvar('VAR_MAP_SCENE_POKEMON_LEAGUE', 0)
    for tr in ('TRAINER_E4R2_WILL', 'TRAINER_E4R2_KOGA', 'TRAINER_E4R2_BRUNO', 'TRAINER_E4R2_KAREN'): setflag(tflag(tr))
    goto('PokemonLeague_LancesRoom', 6, 9, 'UP')
    # Karen in the room named LancesRoom
    if cur()[0] == 'PokemonLeague_LancesRoom':
        g_, n_ = mapid('PokemonLeague_ChampionsRoom'); wait_idle(); command(2, g_, n_, 6, 19)
        time.sleep(2)
        # champion room: scene starts on arrival
        shotn('i_champ_enter')
        t0 = time.time()
        while time.time() - t0 < 120 and not S()['battle']: tap(A, 0.3)
        time.sleep(1.0); s = S(); lv = [s['eFirst'][i] for i in range(6) if s['eSp'][i]]
        check('indigo_lance_battle_ace_80', max(lv) == 80, 'levels %s' % lv)
        autopilot(True)
        t0 = time.time()
        while time.time() - t0 < 200:
            ss = S()
            if ss['magic'] == 0x4A545354 and not ss['battle'] and time.time() - t0 > 5: break
            time.sleep(0.5)
        autopilot(False)
        hof = False
        m2 = '?'
        for i in range(90):
            tap(A, 0.4)
            try: m2 = loc()
            except Exception as e: m2 = '?' + repr(e)[:60]
            if i % 6 == 0:
                watch('FLAG_E4_ROUND2_CLEARED', 'FLAG_GOT_HOENN_TICKET')
                try: cb2 = where_ptr(u(peek(sym('gMain') + 4, 4), 0, 4))
                except Exception as e: cb2 = repr(e)[:40]
                log('hof-loop', i, m2, cb2, wres(), repr(sv4()[:24]))
            if m2 == 'PokemonLeague_HallOfFame': hof = True; break
        check('indigo_hall_of_fame_plays', hof, 'map %s' % m2)
        # let the HoF animation play, screenshot
        time.sleep(3); shotn('i_hof')
        watch('FLAG_E4_ROUND2_CLEARED', 'FLAG_GOT_HOENN_TICKET'); time.sleep(0.6); lv_ = wres()
        check('indigo_e4r2_cleared_flag_and_ticket', lv_[0] == 1 and lv_[1] == 1, 'live %s' % lv_)
finally:
    jt.stop()
