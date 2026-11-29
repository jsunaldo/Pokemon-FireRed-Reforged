"""Hoenn spike driver: mGBA GDB stub client + hook protocol + BFS walker over the converted map files."""
import socket, struct, time, json, re, collections, subprocess, os, sys
from pathlib import Path
sys.path.insert(0, '/private/tmp/claude-501/-Users-jsun-Library-CloudStorage-Dropbox-Claude/8057a47b-98a9-4ded-a7e7-bc7717d74870/scratchpad/jm')
import shot

FRW = Path('/Users/jsun/Library/CloudStorage/Dropbox/Claude/FireRed Legacy/wt-jmaps')
CL = Path('/private/tmp/claude-501/-Users-jsun-Library-CloudStorage-Dropbox-Claude/8057a47b-98a9-4ded-a7e7-bc7717d74870/scratchpad/jm/clone')
MAPF = CL / 'pokefirered_modern.map'
SCR = Path('/Users/jsun/Library/CloudStorage/Dropbox/Claude/FireRed Legacy/hns_johto/screens')
SCR.mkdir(parents=True, exist_ok=True)
LOG = open('/private/tmp/claude-501/-Users-jsun-Library-CloudStorage-Dropbox-Claude/8057a47b-98a9-4ded-a7e7-bc7717d74870/scratchpad/jm/run.log', 'a')

def sym(name):
    m = re.search(r'^\s+(0x[0-9a-f]+)\s+' + re.escape(name) + r'$', MAPF.read_text(), re.M)
    return int(m.group(1), 16)

def log(*a):
    s = time.strftime('%H:%M:%S ') + ' '.join(str(x) for x in a)
    print(s, flush=True); LOG.write(s + '\n'); LOG.flush()

A, B, SELECT, START, RIGHT, LEFT, UP, DOWN = (1 << i for i in range(8))
AUTO = 0x8000

class Gdb:
    def __init__(self, port=2345):
        for _ in range(100):
            try:
                self.s = socket.create_connection(('127.0.0.1', port)); break
            except OSError:
                time.sleep(0.2)
        self.s.settimeout(10); self.buf = b''; self.running = False
    def _recv_packet(self):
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
        cs = sum(data.encode()) & 0xff
        self.s.sendall(f'${data}#{cs:02x}'.encode())
        while True:
            r = self._recv_packet()
            if r[:1] not in ('S', 'T'): return r
    def halt(self):
        if self.running:
            self.s.sendall(b'\x03')
            while self._recv_packet()[:1] not in ('S', 'T'): pass
            self.running = False
    def go(self):
        if not self.running:
            self.s.sendall(f'$c#{sum(b"c") & 0xff:02x}'.encode()); self.running = True
    def read(self, addr, n):
        if n > 128: return b''.join(self.read(addr + o, min(128, n - o)) for o in range(0, n, 128))
        return bytes.fromhex(self.cmd(f'm{addr:x},{n:x}'))
    def write(self, addr, data):
        r = self.cmd(f'M{addr:x},{len(data):x}:{data.hex()}')
        if r != 'OK': raise RuntimeError('write ' + r)

class Emu:
    def __init__(self):
        self.g = Gdb(); self.g.go()
        self.T = sym('gHoennTest'); self.KEYS = sym('gHoennKeys'); self.TAP = sym('gHoennTap')
        self.MAIN = sym('gMain'); self.BCB2 = sym('BattleMainCB2') | 1
        self.SB1 = sym('gSaveBlock1Ptr'); self.OE = sym('gObjectEvents'); self.PA = sym('gPlayerAvatar')
        self.BMONS = sym('gBattleMons'); self.EPARTY = sym('gEnemyParty')
    def peek(self, a, n): self.g.halt(); v = self.g.read(a, n); self.g.go(); return v
    def poke(self, a, d): self.g.halt(); self.g.write(a, d); self.g.go()
    def snap(self):
        self.g.halt()
        t = self.g.read(self.T, 24); cb2 = struct.unpack('<I', self.g.read(self.MAIN + 4, 4))[0]
        vb = struct.unpack('<I', self.g.read(self.MAIN + 0x24, 4))[0]
        self.g.go()
        mg = struct.unpack_from('<I', t, 0)[0]
        tick = struct.unpack_from('<I', t, 20)[0]
        return {'magic': mg == 0x4E4F4548, 'ack': t[5], 'idle': t[6] == 1, 'script': t[7] == 1, 'group': t[8], 'num': t[9],
                'locked': t[10] == 1, 'battle': cb2 == self.BCB2, 'tick': tick, 'vb': vb,
                'ow': mg == 0x4E4F4548 and ((vb - tick) & 0xffffffff) < 4}
    def press(self, key, wait=True):
        self.poke(self.TAP, key.to_bytes(2, 'little'))
        for _ in range(20):
            time.sleep(0.12)
            if self.peek(self.TAP, 2) == b'\0\0': break
        time.sleep(0.05)
    def keys(self, k): self.poke(self.KEYS, k.to_bytes(2, 'little'))
    def pos(self):
        p = struct.unpack('<I', self.peek(self.SB1, 4))[0]
        x, y = struct.unpack('<hh', self.peek(p, 4)); return x, y
    def facing(self):
        i = self.peek(self.PA + 5, 1)[0]; return self.peek(self.OE + i * 0x24 + 0x18, 1)[0] & 0xF
    def objects(self):
        out = []; pi = self.peek(self.PA + 5, 1)[0]
        raw = self.peek(self.OE, 16 * 0x24)
        for i in range(16):
            b = raw[i * 0x24:(i + 1) * 0x24]
            if b[0] & 1 and i != pi:
                x, y = struct.unpack_from('<hh', b, 0x10); out.append((b[8], x - 7, y - 7))
        return out
    def frames(self, n): time.sleep(0.11 + n / 500); return self.snap()
    def wait_idle(self, stable=20, timeout=60):
        t0, since = time.time(), None
        while time.time() - t0 < timeout:
            s = self.frames(4)
            if s['ow'] and s['idle']:
                since = s['vb'] if since is None else since
                if (s['vb'] - since) & 0xffffffff >= stable: return s
            else: since = None
        return None
    def warp(self, g, n, x, y):
        self.poke(self.T + 11, bytes([g, n])[0:1]); self.poke(self.T + 12, bytes([n]))
        self.poke(self.T + 16, struct.pack('<hh', x, y)); a = self.snap()['ack']
        self.poke(self.T + 4, b'\x01')
        for _ in range(100):
            time.sleep(0.2)
            if self.snap()['ack'] != a: break
        time.sleep(1.5); return self.wait_idle(40, 60)
    def shot(self, name):
        class L: pass
        l = L(); l.g = self.g
        p = str(SCR / (name + '.png')); shot.render(l, p); log('screenshot', p); return p

# ---------------------------------------------------------------- static map knowledge (converted FR files)
FACE = {'D': 1, 'U': 2, 'L': 3, 'R': 4}
DK = {'U': UP, 'D': DOWN, 'L': LEFT, 'R': RIGHT}
DV = {'U': (0, -1), 'D': (0, 1), 'L': (-1, 0), 'R': (1, 0)}
JUMP = {0x38: 'R', 0x39: 'L', 0x3A: 'U', 0x3B: 'D'}

def load_map(name):
    j = json.loads((FRW / 'data/maps' / name / 'map.json').read_text())
    lay = next(l for l in json.loads((FRW / 'data/layouts/layouts.json').read_text())['layouts'] if l.get('id') == j['layout'])
    blocks = [v for (v,) in struct.iter_unpack('<H', (FRW / lay['blockdata_filepath']).read_bytes())]
    import hns_render as R
    P, S = R.fr_paths(lay['primary_tileset']), R.fr_paths(lay['secondary_tileset'])
    pa = struct.unpack('<%dI' % (len((P / 'metatile_attributes.bin').read_bytes()) // 4), (P / 'metatile_attributes.bin').read_bytes())
    sa = struct.unpack('<%dI' % (len((S / 'metatile_attributes.bin').read_bytes()) // 4), (S / 'metatile_attributes.bin').read_bytes())
    W, H = lay['width'], lay['height']
    G = {}
    for y in range(H):
        for x in range(W):
            v = blocks[y * W + x]; m = v & 0x3FF
            at = pa[m] if m < 640 else sa[m - 640]
            G[(x, y)] = ((v >> 10) & 3, at & 0x1FF, (at >> 24) & 7, v >> 12)
    return j, G, W, H

sys.path.insert(0, '/Users/jsun/Library/CloudStorage/Dropbox/Claude/FireRed Legacy/tools_legacy/v3')

def bfs(G, start, goals, blocked_tiles):
    goals = set(goals); prev = {start: None}; q = collections.deque([start])
    while q:
        a = q.popleft()
        if a in goals:
            path = []
            while prev[a]: a, d = prev[a]; path.append(d)
            return path[::-1]
        for d, (dx, dy) in DV.items():
            b = (a[0] + dx, a[1] + dy)
            if b not in G or b in blocked_tiles: continue
            c, beh, enc, el = G[b]
            if c and beh not in JUMP: continue   # HnS (like vanilla) marks ledge blocks collision=1; the jump overrides it
            if beh in JUMP:
                if JUMP[beh] != d: continue
                l = (b[0] + dx, b[1] + dy)
                if l not in G or G[l][0] or l in blocked_tiles: continue
                b = l
            if b in prev: continue
            prev[b] = (a, d); q.append(b)
    return None
