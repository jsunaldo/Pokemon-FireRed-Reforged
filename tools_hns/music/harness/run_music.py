"""v3-johto-music emulator check (private mGBA, gJT mailbox harness).
Warps to 6 maps; for each, reads gMPlayInfo_BGM -> the song id actually playing (matched against gSongTable),
checks the m4a player is running (status track bits, tracks flagged active), and samples gSoundInfo.pcmBuffer
over ~5 s to prove the mixer output is neither silent nor white noise."""
import sys, time, json, struct, math
H = '/private/tmp/claude-501/-Users-jsun-Library-CloudStorage-Dropbox-Claude/8057a47b-98a9-4ded-a7e7-bc7717d74870/scratchpad/musicjt'
sys.path.insert(0, H)
import jt
from jt import *
GBGM, GSOUND, GSONGTABLE = sym('gMPlayInfo_BGM'), sym('gSoundInfo'), sym('gSongTable')
PCMOFF = 0xfb0 - 3168
import re
SONGS = json.load(open('/Users/jsun/Library/CloudStorage/Dropbox/Claude/FireRed Legacy/wt-music/tools_hns/music/port_result.json'))
CONST = {}
for l in open('/Users/jsun/Library/CloudStorage/Dropbox/Claude/FireRed Legacy/wt-music/include/constants/songs.h'):
    m = re.match(r'#define (MUS_\w+)\s+(\d+)', l)
    if m: CONST[int(m.group(2))] = m.group(1)
def song_id(hdr):
    tbl = peek(GSONGTABLE, 8 * 700)
    for i in range(700):
        if u(tbl, 8 * i, 4) == hdr: return i
    return None
def probe():
    b = peek(GBGM, 0x40)
    hdr, status, ntr = u(b, 0, 4), u(b, 4, 4), b[8]
    return hdr, status, ntr, song_id(hdr)
def pcm_stats(seconds=5):
    vals = []
    t0 = time.time(); snaps = 0
    while time.time() - t0 < seconds:
        buf = peek(GSOUND + PCMOFF, 3168)
        vals.extend(struct.unpack('<%db' % len(buf), buf)); snaps += 1
    n = len(vals); mean = sum(vals) / n
    rms = math.sqrt(sum((v - mean) ** 2 for v in vals) / n)
    # noise test: normalized lag-1 autocorrelation of a tonal/music mix is high (>0.6); white noise ~ 0
    num = sum((vals[i] - mean) * (vals[i + 1] - mean) for i in range(n - 1)); den = sum((v - mean) ** 2 for v in vals) or 1
    ac1 = num / den
    nonzero = sum(1 for v in vals if v) / n
    return dict(samples=n, snaps=snaps, rms=round(rms, 2), peak=max(abs(v) for v in vals), lag1_autocorr=round(ac1, 3), nonzero_frac=round(nonzero, 3))
MAPS = [('NewBarkTown', 10, 10, 'MUS_HG_NEW_BARK'), ('GoldenrodCity', 33, 8, 'MUS_HG_GOLDENROD'), ('EcruteakCity', 8, 36, 'MUS_HG_ECRUTEAK'),
        ('LittlerootTown', 14, 9, 'MUS_HOENN_LITTLEROOT'), ('LilycoveCity', 27, 7, 'MUS_HOENN_LILYCOVE'), ('Route119', 6, 33, 'MUS_HOENN_ROUTE119')]
RES = []
if __name__ == '__main__':
    start(2346); boot()
    command(1)
    for name, x, y, want in MAPS:
        g_, n_ = mapid(name)
        wait_idle(); command(2, g_, n_, x, y)
        t0 = time.time()
        while time.time() - t0 < 40:
            s = S()
            if s['magic'] == 0x4A545354 and s['group'] == g_ and s['num'] == n_ and s['idle']: break
            time.sleep(0.4)
        time.sleep(4)   # let the map music fade in
        hdr, status, ntr, sid = probe()
        got = CONST.get(sid)
        active = (status & 0xffff) != 0 and not (status & 0x80000000)
        st = pcm_stats(5)
        ok = got == want and active and st['rms'] > 1 and st['nonzero_frac'] > 0.3 and abs(st['lag1_autocorr']) > 0.2
        r = dict(map=name, want=want, song_id=sid, song=got, status=hex(status), tracks=ntr, player_active=active, pcm=st, ok=ok)
        RES.append(r); log('PASS' if ok else 'FAIL', json.dumps(r))
        json.dump(RES, open(H + '/music_results.json', 'w'), indent=1)
    stop()
