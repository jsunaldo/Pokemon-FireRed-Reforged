"""Static walkability + BFS helpers for the rocket2 reachability test (collision bits + water behaviours). Run with cwd = the worktree/clone root."""
import sys, json, struct, re, collections
sys.path.insert(0,'tools_hns/reach')
from reachlib import *
SRC = open('src/data/tilesets/hns_headers.h').read() + open('src/data/tilesets/headers.h').read()
ATT = open('src/data/tilesets/hns_metatiles.h').read() + open('src/data/tilesets/metatiles.h').read()
def attrs(tsname):
    m = re.search(r'const struct Tileset %s =\s*\{(.*?)\};' % tsname, SRC, re.S).group(1)
    a = re.search(r'\.metatileAttributes = (\w+)', m).group(1)
    p = re.search(r'const u32 %s\[\] = INCBIN_U32\("([^"]+)"\)' % a, ATT).group(1)
    return list(struct.unpack('<%dI' % (len(open(p,'rb').read())//4), open(p,'rb').read()))
def load(name):
    mj = load_map(name); l, b = read_blocks(name)
    W, H = l['width'], l['height']
    pa, sa = attrs(l['primary_tileset']), attrs(l['secondary_tileset'])
    walk = {}
    beh = {}
    for y in range(H):
        for x in range(W):
            e = b[y*W+x]; mid = e & 0x3FF; col = (e >> 10) & 3
            at = pa[mid] if mid < 640 else (sa[mid-640] if mid-640 < len(sa) else 0)
            bh = at & 0x1FF; beh[(x,y)] = bh
            walk[(x,y)] = (col == 0) and not (0x10 <= bh <= 0x15)
    return mj, W, H, walk, beh
def bfs(walk, W, H, start, blocked=()):
    seen = {start: 0}; q = collections.deque([start])
    while q:
        c = q.popleft()
        for d in ((1,0),(-1,0),(0,1),(0,-1)):
            n = (c[0]+d[0], c[1]+d[1])
            if n in walk and walk[n] and n not in seen and n not in blocked:
                seen[n] = seen[c]+1; q.append(n)
    return seen
def warp_check(name, extra_blocked=()):
    mj, W, H, walk, beh = load(name)
    objs = {(o['x'],o['y']) for o in mj['object_events'] if o.get('trainer_type')!='TRAINER_TYPE_NONE' or True}
    blocked = set(objs) | set(extra_blocked)
    ws = [(w['x'], w['y']) for w in mj['warp_events']]
    res = []
    if not ws: return res
    for w in ws: walk[w] = True   # warp tiles are enterable
    s = bfs(walk, W, H, ws[0], blocked - set(ws))
    return [(w, w in s) for w in ws]
if __name__ == '__main__':
    for n in sys.argv[1:]:
        print(n, warp_check(n))
