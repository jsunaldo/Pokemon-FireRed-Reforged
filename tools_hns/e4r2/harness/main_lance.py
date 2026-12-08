import os as _os; exec(open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), 'run_e4r2.py')).read())   # run_e4r2.py sits next to this file
import re as _re
# Lance's round-2 ace from the game source (src/johto_core.c GetE4Round2Ace): 85 since beta 49 (was 80)
LANCE_ACE = int(_re.search(r'case TRAINER_E4R2_LANCE:\s+return (\d+);', open(WT + '/src/johto_core.c').read()).group(1))
def main():
    jt.start(); log('booting...'); boot(); command(1)
    try:
        stage(johto=8, four=True)
        setf('FLAG_DEFEATED_CHAMP', False); setf(tflag('TRAINER_E4R2_LANCE'), False); setf('FLAG_GOT_HOENN_TICKET', False)
        g_, n_ = mapid('PokemonLeague_ChampionsRoom'); wait_idle(); command(2, g_, n_, 6, 19)
        t0 = time.time()
        while time.time() - t0 < 120 and not S()['battle']: tap(A, 0.3)
        time.sleep(1.0); s = S(); sp = [v for v in s['eSp'] if v]; lv = [s['eFirst'][i] for i in range(len(sp))]
        check('B4_lance_ace_%d' % LANCE_ACE, max(lv) == LANCE_ACE, 'levels %s species %s' % (lv, sp))
        finish_battle()
        m = None; snaps = []
        for i in range(60):
            tap(A, 0.4)
            try: m = loc()
            except Exception as e: m = 'err %s' % e
            lv = live()
            try:
                cb2 = where_ptr(u(peek(sym('gMain') + 4, 4), 0, 4))
            except Exception as e: cb2 = 'err'
            snaps.append((m, cb2, list(lv)))
            log('post', i, cb2, m, 'live[cleared,ticketflag,ticketbag,champflag]=', lv, repr(sv4()[:30]))
            # Hall of Fame -> credits -> soft reset to the title: once the credits have rolled the in-RAM flags are gone (the reload shows the
            # old save), so judge the flags from the snapshots taken BEFORE the reset and stop at the first reset screen.
            if m == 'PokemonLeague_HallOfFame' or 'CopyrightScreen' in str(cb2): break
        cleared = any(sn[2][0] == 1 for sn in snaps); ticket = any(sn[2][1] == 1 and sn[2][2] == 1 for sn in snaps)
        credits = any('DoCredits' in str(sn[1]) for sn in snaps)
        check('B4_cleared_flag', cleared, 'FLAG_E4_ROUND2_CLEARED seen set before the credits/reset; first/last snapshot %s / %s' % (snaps[0][2], snaps[-1][2]))
        check('B4_hoenn_ticket', ticket, 'FLAG_GOT_HOENN_TICKET and ITEM_HOENN_TICKET in bag (snapshot before the reset)')
        check('B4_hof_then_credits', credits or m == 'PokemonLeague_HallOfFame', 'Hall of Fame + credits roll after Lance (credits seen: %s, last map %s)' % (credits, m))
    finally:
        jt.stop()
    log('DONE 1')
main()
