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
        for i in range(60):
            tap(A, 0.4); s = S()
            log('post', i, mapname(s['group'], s['num']), s['x'], s['y'], 'idle', s['idle'], 'script', s['script'], repr(sv4()[:40]))
            if mapname(s['group'], s['num']) == 'PokemonLeague_HallOfFame': break
            if i > 40: break
        s = S(); m = mapname(s['group'], s['num'])
        check('B4_cleared_flag', getf('FLAG_E4_ROUND2_CLEARED') == 1, '')
        check('B4_hoenn_ticket', getf('FLAG_GOT_HOENN_TICKET') == 1, 'FLAG_GOT_HOENN_TICKET')
        check('B4_warp_to_hof', m == 'PokemonLeague_HallOfFame', m)
    finally:
        jt.stop()
    log('DONE')
main()
