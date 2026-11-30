exec(open('/Users/jsun/Library/CloudStorage/Dropbox/Claude/FireRed Legacy/wt-e4r2/tools_hns/e4r2/harness/run_e4r2.py').read())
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
        stage(johto=8, hoenn=2, e4r2=True)
        for f in ('FLAG_HIDE_TOWER_ROCKET_1', 'FLAG_HIDE_TOWER_ROCKET_2', 'FLAG_HIDE_TOWER_ROCKET_3'): setf(f, True)
        one('C2_lorelei_r3_cap83', 'FourIsland_LoreleisHouse', 7, 5, 'TRAINER_LORELEI_HOUSE_R3', 83)
        one('C3_agatha_r3_cap83', 'PokemonTower_7F', 12, 10, 'TRAINER_AGATHA_TOWER_R3', 83)
    finally:
        jt.stop()
    bad = [k for k, v in RES.items() if not v['ok']]
    log('DONE %d checks, %d failed %s' % (len(RES), len(bad), bad))
main()
