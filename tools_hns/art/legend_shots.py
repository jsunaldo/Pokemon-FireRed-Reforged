import sys, time, types
sys.path.insert(0, '/private/tmp/claude-501/-Users-jsun-Library-CloudStorage-Dropbox-Claude/8057a47b-98a9-4ded-a7e7-bc7717d74870/scratchpad/dogs')
sys.path.insert(0, '/Users/jsun/Library/CloudStorage/Dropbox/Claude/FireRed Legacy/wt-dogsprites/tools_hns')
import jt
from jt import *
import shot
OUT = '/Users/jsun/Library/CloudStorage/Dropbox/Claude/FireRed Legacy/wt-dogsprites/tools_hns/art/'
def goto(name, x, y, face='UP'):
    g_, n_ = mapid(name)
    wait_idle(); command(2, g_, n_, x, y)
    t0 = time.time()
    while time.time() - t0 < 40:
        s = S()
        if s['magic'] == 0x4A545354 and s['group'] == g_ and s['num'] == n_ and s['idle'] and (s['x'], s['y']) == (x, y): break
        time.sleep(0.4)
    s = wait_idle(); command(3, FACE[face]); time.sleep(1.5); return s
SH = [('TinTower_RoofDay', 10, 10, 'shot_tintower_hooh', 'FLAG_LEGENDS_HIDE_HOOH'),
      ('MtSilver_SuicuneGrotto', 8, 12, 'shot_suicune', None),
      ('Route43_StormPlateau', 16, 7, 'shot_raikou', None),
      ('MtMortar_EnteiChamber', 14, 7, 'shot_entei', None),
      ('WhirlIslands_LugiaChamber', 29, 16, 'shot_lugia', 'FLAG_LEGENDS_HIDE_LUGIA'),
      ('IlexForest', 28, 41, 'shot_celebi', 'FLAG_LEGENDS_HIDE_CELEBI')]
if __name__ == '__main__':
    from consts import val
    print(jt.start(wait=int(sys.argv[1]) if len(sys.argv) > 1 else 1800)); boot(); command(1)
    ld = types.SimpleNamespace(g=jt.g)
    for m, x, y, f, flag in SH:
        if flag: command(5, val(flag))
        s = goto(m, x, y)
        shot.GPUBUF = int(sys.argv[2], 16) if len(sys.argv) > 2 else shot.GPUBUF
        shot.render(ld, OUT + f + '.png'); log('shot', f)
    jt.stop()
