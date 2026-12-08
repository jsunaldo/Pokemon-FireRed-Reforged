import os as _os; exec(open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), 'run_e4r2.py')).read())   # run_e4r2.py sits next to this file
SCENE = {'PokemonLeague_LoreleisRoom': 1, 'PokemonLeague_BrunosRoom': 2, 'PokemonLeague_AgathasRoom': 3, 'PokemonLeague_LancesRoom': 4}
ROOMS = [('PokemonLeague_LoreleisRoom', 'FLAG_DEFEATED_LORELEI', 'TRAINER_E4R2_WILL', 74),
         ('PokemonLeague_BrunosRoom', 'FLAG_DEFEATED_BRUNO', 'TRAINER_E4R2_KOGA', 75),
         ('PokemonLeague_AgathasRoom', 'FLAG_DEFEATED_AGATHA', 'TRAINER_E4R2_BRUNO', 76),
         ('PokemonLeague_LancesRoom', 'FLAG_DEFEATED_LANCE', 'TRAINER_E4R2_KAREN', 77)]
def summary(r): return None if r is None else '%s' % (r[1],)
def post(n=12):
    """Dismiss the post-battle dialogue: B until the overworld has been idle for 4 polls in a row (A only as a late fallback)."""
    idle_n = 0
    for k in range(80):
        tap(B if k < 50 else A, 0.3)
        s = S()
        idle_n = idle_n + 1 if (s['idle'] and not s['battle']) else 0
        if idle_n >= 4: return
    log('post(): still not idle', S())
def main():
    jt.start(); log('booting...'); boot()
    command(1)
    try:
        # B1: locked with 7 Johto badges (old Kanto flow: the rematch gate says no)
        stage(johto=7); setf('FLAG_DEFEATED_LORELEI', False)
        command(10, val('VAR_MAP_SCENE_POKEMON_LEAGUE'), 1)
        r = fight_npc('PokemonLeague_LoreleisRoom', 6, 6, 'UP'); txt = sv4()
        check('B1_locked_7_badges', r is None, 'no battle with 7 Johto badges; last text: %r' % txt[:60])
        post()
        # B2/B3: 8 badges
        stage(johto=8)
        for (mp, dfl, tc, ace) in ROOMS:
            setf(dfl, False); setf(tflag(tc), False)
            command(10, val('VAR_MAP_SCENE_POKEMON_LEAGUE'), SCENE[mp])
            r = fight_npc(mp, 6, 9 if mp.endswith('LancesRoom') else 6, 'UP')
            ok = r is not None and peak(r) == ace
            check('B2_%s' % tc[8:].lower(), ok, 'levels %s species %s expected ace %d' % (summary(r), r[0] if r else None, ace))
            finish_battle(); post()
            check('B2_%s_flags' % tc[8:].lower(), getf(dfl) == 1 and getf(tflag(tc)) == 1, 'room flag + trainer flag set after the win')
        c = caps(); check('B4_cap_after_four', c['progress'] == 80 and c['four'] == 1, str(c))
        # B4: Lance in the champion room (scene triggers on entry)
        setf('FLAG_DEFEATED_CHAMP', False); setf(tflag('TRAINER_E4R2_LANCE'), False); setf('FLAG_GOT_HOENN_TICKET', False)
        g_, n_ = mapid('PokemonLeague_ChampionsRoom'); wait_idle(); command(2, g_, n_, 6, 19)
        t0 = time.time(); r = None
        while time.time() - t0 < 120 and not S()['battle']: tap(A, 0.2)
        if S()['battle']:
            time.sleep(1.0); s = S(); sp = [v for v in s['eSp'] if v]; lv = [s['eFirst'][i] for i in range(len(sp))]; r = (sp, lv)
        check('B4_lance_ace_80', r is not None and peak(r) == 80, 'levels %s species %s' % (summary(r), r[0] if r else None))
        finish_battle()
        t0 = time.time()
        while time.time() - t0 < 90:
            s = S()
            if mapname(s['group'], s['num']) == 'PokemonLeague_HallOfFame': break
            tap(A, 0.2)
        s = S(); log('after Lance map', mapname(s['group'], s['num']))
        check('B4_cleared_flag', getf('FLAG_E4_ROUND2_CLEARED') == 1, '')
        check('B4_hoenn_ticket', getf('FLAG_GOT_HOENN_TICKET') == 1, 'FLAG_GOT_HOENN_TICKET')
        check('B4_warp_to_hof', mapname(s['group'], s['num']) == 'PokemonLeague_HallOfFame', mapname(s['group'], s['num']))
        c = caps(); check('A4_cap_after_clear', c['progress'] == 81, str(c))
        # B5: cleared -> no battle, cleared line
        command(10, val('VAR_MAP_SCENE_POKEMON_LEAGUE'), 1)
        r = fight_npc('PokemonLeague_LoreleisRoom', 6, 6, 'UP'); txt = sv4()
        check('B5_cleared_no_battle', r is None and 'WILL' in txt, '%r' % txt[:70])
        post()
    finally:
        jt.stop()
    bad = [k for k, v in RES.items() if not v['ok']]
    log('DONE %d checks, %d failed %s' % (len(RES), len(bad), bad))
main()
