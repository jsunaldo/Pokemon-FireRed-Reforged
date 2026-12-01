"""Johto-core headless driver: mGBA GDB stub + gJT mailbox (see frl_jtest.c). Usage: import jt; jt.start(port)."""
import socket, struct, time, re, json, subprocess, os, sys
H = '/private/tmp/claude-501/-Users-jsun-Library-CloudStorage-Dropbox-Claude/8057a47b-98a9-4ded-a7e7-bc7717d74870/scratchpad/qa2'
CL = os.environ.get('QA_CL', H + '/clone')
WT = '/Users/jsun/Library/CloudStorage/Dropbox/Claude/FireRed Legacy/wt-qa2'
MGBA = H + '/../mgports/mgba_2352.app/Contents/MacOS/mGBA'
A, B, SELECT, START, RIGHT, LEFT, UP, DOWN = (1 << i for i in range(8))
FACE = {'DOWN': 1, 'UP': 2, 'LEFT': 3, 'RIGHT': 4}   # DIR_SOUTH=1 NORTH=2 WEST=3 EAST=4
LOGF = open(H + '/jt.log', 'a')
def log(*a):
    s = time.strftime('%H:%M:%S ') + ' '.join(str(x) for x in a)
    print(s, flush=True); LOGF.write(s + '\n'); LOGF.flush()

MAPTXT = open(CL + '/pokefirered_modern.map').read()
def sym(n):
    return int(re.search(r'^\s+(0x[0-9a-f]+)\s+' + re.escape(n) + r'$', MAPTXT, re.M).group(1), 16)
GJT, GKEYS, GTAP = sym('gJT'), sym('gJTKeys'), sym('gJTTap')
GENEMY, GPLAYER = sym('gEnemyParty'), sym('gPlayerParty')
MG = json.load(open(WT + '/data/maps/map_groups.json'))
def mapid(name):
    for gi, g in enumerate(MG['group_order']):
        if name in MG[g]:
            return gi, MG[g].index(name)
    raise KeyError(name)
def mapname(g, n):
    return MG[MG['group_order'][g]][n]

class Gdb:
    def __init__(self, port):
        for _ in range(100):
            try:
                self.s = socket.create_connection(('127.0.0.1', port)); break
            except OSError:
                time.sleep(0.2)
        self.s.settimeout(60); self.buf = b''; self.running = False
    def _recv(self):
        while True:
            while b'#' not in self.buf or len(self.buf) < self.buf.index(b'#') + 3:
                self.buf += self.s.recv(65536)
            i = self.buf.find(b'$'); j = self.buf.index(b'#', i)
            pkt = self.buf[i + 1:j]; self.buf = self.buf[j + 3:]
            self.s.sendall(b'+')
            out, k = [], 0; pkt = pkt.decode()
            while k < len(pkt):
                if pkt[k] == '*' and out:
                    out.append(out[-1] * (ord(pkt[k + 1]) - 29)); k += 2
                else:
                    out.append(pkt[k]); k += 1
            return ''.join(out)
    def cmd(self, data):
        self.s.sendall(f'${data}#{sum(data.encode()) & 0xff:02x}'.encode())
        while True:
            r = self._recv()
            if r[:1] not in ('S', 'T'): return r
    def halt(self):
        if self.running:
            self.s.sendall(b'\x03')
            while self._recv()[:1] not in ('S', 'T'): pass
            self.running = False
    def go(self):
        if not self.running:
            self.s.sendall(f'$c#{sum(b"c") & 0xff:02x}'.encode()); self.running = True
    def read(self, a, n):
        if n > 128: return b''.join(self.read(a + o, min(128, n - o)) for o in range(0, n, 128))
        return bytes.fromhex(self.cmd(f'm{a:x},{n:x}'))
    def write(self, a, d):
        r = self.cmd(f'M{a:x},{len(d):x}:{d.hex()}')
        assert r == 'OK', r

g = None; proc = None
def peek(a, n): g.halt(); v = g.read(a, n); g.go(); return v
def poke(a, d): g.halt(); g.write(a, d); g.go()
def u(b, o, n): return int.from_bytes(b[o:o + n], 'little')
def S():
    b = peek(GJT, 120)
    return dict(magic=u(b, 0, 4), cmd=b[4], ack=b[5], idle=b[6], script=b[7], group=b[8], num=b[9], facing=b[10], battle=b[11],
                x=struct.unpack_from('<h', b, 12)[0], y=struct.unpack_from('<h', b, 14)[0],
                res=[u(b, 28 + 2 * i, 2) for i in range(8)], badges=u(b, 44, 2), jcount=u(b, 46, 2), money=u(b, 48, 4),
                eSp=[u(b, 52 + 2 * i, 2) for i in range(6)], eLv=[u(b, 64 + 2 * i, 2) for i in range(6)],
                eFirst=[u(b, 76 + 2 * i, 2) for i in range(6)], pHp=[u(b, 88 + 2 * i, 2) for i in range(6)],
                pMax=[u(b, 100 + 2 * i, 2) for i in range(6)], item=u(b, 114, 2), tick=u(b, 116, 4))
def alive():
    s = S(); return s['magic'] == 0x4A545354
def tap(k, wait=0.35):
    poke(GTAP, k.to_bytes(2, 'little'))
    for _ in range(20):
        time.sleep(0.1)
        if peek(GTAP, 2) == b'\0\0': break
    time.sleep(wait)
def command(c, *args):
    s = S(); ack = s['ack']
    b = bytearray(12)
    for i, a in enumerate(args): struct.pack_into('<H', b, 2 * i, a & 0xFFFF)
    poke(GJT + 16, bytes(b)); poke(GJT + 4, bytes([c]))
    t0 = time.time()
    while S()['ack'] == ack:
        if time.time() - t0 > 60: raise RuntimeError('command %d not acked' % c)
        time.sleep(0.25)
def autopilot(on):
    poke(GKEYS, (0x8000 if on else 0).to_bytes(2, 'little'))
def wait_idle(n=3, timeout=60):
    t0 = time.time(); k = 0
    while time.time() - t0 < timeout:
        s = S()
        if s['magic'] == 0x4A545354 and s['idle'] and not s['battle']:
            k += 1
            if k >= n: return s
        else: k = 0
        time.sleep(0.3)
    s = S(); raise RuntimeError('not idle: map=%s pos=(%d,%d) idle=%s script=%s battle=%s at=%s' % (mapname(s['group'], s['num']), s['x'], s['y'], s['idle'], s['script'], s['battle'], script_where()))
def mash(done, key=A, timeout=120, battle_ok=True):
    """Tap A until done(state) is true."""
    t0 = time.time(); last = None
    while time.time() - t0 < timeout:
        s = S()
        if done(s): return s
        tap(key, 0.1)
    raise RuntimeError('mash timeout')

def port_free(port):
    return subprocess.run(['lsof', '-nP', '-iTCP:%d' % port, '-sTCP:LISTEN'], capture_output=True, text=True).stdout.strip() == ''
def listener_pid(port):
    out = subprocess.run(['lsof', '-nP', '-iTCP:%d' % port, '-sTCP:LISTEN', '-t'], capture_output=True, text=True).stdout.split()
    return int(out[0]) if out else None
def start(port=2352, wait=7200, keep_sav=False):
    """mGBA's -g stub always listens on 2345 (no CLI port option in 0.10.5); other agents use it too, so wait until it is free.
    Two agents can launch in the same second: after launch, confirm OUR pid owns the listener, else kill only ours and retry."""
    global g, proc
    t0 = time.time()
    while True:
        while not port_free(port):
            if time.time() - t0 > wait: raise RuntimeError('port %d busy' % port)
            time.sleep(0.05)
        sav = H + '/test_%d.sav' % port  # own scratch dir (link); mGBA writes <rom>.sav next to the rom
        if not keep_sav:
            if os.path.exists(sav): os.remove(sav)
            if os.path.exists(H + '/base.sav'): subprocess.run(['cp', H + '/base.sav', sav], check=True)
        rom = H + '/test_%d.gba' % port
        if not (keep_sav and os.path.exists(rom)): subprocess.run(['cp', CL + '/pokefirered_modern.gba', rom], check=True)
        proc = subprocess.Popen([MGBA, '-C', 'gdb.port=%d' % port, '-C', 'fpsTarget=%s' % os.environ.get('QA_FPS', '240'), '-g', rom], stdout=open(H + '/mgba_%d.out' % port, 'w'), stderr=subprocess.STDOUT)
        time.sleep(5)
        if listener_pid(port) == proc.pid: break
        log('port race lost (listener %s, mine %d); retrying' % (listener_pid(port), proc.pid))
        proc.kill(); time.sleep(2)
    log('mGBA pid', proc.pid, 'port', port)
    g = Gdb(port); g.go()
    return proc.pid
def savebase():
    command(9); time.sleep(3)
    subprocess.run(['cp', H + '/test_2352.sav', H + '/base.sav'], check=True)
def boot():
    t0 = time.time(); i = 0
    while time.time() - t0 < 300:
        s = S()
        if s['magic'] == 0x4A545354:
            if s['idle']: return s
            tap(B, 0.4); continue
        i += 1
        tap(A, 0.05)
        if i % 8 == 0: tap(START, 0.05)
    raise RuntimeError('boot failed')
def stop():
    try: proc.kill()
    except Exception: pass

_SYMS = None
def where_ptr(addr):
    global _SYMS
    if _SYMS is None:
        _SYMS = sorted((int(a, 16), n) for a, n in re.findall(r'^\s+(0x08[0-9a-f]{6})\s+(\w+)$', MAPTXT, re.M))
    best = None
    for a, n in _SYMS:
        if a <= addr: best = (a, n)
        else: break
    return '%s+0x%x' % (best[1], addr - best[0]) if best else hex(addr)
GSP, GSS = None, None
def script_where():
    global GSP, GSS
    if GSP is None:
        GSP = sym('gJTScriptPtr'); GSS = sym('gJTScriptStatus')
    p = u(peek(GSP, 4), 0, 4); st = peek(GSS, 1)[0]
    return where_ptr(p), st
_CM = {}
for _l in open(CL + '/charmap.txt', encoding='utf-8'):
    _m = re.match(r"'(.)'\s*=\s*([0-9A-Fa-f]{2})$", _l.strip())
    if _m: _CM.setdefault(int(_m.group(2), 16), _m.group(1))
def sv4():
    out = ''
    for c in peek(sym('gStringVar4'), 120):
        if c == 0xFF: break
        out += _CM.get(c, '?')
    return out

def _nm(name):
    out = subprocess.run(['arm-none-eabi-nm', CL + '/pokefirered_modern.elf'], capture_output=True, text=True).stdout
    for l in out.splitlines():
        p = l.split()
        if len(p) == 3 and p[2] == name: return int(p[0], 16)
    return None

def shot(name, scale=3):
    """Halt, dump IO/PAL/VRAM/OAM, render with ppu.py, save to H/shots/<name>.png"""
    import ppu
    g.halt()
    try:
        io = g.read(0x04000000, 0x60); io = bytearray(io); gb = _nm('sGpuRegBuffer'); io[0:0x60] = g.read(gb, 0x60) if gb else io; pal = g.read(0x05000000, 0x400); vram = g.read(0x06000000, 0x18000); oam = g.read(0x07000000, 0x400)
    finally:
        g.go()
    im = ppu.render(io, pal, vram, oam)
    os.makedirs(H + '/shots', exist_ok=True)
    im = im.resize((im.width * scale, im.height * scale))
    im.save(H + '/shots/%s.png' % name)
    return H + '/shots/%s.png' % name
