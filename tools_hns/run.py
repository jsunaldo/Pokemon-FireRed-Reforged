import sys, time, struct, json, subprocess, os, shutil
sys.path.insert(0, '/private/tmp/claude-501/-Users-jsun-Library-CloudStorage-Dropbox-Claude/8057a47b-98a9-4ded-a7e7-bc7717d74870/scratchpad/jm')
from drive import *

CHECK = []   # (name, ok, detail)
def check(name, ok, detail=''):
    CHECK.append((name, bool(ok), detail)); log('CHECK', 'PASS' if ok else 'FAIL', name, detail)

def boot():
    subprocess.run(['pkill', '-f', 'mGBA -g'])
    time.sleep(1)
    shutil.copy('/private/tmp/frl-shotrun/legend.sav.orig', '/private/tmp/claude-501/-Users-jsun-Library-CloudStorage-Dropbox-Claude/8057a47b-98a9-4ded-a7e7-bc7717d74870/scratchpad/jm/hns.sav')
    subprocess.Popen(['/Applications/mGBA.app/Contents/MacOS/mGBA', '-g', 'hns.gba'], cwd='/private/tmp/claude-501/-Users-jsun-Library-CloudStorage-Dropbox-Claude/8057a47b-98a9-4ded-a7e7-bc7717d74870/scratchpad/jm',
                     stdout=open('/private/tmp/claude-501/-Users-jsun-Library-CloudStorage-Dropbox-Claude/8057a47b-98a9-4ded-a7e7-bc7717d74870/scratchpad/jm/mgba.out', 'w'), stderr=subprocess.STDOUT)
    time.sleep(4)
    e = Emu()
    for i in range(80):
        s = e.snap()
        if s['ow']: break
        e.press(A)
    else:
        raise RuntimeError('never reached overworld')
    for _ in range(8): e.press(B)
    time.sleep(2)
    for _ in range(4): e.press(B)
    e.wait_idle(60, 120)
    log('booted', e.snap())
    return e

def grid_check(e, mapname, jm, G):
    """Compare the ROM's live metatile attributes (VMap + tileset tables read from the running game) with the converted files."""
    MH = sym('gMapHeader'); VMAP = sym('VMap')
    for _ in range(20):
        W, H, ptr = struct.unpack('<iiI', e.peek(VMAP, 12))
        lay = struct.unpack('<I', e.peek(MH, 4))[0]
        w, h, _, _, prim, sec = struct.unpack('<iiIIII', e.peek(lay, 24))
        if W == w + 15 and H == h + 14: break
        time.sleep(0.4)
    raw = e.peek(ptr, W * H * 2)
    pa = struct.unpack('<I', e.peek(prim + 0x14, 4))[0]; sa = struct.unpack('<I', e.peek(sec + 0x14, 4))[0]
    pattr = e.peek(pa, 640 * 4); sattr = e.peek(sa, 384 * 4)
    bad = 0; n = 0
    for y in range(h):
        for x in range(w):
            m = struct.unpack_from('<H', raw, ((y + 7) * W + x + 7) * 2)[0]
            mid = m & 0x3FF
            at = struct.unpack_from('<I', pattr, mid * 4)[0] if mid < 640 else struct.unpack_from('<I', sattr, (mid - 640) * 4)[0]
            exp = G[(x, y)]
            got = ((m >> 10) & 3, at & 0x1FF, (at >> 24) & 7, m >> 12)
            n += 1
            if got != exp: bad += 1; log('   grid mismatch', (x, y), got, exp)
    check('ROM live grid == converted files (%s: collision, behavior, encounter bits, elevation)' % mapname, bad == 0, '%d blocks, %d mismatches' % (n, bad))

def walk_to(e, G, target, adj=False, stop_on_map_change=True, max_iter=40, avoid_warps=()):
    start_map = e.snap()['num']
    for _ in range(max_iter):
        p = e.pos(); objs = {(x, y) for _, x, y in e.objects()}
        blocked = set(objs) | set(avoid_warps)
        blocked.discard(target)
        goals = [(target[0] + dx, target[1] + dy) for dx, dy in DV.values()] if adj else [target]
        goals = [g for g in goals if g in G and not G[g][0] and g not in objs]
        if p in goals: return p
        path = bfs(G, p, goals, blocked)
        if path is None:
            log('   no path', p, '->', target); return None
        for d in path:
            before = e.pos()
            if e.facing() != FACE[d]: e.press(DK[d])
            e.press(DK[d]); time.sleep(0.25)
            s = e.wait_idle(6, 10)
            if s is None or s['num'] != start_map or s['battle']: return 'interrupt'
            if e.pos() == before:
                log('   blocked at', before, d); break
    return None

def step(e, d):
    before = e.pos()
    if e.facing() != FACE[d]: e.press(DK[d])
    e.press(DK[d]); time.sleep(0.3); e.wait_idle(6, 10)
    return before, e.pos()

def read_text(e):
    SV4 = sym('gStringVar4'); cm = {}
    for l in open(str(FRW / 'charmap.txt'), encoding='utf-8'):
        import re
        m = re.match(r"'(.)'\s*=\s*([0-9A-Fa-f]{2})$", l.strip())
        if m: cm.setdefault(int(m.group(2), 16), m.group(1))
    out = ''
    for c in e.peek(SV4, 200):
        if c == 0xFF: break
        out += cm.get(c, '?' if c != 0xFE else '/')
    return out

def talk(e, G, objpos=None, sign=None, label='npc'):
    """Walk next to an object (or the tile in front of a sign), face it, press A, grab the text."""
    for attempt in range(4):
        if sign:
            tgt = sign
        else:
            objs = e.objects()
            tgt = min(((x, y) for _, x, y in objs), key=lambda p: abs(p[0] - objpos[0]) + abs(p[1] - objpos[1]))
        r = walk_to(e, G, tgt, adj=True)
        if r is None or r == 'interrupt': continue
        px, py = e.pos()
        dx, dy = tgt[0] - px, tgt[1] - py
        if abs(dx) + abs(dy) != 1: continue
        d = {(0, -1): 'U', (0, 1): 'D', (-1, 0): 'L', (1, 0): 'R'}[(dx, dy)]
        if e.facing() != FACE[d]: e.press(DK[d])
        e.press(A); 
        for _ in range(25):
            time.sleep(0.2)
            s = e.snap()
            if s['script'] or s['locked'] and not s['idle']: break
        time.sleep(1.2)
        s = e.snap()
        if s['script'] or s['locked']:
            txt = read_text(e)
            e.shot(label)
            for _ in range(8):
                e.press(A); time.sleep(0.5)
                if e.snap()['idle']: break
            e.wait_idle(10, 20)
            return txt
    return None
