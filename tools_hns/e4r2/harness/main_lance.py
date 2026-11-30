exec(open('/Users/jsun/Library/CloudStorage/Dropbox/Claude/FireRed Legacy/wt-e4r2/tools_hns/e4r2/harness/run_e4r2.py').read())
def main():
    jt.start(); log('booting...'); boot(); command(1)
    try:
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
            try:
                cb2 = where_ptr(u(peek(sym('gMain') + 4, 4), 0, 4))
            except Exception as e: cb2 = 'err'
            log('post', i, cb2, m, 'live[cleared,ticketflag,ticketbag,champflag]=', lv, repr(sv4()[:30]))
            if m == 'PokemonLeague_HallOfFame': break
        lv = live()
        check('B4_cleared_flag', lv[0] == 1, 'FLAG_E4_ROUND2_CLEARED live=%s' % lv)
        check('B4_hoenn_ticket', lv[1] == 1 and lv[2] == 1, 'FLAG_GOT_HOENN_TICKET and ITEM_HOENN_TICKET in bag, live=%s' % lv)
        check('B4_warp_to_hof', m == 'PokemonLeague_HallOfFame', str(m))
    finally:
        jt.stop()
    log('DONE 1')
main()
