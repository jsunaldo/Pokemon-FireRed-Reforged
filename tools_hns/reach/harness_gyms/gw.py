"""v3-johto-gyms emulator walks: python3 gw.py azalea|ecruteak|mahogany|cianwood|blackthorn|all  (log: jt.log, results: results.json)"""
import sys, time, json, os
H = '/private/tmp/claude-501/-Users-jsun-Library-CloudStorage-Dropbox-Claude/8057a47b-98a9-4ded-a7e7-bc7717d74870/scratchpad/gyms'
WT = '/Users/jsun/Library/CloudStorage/Dropbox/Claude/FireRed Legacy/wt-gyms'
sys.path.insert(0, H); sys.path.insert(0, WT + '/tools_hns/reach')
import jt
from jt import *
import struct, subprocess
from consts import val
import region_reach as R
from collections import deque
os.chdir(WT)
RES = {}
def check(name, ok, detail=''):
    RES[name] = {'ok': bool(ok), 'detail': detail}
    log('%s %s %s' % ('PASS' if ok else 'FAIL', name, detail))
    json.dump(RES, open(H + '/results.json', 'w'), indent=1)
KEY = {(1, 0): RIGHT, (-1, 0): LEFT, (0, -1): UP, (0, 1): DOWN}
KEYD = {RIGHT: (1, 0), LEFT: (-1, 0), UP: (0, -1), DOWN: (0, 1)}
W = R.World(npcs='block', virtual=[], puzzles=False)
def mapname_of(s): return mapname(s['group'], s['num'])
def cur(): s = S(); return mapname_of(s), (s['x'], s['y'])
def pos(): s = S(); return (s['x'], s['y'])
def settle(timeout=40, quiet=1.2):
    if S()['battle'] or not S()['idle']: clear()
    """wait until idle, no battle, and the position has not changed for `quiet` seconds"""
    t0 = time.time(); last = None; since = time.time()
    while time.time() - t0 < timeout:
        s = S()
        p = (s['group'], s['num'], s['x'], s['y'])
        ok = s['magic'] == 0x4A545354 and s['idle'] and not s['battle']
        if ok and p == last:
            if time.time() - since >= quiet: return s
        else:
            since = time.time()
        last = p if ok else None
        time.sleep(0.2)
    return S()
BATTLES = [0]
def clear(timeout=240):
    """get back to an idle overworld: win battles (autopilot), mash A through trainer speech / dialogue"""
    t0 = time.time(); n = 0
    while time.time() - t0 < timeout:
        s = S()
        if s['magic'] == 0x4A545354 and s['idle'] and not s['battle']:
            n += 1
            if n >= 3: return s
            time.sleep(0.3); continue
        n = 0
        if s['battle']:
            BATTLES[0] += 1
            autopilot(True)
            tb = time.time()
            while S()['battle'] and time.time() - tb < 400: time.sleep(0.5)
            autopilot(False)
        else:
            tap(A, 0.2)
    return S()
def goto(name, x, y, face=None):
    g_, n_ = mapid(name)
    clear(); command(2, g_, n_, x, y)
    t0 = time.time()
    while time.time() - t0 < 40:
        s = S()
        if s['magic'] == 0x4A545354 and s['group'] == g_ and s['num'] == n_ and s['idle'] and (s['x'], s['y']) == (x, y): break
        time.sleep(0.4)
    s = settle()
    if face: command(3, FACE[face])
    time.sleep(0.3); return s
def press(k, wait=0.45):
    tap(k, wait)
    return settle()
def ensure_battle_done():
    s = S()
    if s['battle']:
        autopilot(True)
        try: wait_idle(3, 240)
        finally: autopilot(False)
def plan(m, start, goal, extra_block=()):
    """key list from start to goal inside one map (standing BFS, region-tool rules incl. ice); None if unreachable"""
    st0 = (start[0], start[1], m.elev[start[1]][start[0]], False)
    par = {st0: None}; q = deque([st0])
    ex = set(extra_block)
    while q:
        x, y, z, sf = q.popleft()
        for dxy, dn in R.DIRS:
            for r in W.try_move(m, x, y, z, sf, dxy, dn):
                m2, nx, ny, nz, ns = r
                if m2 is not m or (nx, ny) in ex and (nx, ny) != tuple(goal): continue
                st = (nx, ny, nz, ns)
                if st in par: continue
                par[st] = ((x, y, z, sf), dxy)
                if (nx, ny) == tuple(goal):
                    path = []; c = st
                    while par[c]: p, d = par[c]; path.append(d); c = p
                    return path[::-1]
                if (nx, ny) in m.warp_at: continue
                q.append(st)
    return None
def walk(name, goal, maxkeys=400, extra_block=(), stop_if=None):
    """closed loop: re-plan from the real tile before every key; battles are auto-won"""
    m = W.by_name[name]; gm = mapid(name); steps = 0; stuck = 0
    command(10, val('VAR_REPEL_STEP_COUNT'), 250)
    while steps < maxkeys:
        s = settle()
        if steps % 6 == 0: command(1)      # refill PP (slot-1 Ice Beam runs dry and the battle autopilot then loops)
        if (s['group'], s['num']) != gm: return False, 'left map -> %s' % mapname_of(s)
        here = (s['x'], s['y'])
        if here == tuple(goal): return True, 'on goal %s after %d keys' % (goal, steps)
        if stop_if and stop_if(here): return True, 'stopped at %s' % (here,)
        p = plan(m, here, goal, extra_block)
        if not p: return False, 'no path from %s to %s' % (here, goal)
        tap(KEY[p[0]], 0.4); steps += 1
        s2 = settle()
        if (s2['x'], s2['y']) == here and (s2['group'], s2['num']) == gm:
            stuck += 1
            if stuck > 8: return False, 'stuck at %s (wanted %s)' % (here, KEY and p[0])
        else: stuck = 0
    return False, 'key limit'
def talk_leader(face, flag_name, trainer=None):
    """clear the badge flag (and the leader's trainer flag), face the leader, mash A through fight + speech; True iff a battle was seen and the badge flag got set"""
    f = val(flag_name)
    command(1)          # Setup: fresh party with full PP (Ice Beam slot 1 runs dry after ~16 hits and the autopilot then loops on 'no PP')
    command(5, f)
    if trainer: command(14, val(trainer))
    command(11, f, 0)
    assert S()['res'][0] == 0, 'badge flag would not clear'
    command(3, FACE[face]); time.sleep(0.4)
    b0 = BATTLES[0]; seen = False
    t0 = time.time()
    while time.time() - t0 < 420:
        s = S()
        if s['battle']:
            BATTLES[0] += 1; autopilot(True)
            tb = time.time()
            while S()['battle'] and time.time() - tb < 400: time.sleep(0.5)
            autopilot(False); continue
        command(11, f, 0)
        if S()['res'][0]: break
        tap(A, 0.15)
    autopilot(False)
    settle()
    return BATTLES[0] > b0 and bool(S()['res'][0])
def boot_game():
    pid = start(2348, k=1)
    log('started pid', pid)
    s = boot()
    command(1)           # Setup: Lv100 party + money
    for fl in ('FLAG_BADGE_JOHTO_ZEPHYR', 'FLAG_BADGE_JOHTO_HIVE', 'FLAG_BADGE_JOHTO_PLAIN', 'FLAG_BADGE_JOHTO_FOG'):
        command(4, val(fl))
    for fl in ('FLAG_BADGE01_GET', 'FLAG_BADGE02_GET', 'FLAG_BADGE03_GET', 'FLAG_BADGE04_GET'):
        command(4, val(fl))      # CountGymBadges counts Kanto badges: the boulder script needs 4
    command(12, val('ITEM_PUSH_BRACE'), 1, 1)
    return s

def command(c, *args):
    """jt.command that mashes through trainer speech / battles while waiting for the mailbox ack"""
    st = S(); ack = st['ack']
    b = bytearray(12)
    for i, a in enumerate(args): struct.pack_into('<H', b, 2 * i, a & 0xFFFF)
    poke(GJT + 16, bytes(b)); poke(GJT + 4, bytes([c]))
    t0 = time.time()
    while S()['ack'] == ack:
        if time.time() - t0 > 900: raise RuntimeError('command %d not acked' % c)
        s2 = S()
        if s2['battle'] or not s2['idle']: clear(20)
        else: time.sleep(0.2)
def start(port=2345, wait=14400, k=5):
    """like jt.start but spawns k mGBA at the instant the port frees (the stub's port is fixed and other agents race for it)"""
    sav = H + '/test_%d.sav' % port
    if os.path.exists(sav): os.remove(sav)
    if os.path.exists(H + '/base.sav'): subprocess.run(['cp', H + '/base.sav', sav], check=True)
    rom = H + '/test_%d.gba' % port
    subprocess.run(['cp', jt.CL + '/pokefirered_modern.gba', rom], check=True)
    t0 = time.time()
    while True:
        while not jt._free_fast(port):
            if time.time() - t0 > wait: raise RuntimeError('port busy')
            time.sleep(0.01)
        procs = [subprocess.Popen(['/private/tmp/claude-501/-Users-jsun-Library-CloudStorage-Dropbox-Claude/8057a47b-98a9-4ded-a7e7-bc7717d74870/scratchpad/mgports/mgba_2348.app/Contents/MacOS/mGBA', '-C', 'gdb.port=%d' % port, '-g', rom], stdout=open(H + '/mgba_%d.out' % port, 'w'), stderr=subprocess.STDOUT) for _ in range(k)]
        log('mGBA pids', [p.pid for p in procs], 'port', port)
        time.sleep(6)
        owner = subprocess.run(['lsof', '-nP', '-iTCP:%d' % port, '-sTCP:LISTEN', '-t'], capture_output=True, text=True).stdout.split()
        mine = [p for p in procs if str(p.pid) in owner]
        for p in procs:
            if p not in mine: p.kill()
        if mine:
            jt.proc = mine[0]
            break
        log('port owner', owner, 'is none of ours; retrying')
    jt.g = jt.Gdb(port); jt.g.go()
    return jt.proc.pid
def attach():
    mine = open(H + '/mypid').read().strip()
    owner = subprocess.run(['lsof', '-nP', '-iTCP:2348', '-sTCP:LISTEN', '-t'], capture_output=True, text=True).stdout.split()
    assert owner == [mine], 'port 2348 owner %s is not my emulator %s' % (owner, mine)
    jt.g = jt.Gdb(2348); jt.g.running = False
    jt.g.go()
    time.sleep(0.5)
