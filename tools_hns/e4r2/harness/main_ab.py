import os as _os; exec(open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), 'run_e4r2.py')).read())   # run_e4r2.py sits next to this file
def main():
    jt.start(); log('booting...'); boot()
    command(1)
    try:
        # ---------------- A: ladder ----------------
        for kb, exp in ((0, 12), (3, 35), (8, 65)):
            stage(kanto=kb, clear=False); c = caps(); check('A1_preclear_%dbadges' % kb, c['progress'] == exp, str(c))
        for jb in range(0, 8):
            stage(johto=jb); c = caps(); check('A2_johto_%d' % jb, c['progress'] == 66 + jb, str(c))
        stage(johto=8); c = caps(); check('A3_eight_four_unbeaten', c['progress'] == 78, str(c))
        stage(johto=8, four=True); c = caps(); check('A3_four_beaten', c['progress'] == 80, str(c))
        for hb in (0, 4, 7, 8):
            stage(johto=8, hoenn=hb, e4r2=True); c = caps(); exp = 93 if hb == 8 else 81 + hb
            check('A4_hoenn_%d' % hb, c['progress'] == exp, str(c))
        stage(johto=8, hoenn=8, e4r2=True, tier3=True); c = caps(); check('A5_tier3', c['progress'] == 100, str(c))
        # hard mode vs normal
        for (label, kw, exp) in (('pre', dict(kanto=3, clear=False), 35), ('johto2', dict(johto=2), 68), ('e4r2', dict(johto=8), 78),
                                 ('hoenn3', dict(johto=8, hoenn=3, e4r2=True), 84), ('league', dict(johto=8, hoenn=8, e4r2=True), 93),
                                 ('final', dict(johto=8, hoenn=8, e4r2=True, tier3=True), 100)):
            stage(hard=True, **kw); c = caps(); check('A6_hard_%s' % label, c['cap'] == exp, str(c))
            stage(hard=False, **kw); c = caps(); check('A6_normal_%s' % label, c['cap'] == 100, str(c))
    finally:
        jt.stop()
    bad = [k for k, v in RES.items() if not v['ok']]
    log('DONE %d checks, %d failed %s' % (len(RES), len(bad), bad))
main()
