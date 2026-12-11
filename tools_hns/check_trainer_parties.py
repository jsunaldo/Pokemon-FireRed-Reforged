#!/usr/bin/env python3
"""EMULATOR GATE: every trainer's party must be sane. Run before every release (takes ~10 minutes):

    python3 tools_hns/check_trainer_parties.py [--save PATH.srm] [--mgba /path/to/mGBA] [--port 2345]

What it does: builds a throwaway clone of this tree in /tmp with a test-only hook (tools_hns/trainer_sweep/frl_sweep.c,
never in the shipped ROM), boots it in mGBA (GDB stub), loads the newest real save, and calls the real
CreateNPCTrainerParty() for EVERY trainer id with a party (about 1500) under four progress states: the save as loaded,
minimum (no badges / E4 flags), maximum (24 badges + E4 round 2/3 + champion) and maximum + Hard Mode. Asserts for every mon:
species 1..NUM_SPECIES, level 1..100, HP > 0, HP == maxHP, and that the returned party size equals gTrainers[id].partySize.
Exit 0 = all clean. Origin: beta 72 Camper TODD (trainer id 1024 == TRAINER_SECRET_BASE) came back with no party (stale
fainted foe, 0 HP). See also tools_hns/check_trainer_ids.py (static, no emulator).

Needs: arm-none-eabi toolchain (DEVKITARM), rsync, and mGBA with the GDB stub (-g). Stock mGBA 0.10.x listens on 2345;
use --mgba for a copy patched to another port (and pass --port). A save is needed so the engine has a real SaveBlock:
default = newest backups/sd-*/*.srm next to the repo (copied, never modified)."""
import argparse, glob, os, re, shutil, socket, struct, subprocess, sys, tempfile, time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ap = argparse.ArgumentParser()
ap.add_argument('--save'); ap.add_argument('--mgba', default='/Applications/mGBA.app/Contents/MacOS/mGBA')
ap.add_argument('--port', type=int, default=2345); ap.add_argument('--keep', action='store_true')
a = ap.parse_args()
if not a.save:
    c = sorted(glob.glob(os.path.join(ROOT, '..', 'backups', 'sd-*', '*.srm')), key=os.path.getmtime)
    if not c: sys.exit('no save: pass --save PATH.srm')
    a.save = c[-1]
print('save:', a.save)
tmp = tempfile.mkdtemp(prefix='frl_sweep_')
cl = tmp + '/clone'
subprocess.run(['rsync', '-aL', '--exclude', '.git', '--exclude', 'build', '--exclude', '/*.gba', '--exclude', '/*.o', ROOT + '/', cl + '/'], check=True)
shutil.copy(ROOT + '/tools_hns/trainer_sweep/frl_sweep.c', cl + '/src/frl_sweep.c')
def patch(path, old, new):
    s = open(path).read(); assert old in s, (path, old); open(path, 'w').write(s.replace(old, new, 1))
patch(cl + '/src/main.c', '    u16 keyInput = REG_KEYINPUT ^ KEYS_MASK;', '    extern u16 FrlSweep_FilterKeys(u16);\n    u16 keyInput = FrlSweep_FilterKeys(REG_KEYINPUT ^ KEYS_MASK);')
patch(cl + '/src/overworld.c', 'void CB1_Overworld(void)\n{', 'void FrlSweep_OverworldFrame(void);\n\nvoid CB1_Overworld(void)\n{')
patch(cl + '/src/overworld.c', '        else\n            DoCB1_Overworld(gMain.newKeys, gMain.heldKeys);\n    }\n}\n\nstatic void OverworldBasic',
      '        else\n        {\n            FrlSweep_OverworldFrame();\n            DoCB1_Overworld(gMain.newKeys, gMain.heldKeys);\n        }\n    }\n}\n\nstatic void OverworldBasic')
s = open(cl + '/src/battle_main.c').read(); open(cl + '/src/battle_main.c', 'w').write(s.replace('static u8 CreateNPCTrainerParty(', 'u8 CreateNPCTrainerParty('))
env = dict(os.environ); env.setdefault('DEVKITARM', '/opt/devkitpro/devkitARM')
print('building test ROM ...')
r = subprocess.run(['make', 'modern', '-j8'], cwd=cl, env=env, capture_output=True, text=True)
if r.returncode: print(r.stdout[-3000:], r.stderr[-3000:]); sys.exit('build failed')
mp = open(cl + '/pokefirered_modern.map').read()
sym = lambda n: int(re.search(r'^\s+(0x[0-9a-f]+)\s+' + re.escape(n) + r'$', mp, re.M).group(1), 16)
OUT, CMD, TAP = sym('gSweepOut'), sym('gSweepCmd'), sym('gSweepTap')
rom = tmp + '/sweep.gba'; shutil.copy(cl + '/pokefirered_modern.gba', rom); shutil.copy(a.save, tmp + '/sweep.sav')

class Gdb:
    def __init__(s, port):
        for _ in range(100):
            try: s.s = socket.create_connection(('127.0.0.1', port)); break
            except OSError: time.sleep(0.2)
        s.s.settimeout(60); s.buf = b''; s.running = False
    def _recv(s):
        while True:
            while b'#' not in s.buf or len(s.buf) < s.buf.index(b'#') + 3: s.buf += s.s.recv(65536)
            i = s.buf.find(b'$'); j = s.buf.index(b'#', i); pkt = s.buf[i + 1:j].decode(); s.buf = s.buf[j + 3:]; s.s.sendall(b'+')
            out, k = [], 0
            while k < len(pkt):
                if pkt[k] == '*' and out: out.append(out[-1] * (ord(pkt[k + 1]) - 29)); k += 2
                else: out.append(pkt[k]); k += 1
            return ''.join(out)
    def cmd(s, d):
        s.s.sendall(('$%s#%02x' % (d, sum(d.encode()) & 0xff)).encode())
        while True:
            r = s._recv()
            if r[:1] not in ('S', 'T'): return r
    def halt(s):
        if s.running:
            s.s.sendall(b'\x03')
            while s._recv()[:1] not in ('S', 'T'): pass
            s.running = False
    def go(s):
        if not s.running: s.s.sendall(b'$c#63'); s.running = True
    def read(s, ad, n): return b''.join(bytes.fromhex(s.cmd('m%x,%x' % (ad + o, min(128, n - o)))) for o in range(0, n, 128))
    def write(s, ad, d):
        assert s.cmd('M%x,%x:%s' % (ad, len(d), d.hex())) == 'OK'
proc = subprocess.Popen([a.mgba, '-C', 'gdb.port=%d' % a.port, '-C', 'fpsTarget=240', '-g', rom], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
code = 1
try:
    time.sleep(5); g = Gdb(a.port); g.go()
    def peek(ad, n): g.halt(); v = g.read(ad, n); g.go(); return v
    def poke(ad, d): g.halt(); g.write(ad, d); g.go()
    def magic(): return struct.unpack('<I', peek(OUT, 4))[0] == 0x53574550 and peek(OUT + 6, 2) == b'\x01\x00'
    t0 = time.time(); i = 0
    while not magic():                     # A / START through title + Continue until the overworld runs
        if time.time() - t0 > 300: sys.exit('could not reach the overworld (is the save valid for this build?)')
        i += 1; poke(TAP, (0x8 if i % 8 == 0 else 0x1).to_bytes(2, 'little')); time.sleep(0.25)
    time.sleep(1)
    ack0 = struct.unpack('<H', peek(OUT + 4, 2))[0]
    poke(CMD, b'\x01\x00'); t0 = time.time()
    print('sweeping ...')
    while struct.unpack('<H', peek(OUT + 4, 2))[0] == ack0:
        if time.time() - t0 > 3000: sys.exit('sweep timed out')
        time.sleep(10)
    NS = 4
    b = peek(OUT, 8 + 6 * NS + 6 * NS * 48 + 2)
    o = 8
    checked = struct.unpack_from('<4H', b, o); o += 8
    mons = struct.unpack_from('<4H', b, o); o += 8
    fail = struct.unpack_from('<4H', b, o); o += 8
    fid = [struct.unpack_from('<48H', b, o + 96 * k) for k in range(NS)]; o += 96 * NS
    fwhy = [struct.unpack_from('<48H', b, o + 96 * k) for k in range(NS)]; o += 96 * NS
    fmon = [struct.unpack_from('<48H', b, o + 96 * k) for k in range(NS)]
    names = ['save as loaded', 'min (no badges)', 'max (24 badges, E4, champion)', 'max + Hard Mode']
    WHY = {1: 'party size/creation returned wrong count', 2: 'invalid species', 3: 'level outside 1..100', 4: 'HP is 0', 5: 'HP != maxHP'}
    ids = {}
    for f in glob.glob(cl + '/include/constants/opponents*.h'):
        for n, v in re.findall(r'#define (TRAINER_\w+)\s+(\d+)\b', open(f).read()): ids.setdefault(int(v), n)
    bad = 0
    for k in range(NS):
        print('%-32s trainers %4d  mons %5d  failures %d' % (names[k], checked[k], mons[k], fail[k]))
        for j in range(min(fail[k], 48)):
            print('    FAIL id %d %s (mon %d): %s' % (fid[k][j], ids.get(fid[k][j], '?'), fmon[k][j], WHY.get(fwhy[k][j], '?')))
        bad += fail[k]
    print('OK' if not bad else '%d failures' % bad)
    code = 1 if bad else 0
finally:
    proc.kill()
    if not a.keep: shutil.rmtree(tmp, ignore_errors=True)
sys.exit(code)
