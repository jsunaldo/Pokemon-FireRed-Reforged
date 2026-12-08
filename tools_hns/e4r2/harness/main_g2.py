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
        stage(johto=3); setf('FLAG_HIDE_VIRIDIAN_GIOVANNI', False); setf(tflag('TRAINER_JANINE'), True)
        setf('FLAG_TIER_KANTO_5_G12', False); setf('FLAG_TIER_KANTO_8_G12', False)
        one('C4_janine_cap%d' % (JOHTO_ACE_BASE + 3 + 1), 'FuchsiaCity_Gym', 7, 14, 'TRAINER_JANINE_G12', JOHTO_ACE_BASE + 3 + 1)   # 3 Johto badges: cap 70+3+1
        check('C4_janine_tier_pip', getf('FLAG_TIER_KANTO_5_G12') == 1, 'FLAG_TIER_KANTO_5_G12')
        one('C5_blue_cap%d' % (JOHTO_ACE_BASE + 3 + 1), 'ViridianCity_Gym', 2, 3, 'TRAINER_BLUE_G12', JOHTO_ACE_BASE + 3 + 1)
        check('C5_blue_tier_pip', getf('FLAG_TIER_KANTO_8_G12') == 1, 'FLAG_TIER_KANTO_8_G12')
    finally:
        jt.stop()
    bad = [k for k, v in RES.items() if not v['ok']]
    log('DONE %d checks, %d failed %s' % (len(RES), len(bad), bad))
main()
