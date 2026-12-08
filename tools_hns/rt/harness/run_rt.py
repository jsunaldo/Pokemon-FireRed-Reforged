"""Route-trainer acceptance run: levels from gEnemyParty at different badge counts + sight trigger. Evidence -> jt.log, results.json"""
import sys, time, json, os, re, struct
H = '/private/tmp/claude-501/-Users-jsun-Library-CloudStorage-Dropbox-Claude/8057a47b-98a9-4ded-a7e7-bc7717d74870/scratchpad/rt'
WT = '/Users/jsun/Library/CloudStorage/Dropbox/Claude/FireRed Legacy/wt-rt'
sys.path.insert(0, H)
import jt
from jt import *
from consts import val
os.chdir(WT)
exec(open(WT + '/tools_hns/rt/kanto_survey.py').read().split("if __name__")[0])   # tr: TRAINER_x -> (class, [levels])
for f in ('src/data/trainers_johto_route.h',):
    pass
# johto route teams
PT = open(WT + '/src/data/trainer_parties_johto_route.h').read()
TR = open(WT + '/src/data/trainers_johto_route.h').read()
for m in re.finditer(r'\[(TRAINER_JR_\w+)\] = \{.*?\((sParty_\w+)\)', TR, re.S):
    pm = re.search(re.escape(m.group(2)) + r'\[\] = \{(.*?)\n\};', PT, re.S)
    tr[m.group(1)] = ('JR', [int(x) for x in re.findall(r'\.lvl = (\d+)', pm.group(1))])
L = json.load(open(WT + '/data/layouts/layouts.json'))['layouts']
def tile(mapname, x, y):
    d = json.load(open(WT + '/data/maps/%s/map.json' % mapname)); lay = [l for l in L if l.get('id') == d['layout']][0]
    if not (0 <= x < lay['width'] and 0 <= y < lay['height']): return None
    b = open(WT + '/' + lay['blockdata_filepath'], 'rb').read(); v = struct.unpack_from('<H', b, (y * lay['width'] + x) * 2)[0]
    return (v >> 10) & 3
RES = {}
def check(name, ok, detail=''):
    RES[name] = {'ok': bool(ok), 'detail': detail}
    log('%s %s %s' % ('PASS' if ok else 'FAIL', name, detail))
    json.dump(RES, open(H + '/results.json', 'w'), indent=1)
(F_B1, F_JO, F_HARD, F_CLEAR) = val('FLAG_BADGE01_GET', 'FLAG_BADGE_JOHTO_FIRST', 'FLAG_HARD_MODE', 'FLAG_SYS_GAME_CLEAR')
_TS, _TE, _TL = val('TRAINER_FLAGS_START', 'TRAINER_FLAGS_EXT_START', 'TRAINER_FLAGS_LEGACY_COUNT')
def tflag(trainer):
    i = val(trainer)
    return _TS + i if i < _TL else _TE + i - _TL
def set_badges(kanto, johto):
    for i in range(8):
        command(4 if i < kanto else 5, F_B1 + i)
        command(4 if i < johto else 5, F_JO + i)
def goto(name, x, y, face=None):
    g_, n_ = mapid(name)
    wait_idle(); command(2, g_, n_, x, y)
    t0 = time.time()
    while time.time() - t0 < 40:
        s = S()
        if s['magic'] == 0x4A545354 and s['group'] == g_ and s['num'] == n_ and s['idle'] and (s['x'], s['y']) == (x, y): break
        time.sleep(0.4)
    s = wait_idle()
    if face: command(3, FACE[face])
    time.sleep(0.3); return s
DIRS = {'MOVEMENT_TYPE_FACE_DOWN': ('D', 0, 1, 'UP', UP), 'MOVEMENT_TYPE_FACE_UP': ('U', 0, -1, 'DOWN', DOWN),
        'MOVEMENT_TYPE_FACE_LEFT': ('L', -1, 0, 'RIGHT', RIGHT), 'MOVEMENT_TYPE_FACE_RIGHT': ('R', 1, 0, 'LEFT', LEFT)}
def find_obj(mapname, script_sub):
    d = json.load(open(WT + '/data/maps/%s/map.json' % mapname))
    return [o for o in d['object_events'] if script_sub in o['script']][0]
def approach(mapname, obj):
    """Pick a start tile on the trainer's facing line just outside its sight range, with a clear straight path."""
    _, dx, dy, face, key = DIRS[obj['movement_type']]
    sight = int(obj['trainer_sight_or_berry_tree_id'])
    for dist in range(sight + 1, 0, -1):
        if all(tile(mapname, obj['x'] + dx * k, obj['y'] + dy * k) == 0 for k in range(1, dist + 1)):
            return obj['x'] + dx * dist, obj['y'] + dy * dist, face, key, dist, sight
    raise RuntimeError('no clear approach for %s' % obj['script'])
def fight(mapname, script_sub, trainer, badges_k, badges_j, hard=False, clear=False, talk=False):
    """Returns (enemy levels at battle start, trigger used)."""
    o = find_obj(mapname, script_sub)
    wait_idle(); command(1)     # fresh Lv100 party every fight: the autopilot's slot-1 move runs out of PP after ~5 battles and the 6th battle never ends
    set_badges(badges_k, badges_j)
    command(5 if not hard else 4, F_HARD); command(5 if not clear else 4, F_CLEAR)
    x, y, face, key, dist, sight = approach(mapname, o)
    tf = tflag(trainer)
    command(4, tf)                     # mark defeated so the warp does not start the sight battle on arrival
    goto(mapname, x, y, face)
    command(5, tf)                     # forget the trainer; the player now provokes it
    how = 'talk'
    if talk or dist <= 1:
        command(3, FACE[face]); tap(A, 0.2)
    else:
        how = 'sight(dist %d, range %d)' % (dist, sight)
        poke(GKEYS, key.to_bytes(2, 'little'))
        t0 = time.time()
        while time.time() - t0 < 25 and not S()['battle']: time.sleep(0.1)
        poke(GKEYS, (0).to_bytes(2, 'little'))
    t0 = time.time(); s = S()
    while not s['battle'] and time.time() - t0 < 40:
        tap(A, 0.2); s = S()
    time.sleep(1.0); s = S()
    ok = s['battle']
    lv = [s['eFirst'][i] for i in range(6) if s['eSp'][i]]
    # finish the battle so the next run starts clean
    autopilot(True)
    t0 = time.time()
    while time.time() - t0 < 120:
        s = S()
        if s['magic'] == 0x4A545354 and s['idle'] and not s['battle']: break
        time.sleep(0.5)
    autopilot(False)
    for _ in range(6): tap(B, 0.2)
    try: wait_idle(timeout=60)
    except Exception as e: log('post-battle not idle:', e)
    return (lv if ok else None), how

# Expectations are derived from the game source (beta 51 ladder), never hard-coded:
#   JOHTO_ACE_BASE (src/johto_core.c), sBadgeLevelCaps (src/pokemon.c), per-location route peaks (src/data/route_peak_table.h).
# A route trainer's whole team shifts by (target - max(own team peak, location-group peak)) -- the group peak, not the team's own peak.
_JC = open(WT + '/src/johto_core.c').read(); _PK = open(WT + '/src/pokemon.c').read()
JOHTO_ACE_BASE = int(re.search(r'#define JOHTO_ACE_BASE\s+(\d+)', _JC).group(1))
JOHTO_GAP = int(re.search(r'#define JOHTO_ROUTE_TRAINER_GAP\s+(\d+)', _JC).group(1))
KANTO_GAP = int(re.search(r'#define KANTO_ROUTE_TRAINER_GAP\s+(\d+)', _JC).group(1))
KANTO_CAPS = [int(x) for x in re.search(r'sBadgeLevelCaps\[NUM_BADGES \+ 1\] = \{([^}]*)\}', _PK).group(1).split(',')]
PEAKS = dict((a, int(b)) for a, b in re.findall(r'\{(TRAINER_\w+), (\d+)\}', open(WT + '/src/data/route_peak_table.h').read()))
def _shift(trainer, t):
    lv = tr[trainer][1]; own = max(lv); pk = max(own, PEAKS.get(trainer, own))
    return [max(2, min(100, l + t - pk)) for l in lv]
def expect_johto(trainer, jb):
    return _shift(trainer, JOHTO_ACE_BASE + jb + 1 - JOHTO_GAP)
def expect_kanto(trainer, kb):
    lv = tr[trainer][1]
    if kb < 2: return list(lv)
    # Kanto route mons are floored at their own data level (scaling only raises)
    return [max(a, b) for a, b in zip(_shift(trainer, KANTO_CAPS[kb] - KANTO_GAP), lv)]

def main():
    jt.start(); log('booting...'); boot()
    command(1)   # test party (Lv100)
    try:
        # ---- Johto route trainers, 0 and 3 Johto badges (Kanto badges all earned, postgame)
        for (mp, sub, tc) in (('Route36', 'Schoolboy', 'TRAINER_JR_ALAN'),):
            for jb in (0, 3):
                lv, how = fight(mp, sub, tc, 8, jb, clear=True)
                exp = expect_johto(tc, jb)
                check('johto_%s_%dbadges' % (tc[11:].lower(), jb), lv == exp, '%s via %s: got %s expected %s (raw %s)' % (tc, how, lv, exp, tr[tc][1]))
        # ---- Kanto route trainers at 2 badge counts (+ 1 badge = unchanged)
        for (mp, sub, tc) in (('Route6', 'Keigo', 'TRAINER_BUG_CATCHER_KEIGO'), ('Route6', 'Elijah', 'TRAINER_BUG_CATCHER_ELIJAH')):
            for kb in (1, 2, 5):
                lv, how = fight(mp, sub, tc, kb, 0)
                exp = expect_kanto(tc, kb)
                check('kanto_%s_%dbadges' % (sub.lower(), kb), lv == exp, '%s via %s: got %s expected %s (raw %s)' % (tc, how, lv, exp, tr[tc][1]))
        # ---- Hard Mode: never above the level cap (0 Kanto badges -> cap 12, Johto trainer would be 58)
        lv, how = fight('Route30', 'Mikey', 'TRAINER_JR_MIKEY', 0, 0, hard=True)
        command(15, val('TRAINER_JR_MIKEY')); r = S()['res']
        check('hardmode_clamp', lv is not None and max(lv) <= r[1], 'got %s, GetLevelCap=%d, kanto badges=%d' % (lv, r[1], r[0]))
        command(5, F_HARD)
    finally:
        jt.stop()
    bad = [k for k, v in RES.items() if not v['ok']]
    log('DONE %d checks, %d failed %s' % (len(RES), len(bad), bad))
main()
