"""rocket2 acceptance run (fled Rockets + Five Island shipping log), headless mGBA through the gJT hook.
Usage: python3 run_rocket2.py [static parties hidden battles log rando walk shots ...]   (default: all)   PORT env = mGBA port (default 2381).
Every expectation is derived from the game source in the clone (trainer data, route_peak_table.h, johto_core.c constants, map.json, rocket2.inc).
Evidence: H/results_<TAG>.json, H/jt.log, screenshots in H/shots/."""
import re, glob, json
from ht import *
import jt, atexit
atexit.register(jt.stop)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rocket2_walk as RW
from PIL import Image

WHICH = sys.argv[1:] or ['static', 'parties', 'hidden', 'battles', 'log', 'rando', 'walk', 'shots']
SHOTS = H + '/shots'
os.makedirs(SHOTS, exist_ok=True)
CLN = jt.CL

# ---------------------------------------------------------------- expectations parsed from the source
JC = open(CLN + '/src/johto_core.c').read()
def defn(name): return int(re.search(r'#define %s\s+(\d+)' % name, JC).group(1))
JOHTO_BASE, ROUTE_GAP = defn('JOHTO_ACE_BASE'), defn('JOHTO_ROUTE_TRAINER_GAP')
TRH = ''.join(open(p).read() for p in glob.glob(CLN + '/src/data/trainers*.h'))
PTH = ''.join(open(p).read() for p in glob.glob(CLN + '/src/data/trainer_parties*.h'))
PEAKS = dict((a, int(b)) for a, b in re.findall(r'\{(TRAINER_\w+), (\d+)\}', open(CLN + '/src/data/route_peak_table.h').read()))
INC = open(CLN + '/data/scripts/rocket2.inc').read()
def party(tc):
    m = re.search(r'\[%s\]\s*=\s*\{(.*?)\n    \},' % tc, TRH, re.S)
    sym_ = re.search(r'\.party\s*=\s*\w+\((\w+)\)', m.group(1)).group(1)
    blk = re.search(r'%s\[\]\s*=\s*\{(.*?)\n\};' % sym_, PTH, re.S).group(1)
    return [(int(l), sp) for l, sp in re.findall(r'\.lvl\s*=\s*(\d+),\s*\.species\s*=\s*(SPECIES_\w+)', blk)]
def exp_levels(tc, badges):
    lv = [l for l, _ in party(tc)]
    target = JOHTO_BASE + badges + 1 - ROUTE_GAP
    d = target - max(max(lv), PEAKS.get(tc, max(lv)))
    return [max(2, min(100, l + d)) for l in lv]
def text_of(label):
    m = re.search(r'^%s:\n((?:\t\.string "[^\n]*\n)+)' % re.escape(label), INC, re.M)
    s = ''.join(re.findall(r'\.string "(.*)"', m.group(1)))
    return s.replace('$', '')
def norm(s):
    return re.sub(r'[^A-Za-z]', '', re.sub(r'\\[nlp]', ' ', s) if '\\' in s else s)

TR = []   # one dict per trainer
for m in sorted(glob.glob(CLN + '/data/maps/*/map.json')):
    d = json.load(open(m))
    for o in d['object_events']:
        sc = o.get('script', '')
        if sc.startswith('Rocket2_EventScript_'):
            tc = re.search(r'^%s::\n\ttrainerbattle_single (TRAINER_\w+)' % sc, INC, re.M).group(1)
            DIRN = {'FACE_UP': (0, -1), 'FACE_DOWN': (0, 1), 'FACE_LEFT': (-1, 0), 'FACE_RIGHT': (1, 0)}
            dx, dy = DIRN[o['movement_type'].replace('MOVEMENT_TYPE_', '')]
            TR.append(dict(map=d['name'], x=o['x'], y=o['y'], dx=dx, dy=dy, sight=int(o['trainer_sight_or_berry_tree_id']), script=sc,
                           tc=tc, id=val(tc), party=party(tc), seen=text_of(sc + '_Text_Seen'), beaten=text_of(sc + '_Text_Beaten'),
                           after=text_of(sc + '_Text_After'), gfx=o['graphics_id'], flag=o['flag']))
TR.sort(key=lambda t: t['id'])
AREA = lambda t: 'Well' if t['map'].startswith('SlowpokeWell') else 'Underground'
log('rocket2 trainers: %d' % len(TR), [(t['id'], t['map'], t['x'], t['y']) for t in TR])
MAPS = sorted({t['map'] for t in TR})
FLEDFLAG = val('FLAG_HIDE_FLED_ROCKETS'); CLEARED = val('FLAG_DEFEATED_ROCKETS_IN_WAREHOUSE'); HIDE_WH = val('FLAG_HIDE_FIVE_ISLAND_ROCKETS')
JF = val('FLAG_BADGE_JOHTO_FIRST')
KB = ['FLAG_BADGE0%d_GET' % i for i in range(1, 9)]

def hold(key, secs):
    poke(jt.GKEYS, key.to_bytes(2, 'little')); time.sleep(secs); poke(jt.GKEYS, b'\0\0')
def badges(n):
    for i in range(8): (setflag if i < n else clrflag)(JF + i)
def snap(path, tries=8):
    """screenshot that is not (nearly) black: the fade-in takes a few seconds in the headless build"""
    for k in range(tries):
        shot(path)
        im = Image.open(path).convert('RGB')
        nb = sum(1 for p in im.getdata() if p != (0, 0, 0))
        if nb > 20000: return nb
        time.sleep(1.5)
    return nb
def sv4n(): return norm(sv4())
def walkable(name, x, y):
    mj, W, Hh, walk, beh = RW.load(name)
    return walk.get((x, y), False)
def engage_tile(t, k=2):
    for kk in (k, 1):
        x, y = t['x'] + t['dx'] * kk, t['y'] + t['dy'] * kk
        if walkable(t['map'], x, y): return x, y
    raise RuntimeError('no sight tile for %s' % t['script'])
OPP = {(0, -1): 'DOWN', (0, 1): 'UP', (-1, 0): 'RIGHT', (1, 0): 'LEFT'}
TOWARD = {(0, -1): UP, (0, 1): DOWN, (-1, 0): LEFT, (1, 0): RIGHT}
GHELD = None
def enc(text):
    rev = {}
    for k, v in jt._CM.items(): rev.setdefault(v, k)
    out = []
    for c in text:
        if c not in rev: break      # unmapped glyph (apostrophe etc.): hold on the prefix before it
        out.append(rev[c])
    return out
def set_hold(text):
    global GHELD
    plain = re.split(r'\\[nlp]', text)[0]
    b = bytes(enc(plain)[:10]) + b'\xff'
    poke(sym('gJTHold'), b.ljust(12, b'\xff'))
def clear_hold(): poke(sym('gJTHold'), bytes(12))
def held(): return peek(sym('gJTHeld'), 1)[0]

# ---------------------------------------------------------------- phases
def phase_static():
    ids = [t['id'] for t in TR]
    check('static_count', len(TR) == 11 and len(set(ids)) == 11, '%d trainers, ids %s' % (len(TR), ids))
    check('static_id_range', min(ids) >= 2539 and max(ids) <= 2815 and not any(2523 <= i <= 2538 for i in ids), 'min %d max %d (2523-2538 reserved, <=2815)' % (min(ids), max(ids)))
    mx = int(re.search(r'define TRAINER_ROCKET2_COUNT_END\s+(\d+)', open(CLN + '/include/constants/opponents_rocket2.h').read()).group(1))
    hdr = open(CLN + '/include/constants/opponents.h').read()
    check('static_max_pad', 'MAX_TRAINERS_COUNT                       (TRAINER_ROCKET2_COUNT_END + 1)' in hdr and mx == max(ids) + 1, 'COUNT_END %d, pad entry at COUNT_END' % mx)
    check('static_class', all(re.search(r'\[%s\]\s*=\s*\{\s*\.trainerClass = TRAINER_CLASS_TEAM_ROCKET' % t['tc'], TRH) for t in TR), 'all TEAM_ROCKET class (non-boss => RCAT_TRAINER under the randomizer)')
    check('static_flag_ext', FLEDFLAG - val('FLAG_BADGE_JOHTO_ZEPHYR') == 2030, 'FLAG_HIDE_FLED_ROCKETS = EXT_GENERAL(2030) (FLAG_BADGE_JOHTO_ZEPHYR is EXT_GENERAL(0))')
    # reachability (static BFS over collision + water, trainers as obstacles)
    for name in MAPS:
        mj, W, Hh, walk, beh = RW.load(name)
        ws = [(w['x'], w['y']) for w in mj['warp_events']]
        for w in ws: walk[w] = True
        mine = {(t['x'], t['y']) for t in TR if t['map'] == name}
        old_objs = {(o['x'], o['y']) for o in mj['object_events'] if not o.get('script', '').startswith('Rocket2_')}
        ok_tiles = all(walk.get(c, False) and c not in ws and c not in old_objs for c in mine)
        check('static_tiles_%s' % name, ok_tiles, 'trainer tiles walkable, off warps, off other objects: %s' % sorted(mine))
        res = []
        for a in range(len(ws)):
            before = RW.bfs(walk, W, Hh, ws[a], old_objs - set(ws))
            after = RW.bfs(walk, W, Hh, ws[a], (old_objs | mine) - set(ws))
            lost = [w for w in ws if w in before and w not in after]
            res.append(lost)
            # every walkable tile that was reachable stays reachable except the trainer tiles themselves (no region is sealed off)
            sealed = [c for c in before if c in walk and c not in after and c not in mine]
            if sealed: res.append(('sealed', sealed[:5]))
        check('static_reach_%s' % name, not any(res), 'warps %s: none lost, no sealed pocket (%s)' % (ws, res))
        # sight lines see a walkable tile
        for t in [t for t in TR if t['map'] == name]:
            sees = walk.get((t['x'] + t['dx'], t['y'] + t['dy']), False)
            check('static_sight_%s' % t['script'], sees, 'faces a walkable tile (%d,%d) sight %d' % (t['x'] + t['dx'], t['y'] + t['dy'], t['sight']))

def build_party(tid):
    command(60, tid); r = S()['res']; n = r[6]
    lv = r[:n]
    command(63); sp = S()['res'][:n]
    return lv, sp

def phase_parties():
    command(14, 0)
    for nb in (0, 3, 8):
        badges(nb)
        for t in TR:
            lv, sp = build_party(t['id'])
            exl = exp_levels(t['tc'], nb)
            exs = [val(s) for _, s in t['party']]
            check('party_%s_b%d' % (t['script'][len('Rocket2_EventScript_'):], nb), lv == exl and sp == exs, 'levels %s (expect %s) species %s (expect %s)' % (lv, exl, sp, exs))
    badges(0)
    # sanity: the area's top mon (leader ace) is exactly route target at 0/8 badges
    for nb in (0, 8):
        badges(nb)
        for area in ('Well', 'Underground'):
            top = max(max(build_party(t['id'])[0]) for t in TR if AREA(t) == area)
            check('party_top_%s_b%d' % (area, nb), top == JOHTO_BASE + nb + 1 - ROUTE_GAP, 'area top %d (route target %d)' % (top, JOHTO_BASE + nb + 1 - ROUTE_GAP))
    badges(0)

def live_tiles_in(name):
    return live_objs()

def phase_hidden():
    clrflag(CLEARED)
    for name in MAPS:
        ts = [t for t in TR if t['map'] == name]
        # park the player on a tile that none of the trainers sees: use a warp-adjacent tile (arrival), the scene may fire when shown
        mj = json.load(open(CLN + '/data/maps/%s/map.json' % name))
        w = mj['warp_events'][0]
        clrflag(CLEARED); goto(name, w['x'], w['y'])
        time.sleep(0.8)
        tiles = live_objs(); n_hidden = len(tiles)
        check('hidden_before_clear_%s' % name, not any((t['x'], t['y']) in tiles for t in ts) and flag('FLAG_HIDE_FLED_ROCKETS') == 1, 'warehouse not cleared: trainer tiles empty, hide flag %d, %d other objects' % (flag('FLAG_HIDE_FLED_ROCKETS'), n_hidden))
        setflag(CLEARED); goto(name, w['x'], w['y'])
        time.sleep(0.8)
        s = S()
        if s['battle'] or s['script']: settle_scene()
        n_shown = len(live_objs())    # live positions + objects only spawn near the camera: count the trainers that start inside the view
        near = [t for t in ts if abs(t['x'] - w['x']) <= 6 and abs(t['y'] - w['y']) <= 4]
        check('shown_after_clear_%s' % name, flag('FLAG_HIDE_FLED_ROCKETS') == 0 and n_shown - n_hidden >= len(near) and (n_shown > n_hidden or not near),
              'warehouse cleared: hide flag %d, %d -> %d active objects (%d trainers start in view of the arrival tile)' % (flag('FLAG_HIDE_FLED_ROCKETS'), n_hidden, n_shown, len(near)))

def settle_scene(timeout=240):
    """advance any sight scene / battle until the field is idle again"""
    keys_on(); t0 = time.time(); k = 0
    while time.time() - t0 < timeout:
        s = S()
        if s['idle'] and not s['battle']:
            k += 1
            if k >= 5: break
        else: k = 0
        tap(A, 0.12)
    keys_off()

def engage(t, shotprefix=None, nbadges=3):
    """fight trainer t from a sight tile; returns dict(seen_ok, enemy species, first levels, defeat captured)"""
    badges(nbadges); setflag(CLEARED); command(14, t['id'])
    tx, ty = engage_tile(t)
    out = dict(intro=False, sp=[], lv=[], defeat=False)
    clear_hold()
    goto(t['map'], tx, ty, OPP[(t['dx'], t['dy'])])
    t0 = time.time(); arrived = time.time(); want = norm(t['seen'])[:14]
    while time.time() - t0 < 90:
        s = S()
        if s['battle']: break
        if s['script']:
            if not out['intro'] and norm(sv4())[:14] == want:
                out['intro'] = True
                if shotprefix: time.sleep(1.4); snap('%s_intro.png' % shotprefix)
            tap(A, 0.2)
        elif s['idle'] and time.time() - arrived > 3.0:
            hold(TOWARD[(t['dx'], t['dy'])], 0.3)    # sight scene did not fire on arrival: step toward the trainer
            arrived = time.time()
        else:
            time.sleep(0.2)
    s = S()
    if not s['battle']: return out
    time.sleep(1.2); s = S()
    n = len(t['party'])
    out['sp'] = s['eSp'][:n]; out['lv'] = s['eFirst'][:n]
    set_hold(t['beaten']); autopilot(True)
    t0 = time.time()
    while time.time() - t0 < 300:
        s = S()
        if held() and not out['defeat']:
            out['defeat'] = True
            if shotprefix: time.sleep(1.2); snap('%s_defeat.png' % shotprefix)
            clear_hold()
        if not s['battle'] and s['idle']: break
        if not s['battle']: tap(A, 0.15)
        else: time.sleep(0.25)
    autopilot(False); clear_hold()
    settle_scene()
    return out

def phase_battles():
    first_of_area = {}
    for t in TR: first_of_area.setdefault(AREA(t), t['id'])
    for t in TR:
        key = t['script'][len('Rocket2_EventScript_'):]
        if key in os.environ.get('SKIP', '').split(','): continue
        nb = 3
        prefix = None
        if t['id'] == first_of_area[AREA(t)] or 'Leader' in key:
            prefix = '%s/battle_%s' % (SHOTS, key)
        o = engage(t, prefix, nb)
        exs = [val(s) for _, s in t['party']]; exl = exp_levels(t['tc'], nb)
        check('battle_starts_%s' % key, o['sp'] != [], 'battle began')
        check('battle_team_%s' % key, o['sp'] == exs and o['lv'] == exl, 'species %s levels %s (expect %s %s)' % (o['sp'], o['lv'], exs, exl))
        check('battle_intro_%s' % key, o['intro'], 'sight-scene intro text matched')
        if prefix: check('battle_defeat_text_%s' % key, o['defeat'], 'defeat speech seen in battle')
        for _ in range(6):      # a pre-existing scientist may spot the player where the fight ended: let that scene finish first
            if S()['idle'] and not S()['battle'] and not S()['script']: break
            settle_scene()
        check('battle_flag_%s' % key, tflag(t['id']) == 1, 'trainer defeated flag set')
        # post-battle: talk from the front, and no second battle from the sight tile
        hx, hy = t['x'] + t['dx'], t['y'] + t['dy']
        goto(t['map'], hx, hy, OPP[(t['dx'], t['dy'])]); tap(A, 0.3); time.sleep(1.0)
        ok = norm(sv4())[:14] == norm(t['after'])[:14]
        if prefix and ok: snap('%s_after.png' % prefix)
        settle_scene()
        check('battle_after_text_%s' % key, ok, 'post-battle text')
        tx, ty = engage_tile(t)
        goto(t['map'], tx, ty, OPP[(t['dx'], t['dy'])]); time.sleep(2.5)
        check('battle_no_rematch_%s' % key, not S()['battle'] and not S()['script'], 'defeated trainer does not re-trigger')

def phase_log():
    setflag(HIDE_WH)
    clrflag(CLEARED); goto('FiveIsland_RocketWarehouse', 27, 12, 'UP'); tap(A, 0.3); time.sleep(1.2)
    t1 = sv4(); ok1 = norm(t1).startswith('Shippingpapersarepiled')
    check('log_before_clear', ok1, 'warehouse not cleared: %s' % t1[:40].replace('\n', ' '))
    settle_scene()
    setflag(CLEARED); goto('FiveIsland_RocketWarehouse', 27, 12, 'UP'); tap(A, 0.3); time.sleep(1.8)
    t2 = norm(sv4())
    check('log_after_clear_text', t2.startswith('ASHIPPINGLOGlies') and 'GOLDENRODCITY' in t2 and 'UNDERGROUNDSTORAGE' in t2 and 'MAHOGANYTOWN' in t2 and 'SHOP' in t2, t2[:120])
    snap('%s/shipping_log_page1.png' % SHOTS)
    tap(A, 0.3); time.sleep(1.8); snap('%s/shipping_log_page2.png' % SHOTS)
    tap(A, 0.3); time.sleep(1.8); snap('%s/shipping_log_page3.png' % SHOTS)
    tap(A, 0.3); time.sleep(1.8); snap('%s/shipping_log_page4.png' % SHOTS)
    tap(A, 0.3); time.sleep(1.8); snap('%s/shipping_log_page5.png' % SHOTS)
    settle_scene()
    # the PC next to it still reads its own text
    goto('FiveIsland_RocketWarehouse', 25, 11, 'RIGHT'); tap(A, 0.3); time.sleep(1.2)
    check('log_pc_unchanged', norm(sv4()).startswith('Areportwithgraphs'), norm(sv4())[:40])
    settle_scene(); clrflag(HIDE_WH)

def phase_rando():
    V = lambda n: int(n, 16)
    badges(3)
    base = {}
    for t in TR: base[t['id']] = build_party(t['id'])[1]
    command(10, 0x408E, 2 | 256); command(10, 0x408C, 0x1234); command(10, 0x408D, 0x00AB)    # TRAINERS + PER_SLOT, seed
    changed = 0; stable = 0; valid = 0
    for t in TR:
        a = build_party(t['id'])[1]; b = build_party(t['id'])[1]
        stable += (a == b); valid += all(0 < x < 1500 for x in a); changed += (a != base[t['id']])
    check('rando_trainers_remap', changed >= 9 and valid == len(TR) and stable == len(TR), '%d/%d parties changed, %d/%d valid species, %d/%d stable per slot' % (changed, len(TR), valid, len(TR), stable, len(TR)))
    command(10, 0x408E, 0); command(10, 0x408C, 0); command(10, 0x408D, 0)
    again = {t['id']: build_party(t['id'])[1] for t in TR}
    check('rando_off_restores', again == base, 'randomizer off: vanilla species again')

def phase_walk():
    """live walk from the entry warp to every other warp with the trainers present (sight scenes + battles resolved by the autopilot)"""
    setflag(CLEARED); badges(3)
    plan = [('SlowpokeWell_B2F', 0, 0),   # B1F is water-gated (Surf), a foot walk is not meaningful there; its reachability is the static phase
             ('GoldenrodCity_UndergroundStorage', 0, 1),   # Switches: the vanilla shutter puzzle gates the far warp, covered by static + battles
            
            ('GoldenrodCity_UndergroundTunnel', 0, 2), ('GoldenrodCity_UndergroundTunnel', 0, 1)]
    for name, a, b in plan:
        for t in TR: command(14, t['id'])
        mj = json.load(open(CLN + '/data/maps/%s/map.json' % name)); ws = mj['warp_events']
        if name == 'SlowpokeWell_B2F':
            # arrive on the stairs tile and walk back onto it after the ambush
            goto(name, ws[0]['x'], ws[0]['y'], None); settle_scene()
            ok, info = walk_to(name, (ws[0]['x'] + 1, ws[0]['y'] + 1), blocked=live_objs)
            ok2, info2 = walk_to(name, (ws[0]['x'], ws[0]['y']), blocked=live_objs)
            check('walk_%s_stairs' % name, ok and ok2 and S()['num'] != 0, '%s | %s' % (info, info2))
            continue
        goto(name, ws[a]['x'], ws[a]['y'], None); settle_scene()
        keys_on()
        ok, info = walk_to(name, (ws[b]['x'], ws[b]['y']), blocked=live_objs, maxsteps=500)
        keys_off(); settle_scene()
        check('walk_%s_w%d_to_w%d' % (name, a, b), ok, info)
        done = [t['script'] for t in TR if t['map'] == name and tflag(t['id'])]
        log('walk %s: %d/%d trainers fought on the way' % (name, len(done), len([t for t in TR if t['map'] == name])))

def phase_shots():
    setflag(CLEARED); badges(3)
    for t in TR: command(14, t['id'])
    for name in MAPS:
        ts = [t for t in TR if t['map'] == name]
        mj, W, Hh, walk, beh = RW.load(name)
        for t in ts:
            key = t['script'][len('Rocket2_EventScript_'):]
            best = None
            for dx in (-3, -2, 2, 3):
                for dy in (-2, 2, -3, 3, 0):
                    c = (t['x'] + dx, t['y'] + dy)
                    if not walk.get(c): continue
                    # outside every sight line of every trainer on the map
                    seen = False
                    for u in ts:
                        for k in range(1, u['sight'] + 1):
                            if (u['x'] + u['dx'] * k, u['y'] + u['dy'] * k) == c: seen = True
                    if not seen and best is None: best = c
            if best is None: best = (t['x'] - t['dx'] * 3, t['y'] - t['dy'] * 3)
            goto(name, best[0], best[1], None); time.sleep(0.5)
            if S()['battle'] or S()['script']: settle_scene()
            nb = snap('%s/map_%s_%s.png' % (SHOTS, name, key))
            check('shot_%s_%s' % (name, key), nb > 20000, '%d non-black px' % nb)
            for tt in TR: command(14, tt['id'])

if __name__ == '__main__':
    jt.start(int(os.environ.get('PORT', '2381'))); boot(); command(1); time.sleep(1)
    for p in WHICH:
        try:
            globals()['phase_' + p]()
        except Exception as e:
            import traceback; traceback.print_exc()
            check('phase_%s_crashed' % p, False, repr(e)[:300])
    bad = [k for k, v in RES.items() if not v['ok']]
    log('DONE: %d checks, %d failed %s' % (len(RES), len(bad), bad))
