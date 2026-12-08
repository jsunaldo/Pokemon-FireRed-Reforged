import os as _os; exec(open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), 'run_e4r2.py')).read())   # run_e4r2.py sits next to this file
def post(n=12):
    """Dismiss the post-battle dialogue: B until the overworld has been idle for 4 polls in a row (A only as a late fallback)."""
    idle_n = 0
    for k in range(80):
        tap(B if k < 50 else A, 0.3)
        s = S()
        idle_n = idle_n + 1 if (s['idle'] and not s['battle']) else 0
        if idle_n >= 4: return
    log('post(): still not idle', S())
def one(name, mp, x, y, trainer, expect, **kw):
    r = fight_npc(mp, x, y, 'UP', trainer=trainer)
    check(name, r is not None and peak(r) == expect, 'levels %s species %s expected ace %s' % (r[1] if r else None, r[0] if r else None, expect))
    if r: finish_battle(); post()
    return r

def main():
    jt.start(); log('booting...'); boot(); command(1)
    try:
        # ---- Lorelei house / Agatha tower: ace == cap
        stage(johto=8)
        for f in ('FLAG_HIDE_TOWER_ROCKET_1', 'FLAG_HIDE_TOWER_ROCKET_2', 'FLAG_HIDE_TOWER_ROCKET_3'): setf(f, True)   # test save: keep the Tower's Rocket sight triggers out of the way
        one('C2_lorelei_cap78', 'FourIsland_LoreleisHouse', 7, 5, 'TRAINER_LORELEI_HOUSE', 78)
        one('C3_agatha_cap78', 'PokemonTower_7F', 12, 10, 'TRAINER_AGATHA_TOWER', 78)
        stage(johto=8, four=True)
        one('C2_lorelei_cap80', 'FourIsland_LoreleisHouse', 7, 5, 'TRAINER_LORELEI_HOUSE', 80)
        stage(johto=8, hoenn=2, e4r2=True)
        one('C2_lorelei_r3_cap83', 'FourIsland_LoreleisHouse', 7, 5, 'TRAINER_LORELEI_HOUSE_R3', 83)
        one('C3_agatha_r3_cap83', 'PokemonTower_7F', 12, 10, 'TRAINER_AGATHA_TOWER_R3', 83)
        # ---- Janine / Blue
        stage(johto=3); setf('FLAG_HIDE_VIRIDIAN_GIOVANNI', False); setf('FLAG_E4_ROUND2_CLEARED', False); setf(tflag('TRAINER_JANINE'), True)
        setf('FLAG_TIER_KANTO_5_G12', False); setf('FLAG_TIER_KANTO_8_G12', False)
        one('C4_janine_cap69', 'FuchsiaCity_Gym', 7, 14, 'TRAINER_JANINE_G12', 69)
        check('C4_janine_tier_pip', getf('FLAG_TIER_KANTO_5_G12') == 1, 'FLAG_TIER_KANTO_5_G12')
        one('C5_blue_cap69', 'ViridianCity_Gym', 2, 3, 'TRAINER_BLUE_G12', 69)
        check('C5_blue_tier_pip', getf('FLAG_TIER_KANTO_8_G12') == 1, 'FLAG_TIER_KANTO_8_G12')
        stage(johto=8, hoenn=2, e4r2=True); setf(tflag('TRAINER_JANINE'), True)
        one('C6_janine_r3_cap83', 'FuchsiaCity_Gym', 7, 14, 'TRAINER_JANINE_R3', 83)
        check('C6_janine_g123_pip', getf('FLAG_TIER_KANTO_5_G123') == 1, '')
        one('C6_blue_r3_cap83', 'ViridianCity_Gym', 2, 3, 'TRAINER_BLUE_R3', 83)
        check('C6_blue_g123_pip', getf('FLAG_TIER_KANTO_8_G123') == 1, '')
        # Lance last: the Hall of Fame / credits sequence ends the overworld session
        stage(johto=8, four=True)
        setf('FLAG_DEFEATED_CHAMP', False); setf(tflag('TRAINER_E4R2_LANCE'), False); setf('FLAG_GOT_HOENN_TICKET', False)
        g_, n_ = mapid('PokemonLeague_ChampionsRoom'); wait_idle(); command(2, g_, n_, 6, 19)
        t0 = time.time()
        while time.time() - t0 < 120 and not S()['battle']: tap(A, 0.3)
        time.sleep(1.0); s = S(); sp = [v for v in s['eSp'] if v]; lv = [s['eFirst'][i] for i in range(len(sp))]
        check('B4_lance_ace_80', max(lv) == 80, 'levels %s species %s' % (lv, sp))
        finish_battle()
        m = None
        for i in range(60):
            tap(A, 0.4)
            try: m = loc()
            except Exception as e: m = 'err %s' % e
            lv = live()
            log('post', i, m, 'live[cleared,ticketflag,ticketbag,champflag]=', lv, repr(sv4()[:30]))
            if m == 'PokemonLeague_HallOfFame': break
        lv = live()
        check('B4_cleared_flag', lv[0] == 1, 'FLAG_E4_ROUND2_CLEARED live=%s' % lv)
        check('B4_hoenn_ticket', lv[1] == 1 and lv[2] == 1, 'FLAG_GOT_HOENN_TICKET and ITEM_HOENN_TICKET in bag, live=%s' % lv)
        check('B4_warp_to_hof', m == 'PokemonLeague_HallOfFame', str(m))
    finally:
        jt.stop()
    bad = [k for k, v in RES.items() if not v['ok']]
    log('DONE %d checks, %d failed %s' % (len(RES), len(bad), bad))
main()
