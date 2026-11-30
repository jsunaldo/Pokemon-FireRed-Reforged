"""Frame-exact capture of the Suicune lake-run scene (v3-suicune-gif).
A software breakpoint on FrlTest_FilterKeys (called once per main-loop frame) halts the emulator each frame, so the
game runs at real timing (emulated) and the raw video state of every 2nd frame is saved (30 fps). Rendering is offline.
Usage: python3 capture.py <port>   (needs scratchpad/suigif/{jt.py,consts.py,clone} from make_clone.sh)"""
import sys, os, time, struct, pickle
H = '/private/tmp/claude-501/-Users-jsun-Library-CloudStorage-Dropbox-Claude/8057a47b-98a9-4ded-a7e7-bc7717d74870/scratchpad/suigif'
sys.path.insert(0, H)
import jt
from jt import *
from consts import val

PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 2350
OUT = H + '/frames.pkl'
EVERY = 2
PRE_FRAMES = 60          # 1 s of lead-in before the trigger step
A_AFTER_ENTER = 100      # frames after the script reaches BeastStory_Suicune before the player presses A (reads the cry text)
OE = sym('gObjectEvents'); GSPR = sym('gSprites'); GFX = 142
MAXF = int(os.environ.get('MAXF', 4000))

def rd(a, n, chunk=1024):
    return b''.join(jt.g.read(a + o, min(chunk, n - o)) for o in range(0, n, chunk))

log('start'); jt.start(PORT, wait=300); boot(); command(1)
command(4, val('FLAG_BEASTS_RELEASED'))
command(5, val('FLAG_BEASTS_FOUGHT_SUICUNE')); command(5, val('FLAG_BEASTS_SAW_SUICUNE_RUN'))
gm, nm = mapid('MtSilver_SuicuneGrotto')
wait_idle(); command(2, gm, nm, 23, 21)
t0 = time.time()
while time.time() - t0 < 40:
    s = S()
    if s['group'] == gm and s['num'] == nm and s['idle'] and (s['x'], s['y']) == (23, 21): break
    time.sleep(0.4)
wait_idle(); command(3, FACE['UP']); time.sleep(1.5)
log('at', S()['x'], S()['y'])

# GPU reg buffer (sGpuRegBuffer): find the 0x60-byte block in IWRAM mirroring the IO regs
jt.g.halt()
io = jt.g.read(0x04000000, 0x60); iw = rd(0x03000000, 0x8000)
jt.g.go()
GPUBUF = None
for k in range(0, 0x8000 - 0x60, 2):
    if iw[k:k + 2] == io[0:2] and iw[k + 8:k + 16] == io[8:16] and iw[k + 8:k + 10] != b'\0\0':
        GPUBUF = 0x03000000 + k; break
log('GPUBUF', hex(GPUBUF))

BP_FRAME = sym('FrlTest_FilterKeys') & ~1
BP_END = sym('StartLegendaryBattle') & ~1
SCRPTR = 0x03002414   # sGlobalScriptContext.scriptPtr (arm-none-eabi-nm on the elf: sGlobalScriptContext = 0x0300240c)
BSS = 0x08203d8f      # BeastStory_Suicune (nm)
def stopwait():
    jt.g.running = True
    while True:
        r = jt.g._recv()
        if r[:1] in ('S', 'T'): jt.g.running = False; return r
jt.g.halt()
for a in (BP_FRAME, BP_END):
    r = jt.g.cmd('Z0,%x,2' % a); log('Z0', hex(a), r)
frames = []
n = 0; state = 'pre'; tap_at = PRE_FRAMES; enter = None
try:
    jt.g.s.sendall(b'$c#63'); jt.g.running = True
    while n < MAXF:
        r = jt.g._recv(); jt.g.running = False
        pc = struct.unpack('<I', bytes.fromhex(jt.g.cmd('pf')))[0] & ~1
        if pc == BP_END:
            log('StartLegendaryBattle at frame', n); break
        # one frame has passed
        if n % 2 == 0 and n >= 170 and n < 330:
            oe = None
            raw = jt.g.read(OE, 16 * 0x24)
            for i in range(16):
                o = raw[i*0x24:(i+1)*0x24]
                if o[0] & 1 and o[5] == GFX: oe = o
            if oe:
                sp = jt.g.read(GSPR + oe[4] * 0x44, 0x44)
                log(n, 'oe flags', hex(int.from_bytes(oe[0:4],'little')), 'dir', oe[0x18], 'sprite animNum', sp[0x2a], 'cmd', sp[0x2b], 'dly/pause', hex(sp[0x2c]), 'ended/beg', hex(sp[0x3f]), 'xy', struct.unpack_from('<hh', sp, 0x20))
        if n == tap_at:
            jt.g.write(GTAP, (UP).to_bytes(2, 'little')); log('tap UP at frame', n)
        if n > tap_at and n % 6 == 0 and state == 'pre':
            b = jt.g.read(GJT, 16); sy = struct.unpack_from('<h', b, 14)[0]
            if sy > 20 and n < tap_at + 40 and jt.g.read(GTAP, 2) == b'\0\0' and n % 12 == 0:
                jt.g.write(GTAP, (UP).to_bytes(2, 'little'))
            if sy <= 20: state = 'run'; log('on row 20 at frame', n)
        if state == 'run' and enter is None:
            p = int.from_bytes(jt.g.read(SCRPTR, 4), 'little')
            if n % 60 == 0: log('frame', n, 'scriptPtr', hex(p), 'jt', struct.unpack_from('<BBBBhh', jt.g.read(GJT + 6, 10)))
            if BSS <= p < BSS + 0x63: enter = n; log('BeastStory_Suicune entered at frame', n, hex(p))
        if enter is not None and n >= enter + A_AFTER_ENTER and (n - enter - A_AFTER_ENTER) % 40 == 0:
            jt.g.write(GTAP, (A).to_bytes(2, 'little')); log('A pressed at frame', n)
        n += 1
        jt.g.s.sendall(b'$c#63'); jt.g.running = True
    log('captured', len(frames), 'frames, total game frames', n)
finally:
    0 and pickle.dump({'frames': frames, 'every': EVERY, 'total': n, 'gpubuf': GPUBUF}, open(OUT, 'wb'))
    stop()
