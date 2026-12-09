"""Hoenn-trainers emulator tests on top of jt.py (mGBA GDB stub, port 2351)."""
import sys, time, json, struct, os, collections, subprocess, re
H = '/private/tmp/claude-501/-Users-jsun-Library-CloudStorage-Dropbox-Claude/8057a47b-98a9-4ded-a7e7-bc7717d74870/scratchpad/thill_h'
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import jt
from jt import *
WT = jt.WT

from consts import val
os.chdir(WT)
RES = {}
def check(name, ok, detail=''):
    RES[name] = {'ok': bool(ok), 'detail': detail}
    log('%s %s %s' % ('PASS' if ok else 'FAIL', name, detail))
    json.dump(RES, open(H + '/results_%s.json' % os.environ.get('TAG','main'), 'w'), indent=1)
def mname(s): return mapname(s['group'], s['num'])
def settle(timeout=150, need=6):
    """A-mash trailing dialogue until the field has been idle (no script, no battle) for `need` consecutive reads"""
    t0 = time.time(); k = 0
    while time.time() - t0 < timeout:
        s = S()
        if s['magic'] == 0x4A545354 and s['idle'] and not s['battle']:
            k += 1
            if k >= need: return s
            time.sleep(0.2)
        else:
            k = 0; tap(B if int(time.time() * 2) % 2 else A, 0.15)
    s = S()
    raise RuntimeError('settle timeout: map=%s pos=(%d,%d) idle=%s script=%s battle=%s' % (mapname(s['group'], s['num']), s['x'], s['y'], s['idle'], s['script'], s['battle']))
def goto(name, x, y, face=None):
    g_, n_ = mapid(name)
    settle(); command(2, g_, n_, x, y)
    t0 = time.time()
    while time.time() - t0 < 40:
        s = S()
        if s['magic'] == 0x4A545354 and s['group'] == g_ and s['num'] == n_ and s['idle'] and (s['x'], s['y']) == (x, y): break
        time.sleep(0.4)
    t1 = time.time()
    while time.time() - t1 < 6:            # a trainer in sight starts its scene on arrival: do not wait for idle forever
        s = S()
        if s['idle'] or s['battle'] or s['script']: break
        time.sleep(0.2)
    s = S()
    if face and s['idle']: command(3, FACE[face])
    time.sleep(0.3); return S()
def flag(f): command(11, val(f), 0); return S()['res'][0]
def setflag(f): command(4, val(f) if isinstance(f, str) else f)
def clrflag(f): command(5, val(f) if isinstance(f, str) else f)
def tflag(tid):          # trainer defeated flag
    command(17, tid); return S()['res'][2]
def hoenn_info(tid=0):
    command(17, tid); r = S()['res']; return dict(badges=r[0], cap=r[1], tflag=r[2], tier3=r[3])
BADGES = ['FLAG_BADGE_HOENN_' + n for n in 'STONE KNUCKLE DYNAMO HEAT BALANCE FEATHER MIND RAIN'.split()]
def set_badges(n, which=None):
    idx = which if which is not None else list(range(n))
    for i, b in enumerate(BADGES):
        (setflag if i in idx else clrflag)(b)
def keys_on(): autopilot(True)
def keys_off(): autopilot(False)

# ---- live map grid (VMap)
VMAP = sym('VMap')
def grid():
    b = peek(VMAP, 12); xs, ys, ptr = struct.unpack('<iiI', b)
    raw = b''.join(peek(ptr + o, min(128, xs * ys * 2 - o)) for o in range(0, xs * ys * 2, 128))
    return xs, ys, struct.unpack('<%dH' % (xs * ys), raw)
def blk(g, x, y):
    xs, ys, d = g
    X, Y = x + 7, y + 7
    if X < 0 or Y < 0 or X >= xs or Y >= ys: return 0x3FF
    return d[Y * xs + X]
def passable(g, x, y):
    v = blk(g, x, y)
    return v != 0x3FF and ((v >> 10) & 3) == 0
KEY = {(1, 0): RIGHT, (-1, 0): LEFT, (0, -1): UP, (0, 1): DOWN}
def bfs(g, start, goal, blocked=(), extra=None, limit=200000):
    """4-neighbour BFS on the live grid. goal may be a tile or a set of tiles (stepping onto it is allowed even if impassable-flagged warp)."""
    goals = set(goal) if not isinstance(goal, tuple) else {goal}
    par = {start: None}; q = collections.deque([start])
    while q:
        c = q.popleft()
        if c in goals:
            path = []
            while par[c]: p, d = par[c]; path.append(d); c = p
            return path[::-1]
        for d in KEY:
            n = (c[0] + d[0], c[1] + d[1])
            if n in par or n in blocked: continue
            ea, eb = blk(g, c[0], c[1]) >> 12, blk(g, n[0], n[1]) >> 12
            if ea != eb and ea not in (0, 15) and eb not in (0, 15) and n not in goals: continue    # elevation mismatch blocks a step (water/ledge levels)
            if n in goals or passable(g, n[0], n[1]):
                par[n] = (c, d); q.append(n)
    return None
def objs_of(name):
    d = json.load(open(WT + '/data/maps/%s/map.json' % name))
    return d
def walk_to(name, goal, blocked=(), maxsteps=400, stop_on_map_change=True):
    """closed-loop live walk to tile `goal` (or a set) on the current map; returns (ok, info)"""
    gm = mapid(name); steps = 0; stuck = 0
    command(10, val('VAR_REPEL_STEP_COUNT'), 250)
    goals = set(goal) if not isinstance(goal, tuple) else {goal}
    t_start = time.time()
    while steps < maxsteps:
        if time.time() - t_start > 420: return False, 'time limit at %s' % ((S()['x'], S()['y']),)
        s = S()
        if (s['group'], s['num']) != gm:
            return True, 'left map -> %s' % mname(s)
        here = (s['x'], s['y'])
        if here in goals: return True, 'on goal %s' % (here,)
        p = bfs(grid(), here, goals, blocked() if callable(blocked) else blocked)
        if not p: return False, 'no path from %s' % (here,)
        tap(KEY[p[0]], 0.4); steps += 1
        t1 = time.time()
        while time.time() - t1 < 150:           # let trainer scenes / dialogue finish (A advances text, autopilot wins battles)
            s3 = S()
            if s3['idle'] and not s3['battle']: break
            tap(A, 0.15)
        s2 = S()
        if (s2['x'], s2['y']) == here and (s2['group'], s2['num']) == gm:
            stuck += 1
            if stuck >= 3: log('stuck dbg', here, 'next', p[:4], 'objs', sorted(live_objs()) if 'live_objs' in globals() else '', 'script', s2['script'], 'idle', s2['idle'])
            if stuck > 8: return False, 'stuck at %s' % (here,)
        else: stuck = 0
    return False, 'step limit'
def mash_until(done, key=A, timeout=120):
    t0 = time.time()
    while time.time() - t0 < timeout:
        s = S()
        if done(s): return s
        tap(key, 0.12)
    raise RuntimeError('mash timeout')
def fight_through(timeout=240):
    """autopilot on, A-mash until the battle is over and the overworld is idle again"""
    keys_on(); t0 = time.time(); seen = False
    while time.time() - t0 < timeout:
        s = S()
        if s['battle']: seen = True
        if seen and not s['battle'] and s['idle']:
            keys_off(); return True
        tap(A, 0.15)
    keys_off(); return False

GOBJ = sym('gObjectEvents')
def live_objs():
    """tiles of every active non-player object event (live positions: trainers walk to the player)"""
    out = set()
    for i in range(1, 16):
        b = peek(GOBJ + i * 0x24, 0x24)
        if b[0] & 1:
            x, y = struct.unpack_from('<hh', b, 0x10)
            out.add((x - 7, y - 7))
    return out

# ---- screenshots rendered from live IO/PAL/VRAM/OAM (+ the scanline-effect WIN0H buffer for flash darkness)
_GPUBUF = None
def gpubuf():
    global _GPUBUF
    if _GPUBUF is None:
        out = subprocess.run(['arm-none-eabi-nm', jt.CL + '/pokefirered_modern.elf'], capture_output=True, text=True).stdout
        _GPUBUF = int(re.search(r'^([0-9a-f]+) b sGpuRegBuffer$', out, re.M).group(1), 16)
    return _GPUBUF
def shot(path):
    import ppu2
    from PIL import Image
    g = jt.g; g.halt()
    try:
        io = bytearray(g.read(0x04000000, 0x60)); pal = g.read(0x05000000, 0x400); vram = g.read(0x06000000, 0x18000); oam = g.read(0x07000000, 0x400)
        # the BG scroll registers are write-only (a debugger read is stale): take them from the game's own shadow buffer (sGpuRegBuffer, same layout)
        buf = g.read(gpubuf(), 0x60)
        io[0x10:0x20] = buf[0x10:0x20]
        io[0x40:0x50] = buf[0x40:0x50]      # window regs (WIN0H/1H/0V/1V, WININ, WINOUT) are write-only too: use the shadow copy
        io[0x00:0x02] = buf[0x00:0x02]      # DISPCNT
        try:
            se = sym('gScanlineEffect'); sb = sym('gScanlineEffectRegBuffers')
            st = g.read(se, 24)    # struct ScanlineEffect: srcBuffers(8) dmaDest(4) dmaControl(4) setFirst(4) srcBuffer(1)
            src = st[20]
            buf = g.read(sb + src * 0x780, 160 * 2)
            win0h = struct.unpack('<160H', buf)
        except Exception:
            win0h = None
        wactive = struct.unpack_from('<H', io, 0)[0] >> 13 & 1
    finally:
        g.go()
    img = ppu2.render(io, pal, vram, oam, win0h if (win0h and any(win0h) and flash_level() != 0) else None)
    img = img.resize((720, 480), Image.NEAREST); img.save(path); return path
def flash_level():
    p = int.from_bytes(peek(sym('gSaveBlock1Ptr'), 4), 'little'); return peek(p + 0x30, 1)[0]
