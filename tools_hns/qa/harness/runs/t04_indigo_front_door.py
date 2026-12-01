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
    # front door: start outside the Plateau building and walk in
    goto('IndigoPlateau_Exterior', 11, 9, 'UP')
    shotn('i_0_exterior')
    ok, why = walk('IndigoPlateau_Exterior', (11, 9), (11, 6))
    m, p = cur()
    check('indigo_front_door_enters', m == 'IndigoPlateau_PokemonCenter_1F', '%s -> %s %s' % (why, m, p))
    time.sleep(1.5); wait_idle()
    ok, why = walk('IndigoPlateau_PokemonCenter_1F', cur()[1], (4, 1))
    m, p = cur()
    check('indigo_lobby_to_first_room', m == 'PokemonLeague_LoreleisRoom', '%s -> %s %s' % (why, m, p))
    time.sleep(2); 
    try: wait_idle(timeout=60)
    except Exception as e:
        log('entry scene not idle, mashing', e); mash_idle(60)
    rooms = [('PokemonLeague_LoreleisRoom', 'TRAINER_E4R2_WILL', (6, 6), 74, (6, 2), 'PokemonLeague_BrunosRoom'),
             ('PokemonLeague_BrunosRoom', 'TRAINER_E4R2_KOGA', (6, 6), 75, (6, 2), 'PokemonLeague_AgathasRoom'),
             ('PokemonLeague_AgathasRoom', 'TRAINER_E4R2_BRUNO', (6, 6), 76, (6, 2), 'PokemonLeague_LancesRoom')]
    for (room, tr, stand, ace, door, nxt) in rooms:
        if cur()[0] != room: check('indigo_arrive_' + room, False, 'in %s' % (cur(),)); break
        ok, why, m = fight_room(room, tr, stand, ace, door)
        check('indigo_%s_door_opens_walk_through' % room, m == nxt, '%s -> %s' % (why, m))
        time.sleep(2)
        try: wait_idle(timeout=60)
        except Exception as e:
            log('not idle after door, mashing', e); mash_idle(60)
    # Karen in the room named LancesRoom
    if cur()[0] == 'PokemonLeague_LancesRoom':
        ok, why, m = fight_room('PokemonLeague_LancesRoom', 'TRAINER_E4R2_KAREN', (6, 9), 77, (6, 5))
        check('indigo_PokemonLeague_LancesRoom_door_opens_walk_through', m == 'PokemonLeague_ChampionsRoom', '%s -> %s' % (why, m))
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
            except Exception: m2 = '?'
            if m2 == 'PokemonLeague_HallOfFame': hof = True; break
        check('indigo_hall_of_fame_plays', hof, 'map %s' % m2)
        # let the HoF animation play, screenshot
        time.sleep(3); shotn('i_hof')
        watch('FLAG_E4_ROUND2_CLEARED', 'FLAG_GOT_HOENN_TICKET'); time.sleep(0.6); lv_ = wres()
        check('indigo_e4r2_cleared_flag_and_ticket', lv_[0] == 1 and lv_[1] == 1, 'live %s' % lv_)
finally:
    jt.stop()
