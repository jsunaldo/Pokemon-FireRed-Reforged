#!/usr/bin/env python3
"""v3.0 UI: build the Johto and Hoenn Fly-map pages for FireRed's region map.

Sources (read-only):
  Johto : pokemonHnS/graphics/pokenav/region_map/johtomap.{png,bin}      (Pokemon Heart & Soul, see CREDITS_HNS.md)
          pokemonHnS/src/data/region_map/region_map_layout_johto.h        (section grid)
  Hoenn : pokeemerald/graphics/pokenav/region_map/map.{png,bin}           (Emerald)
          pokeemerald/src/data/region_map/region_map_layout.h, region_map_sections.json
Both are Emerald-style 8bpp affine maps (64x64 byte tilemap, 128-px-wide tile sheet, one 8x8 tile per map cell,
cell (x, y) of the section data sits at tile (x + 1, y + 2)). FireRed's region map is a 22x15 cell window drawn with
4bpp text-BG tiles, so each source map (28x15 cells) is squeezed to 22 columns by deleting the 6 least important
tile columns (seam-style: columns that look like their neighbours and hold no section), then re-tiled into
16-colour palette banks (Johto banks 5,6; Hoenn banks 7-9).

Outputs (under the worktree):
  graphics/region_map/region_map_ext.png / .pal   new tiles, loaded at tile 320 (after FR's own 320)
  graphics/region_map/johto.bin / hoenn.bin       30x20 tilemaps (frame copied from sevii_123.bin)
  src/data/region_map/region_map_layout_johto.h / _hoenn.h   section grids
  src/data/region_map/region_map_hoenn.h          Hoenn placeholder names/positions
  tools_hns/ui/johto_page_sections.json           Johto section bounding boxes in FR cell space
"""
import json, re, struct, sys, os, random, itertools
import numpy as np
from PIL import Image

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
SRC = os.path.abspath(os.path.join(ROOT, '..'))
HNS = SRC + '/pokemonHnS'
EMR = SRC + '/pokeemerald'
W, H = 22, 15            # FR region map cells
EXT_TILE_BASE = 320      # FR's region_map.png has 320 tiles
RESERVED = range(512, 576)  # BG1's charblock starts at tile 512: the Fly background (7 tiles) and the Town Map open/close animation (64 tiles) overwrite them
JOHTO_BANKS = (5, 6)
HOENN_BANKS = (7, 8, 9)
HOENN_COLORS = 20   # global colour budget for the Hoenn page (27 in Emerald's art)

def rgb555(c): return tuple(int(x) >> 3 for x in c)

def load_pokenav_map(png, binf):
    """-> (tile grid [20][30] of 8x8 arrays of rgb555 tuples as int arrays [8,8,3])"""
    im = Image.open(png); px = np.array(im)
    p = im.getpalette(); P = [rgb555(p[i * 3:i * 3 + 3]) for i in range(len(p) // 3)]
    data = open(binf, 'rb').read()
    grid = [[None] * 30 for _ in range(20)]
    for i, t in enumerate(data):
        X, Y = i % 64, i // 64
        if X >= 30 or Y >= 20: continue
        tx, ty = (t % 16) * 8, (t // 16) * 8
        tile = px[ty:ty + 8, tx:tx + 8]
        grid[Y][X] = tuple(tuple(P[tile[y, x]] for x in range(8)) for y in range(8))
    return grid

def parse_layout(path):
    s = open(path).read()
    rows = re.findall(r'\{([^{}]*)\}', s)
    return [[x.strip() for x in r.split(',')] for r in rows]

def protected_cols(grid):
    """columns that must stay: dropping them would erase a section completely, or any non-route section cell."""
    cols_of = {}
    for y, row in enumerate(grid):
        for x, name in enumerate(row):
            if name != 'MAPSEC_NONE': cols_of.setdefault(name, set()).add(x)
    prot = set()
    for name, cs in cols_of.items():
        if len(cs) == 1: prot |= cs
        if not name.startswith('MAPSEC_ROUTE_') and not name.startswith('MAPSEC_UNDERWATER'): prot |= cs
    return prot

def tile_diff(a, b):
    n = 0
    for y in range(8):
        for x in range(8):
            if a[y][x] != b[y][x]: n += 1
    return n

def choose_drops(cols, n_drop, protected, grid):
    """cols: list over x of list over y of tiles. Returns sorted list of x to drop."""
    n = len(cols)
    def score(x):
        s = 0
        for y in range(len(cols[x])):
            if x > 0: s += tile_diff(cols[x][y], cols[x - 1][y])
            if x < n - 1: s += tile_diff(cols[x][y], cols[x + 1][y])
        return s + (10 ** 6 if x in protected else 0)
    drops = []
    for _ in range(n_drop):
        cols_of = {}
        for y, row in enumerate(grid):
            for xx, name in enumerate(row):
                if name != 'MAPSEC_NONE': cols_of.setdefault(name, set()).add(xx)
        cand = [x for x in range(n) if x not in drops and all(cs - set(drops) - {x} for cs in cols_of.values())]
        best = min(cand, key=score)
        drops.append(best)
    return sorted(drops)

def partition_palette(tile_color_sets, nbanks, per_bank=15, tries=200, seed=7):
    """Choose nbanks colour sets (<= per_bank colours each) so every tile's colour set fits inside one of them.
    Local search on bitmasks: cost = number of tiles that fit no bank (weighted by how often they occur)."""
    rnd = random.Random(seed)
    colors = sorted(set().union(*tile_color_sets))
    bit = {c: 1 << i for i, c in enumerate(colors)}
    from collections import Counter
    cnt = Counter(frozenset(s) for s in tile_color_sets)
    masks = [(sum(bit[c] for c in s_), w) for s_, w in cnt.items()]
    def cost(banks):
        return sum(w for m, w in masks if not any(m & ~b == 0 for b in banks))
    def popc(x): return bin(x).count('1')
    n = len(colors)
    for t in range(tries):
        banks = []
        for _ in range(nbanks):
            cs = rnd.sample(range(n), min(per_bank, n)); banks.append(sum(1 << i for i in cs))
        c = cost(banks)
        for it in range(4000):
            if c == 0: break
            k = rnd.randrange(nbanks)
            b = banks[k]
            inb = [i for i in range(n) if b >> i & 1]; outb = [i for i in range(n) if not b >> i & 1]
            if not outb: continue
            i, j = rnd.choice(inb), rnd.choice(outb)
            nb = (b & ~(1 << i)) | (1 << j)
            old = banks[k]; banks[k] = nb
            c2 = cost(banks)
            if c2 <= c: c = c2
            else: banks[k] = old
        if c == 0:
            return [[colors[i] for i in range(n) if b >> i & 1] for b in banks]
    raise SystemExit('palette partition failed')

def build_page(name, tiles_rc, bank_ids, frame_entries, tile_alloc):
    """tiles_rc: [15][22] tiles (after column drops). Returns 600-entry tilemap list and updates tile_alloc."""
    # palette partition
    sets = [set(c for row in t for c in row) for r in tiles_rc for t in r]
    banks = partition_palette(sets, len(bank_ids))
    cmap = []  # per bank dict color -> idx (1..15)
    for b in banks:
        cmap.append({c: i + 1 for i, c in enumerate(b)})
    def encode(tile):
        cs = set(c for row in tile for c in row)
        for bi, m in enumerate(cmap):
            if cs <= set(m): break
        else: raise SystemExit('tile fits no bank')
        arr = tuple(tuple(cmap[bi][c] for c in row) for row in tile)
        return bi, arr
    def flips(arr):
        yield arr, 0, 0
        yield tuple(r[::-1] for r in arr), 1, 0
        yield tuple(arr[::-1]), 0, 1
        yield tuple(r[::-1] for r in arr[::-1]), 1, 1
    entry = {}
    entry_common = None
    for r in range(H):
        for c in range(W):
            bi, arr = encode(tiles_rc[r][c])
            found = None
            for a2, hf, vf in flips(arr):
                key = (bi, a2)
                if key in tile_alloc['index']:
                    found = (tile_alloc['index'][key], hf, vf); break
            if found is None:
                idx = tile_alloc['next']
                while EXT_TILE_BASE + idx in RESERVED: tile_alloc['tiles'].append(None); idx += 1; tile_alloc['next'] = idx
                tile_alloc['index'][(bi, arr)] = idx; tile_alloc['tiles'].append(arr); tile_alloc['next'] = idx + 1
                found = (idx, 0, 0)
            idx, hf, vf = found
            entry[(r, c)] = (EXT_TILE_BASE + idx) | (hf << 10) | (vf << 11) | (bank_ids[bi] << 12)
            if entry_common is None: pass
    # tilemap: frame from FR, art over cols 4..25 / rows 4..18 with the margin cells (cols 3/26, rows 2,3,19) edge-extended
    tm = list(frame_entries)
    from collections import Counter
    common = Counter(tiles_rc[r][c] for r in range(H) for c in range(W)).most_common(1)[0][0]
    def plain(t): return len(set(c for row in t for c in row)) <= 3
    rc = next((r, c) for r in range(H) for c in range(W) if tiles_rc[r][c] == common)
    entry_common = entry[rc]
    for row in range(2, 20):
        for col in range(3, 27):
            r = min(max(row - 4, 0), H - 1); c = min(max(col - 4, 0), W - 1)
            if (r, c) != (row - 4, col - 4) and not plain(tiles_rc[r][c]):
                # margin cell next to a feature (road, marker): use the page's commonest tile instead of repeating it
                tm[row * 30 + col] = entry_common
            else:
                tm[row * 30 + col] = entry[(r, c)]
    # keep the cancel button (cols 24-26, rows 15-17) from the FR frame
    for row in range(15, 18):
        for col in range(24, 27):
            tm[row * 30 + col] = frame_entries[row * 30 + col]
    return tm, banks, cmap

def main():
    frame = struct.unpack('<600H', open(ROOT + '/graphics/region_map/sevii_123.bin', 'rb').read())
    tile_alloc = {'index': {}, 'tiles': [], 'next': 0}
    pal_banks = {}

    # ---------------- Johto ----------------
    jg = load_pokenav_map(HNS + '/graphics/pokenav/region_map/johtomap.png', HNS + '/graphics/pokenav/region_map/johtomap.bin')
    jgrid = parse_layout(HNS + '/src/data/region_map/region_map_layout_johto.h')   # 15 x 28
    JW = len(jgrid[0]); assert JW == 28 and len(jgrid) == 15
    cols = [[jg[2 + y][1 + x] for y in range(15)] for x in range(28)]
    KEEP = {  # Johto names we keep (new FR MAPSECs); anything else in the HnS grid (Kanto, safari, ...) becomes MAPSEC_NONE
    }
    prot = protected_cols(jgrid) | {25}   # keep one empty column at the right edge: the margin repeats it
    drops = choose_drops(cols, JW - W, prot, jgrid)
    print('Johto drops (HnS x):', drops)
    keepx = [x for x in range(JW) if x not in drops]
    jtiles = [[cols[x][y] for x in keepx] for y in range(15)]
    jtm, jbanks, _ = build_page('johto', jtiles, JOHTO_BANKS, frame, tile_alloc)
    pal_banks['johto'] = jbanks
    jnew = [[jgrid[y][x] for x in keepx] for y in range(15)]

    # ---------------- Hoenn ----------------
    hg = load_pokenav_map(EMR + '/graphics/pokenav/region_map/map.png', EMR + '/graphics/pokenav/region_map/map.bin')
    hgrid = parse_layout(EMR + '/src/data/region_map/region_map_layout.h')
    HWd = len(hgrid[0]); print('Hoenn grid', HWd, len(hgrid))
    # Emerald's Hoenn is 28 cells wide; deleting columns tore its (not tile-aligned) shading, so it is resampled
    # 28 -> 22 cells horizontally with a majority (mode) filter, which keeps every pixel an original Emerald colour.
    SRCW = HWd * 8
    pix = [[hg[2 + (y // 8)][1 + (x // 8)][y % 8][x % 8] for x in range(SRCW)] for y in range(15 * 8)]
    DSTW = W * 8
    scaled = [[None] * DSTW for _ in range(15 * 8)]
    for y in range(15 * 8):
        for x in range(DSTW):
            a0, a1 = x * SRCW / DSTW, (x + 1) * SRCW / DSTW
            cnt = {}
            for sx in range(int(a0), min(SRCW, int(a1 + 0.999999))):
                w = min(sx + 1, a1) - max(sx, a0)
                if w > 1e-9: cnt[pix[y][sx]] = cnt.get(pix[y][sx], 0) + w
            scaled[y][x] = max(cnt.items(), key=lambda kv: (kv[1], kv[0]))[0]
    def reduce_global(img, K):
        cnt = {}
        for row in img:
            for c in row: cnt[c] = cnt.get(c, 0) + 1
        while len(cnt) > K:
            best = None
            for a_, b_ in itertools.combinations(sorted(cnt), 2):
                d = sum((p - q) ** 2 for p, q in zip(a_, b_)) * min(cnt[a_], cnt[b_])
                if best is None or d < best[0]: best = (d, a_, b_)
            _, a_, b_ = best
            lo, hi = (a_, b_) if cnt[a_] < cnt[b_] else (b_, a_)
            cnt[hi] += cnt.pop(lo)
            img = [[hi if c == lo else c for c in row] for row in img]
        return img
    scaled = reduce_global(scaled, HOENN_COLORS)
    def limit_colors(tile, n=6):
        """at most n colours per tile: merge the rarest into its nearest remaining colour"""
        cnt = {}
        for row in tile:
            for c in row: cnt[c] = cnt.get(c, 0) + 1
        while len(cnt) > n:
            rare = min(cnt, key=lambda c: (cnt[c], c))
            near = min((c for c in cnt if c != rare), key=lambda c: sum((a - b) ** 2 for a, b in zip(c, rare)))
            tile = tuple(tuple(near if c == rare else c for c in row) for row in tile)
            cnt[near] += cnt.pop(rare)
        return tile
    htiles = [[limit_colors(tuple(tuple(scaled[r * 8 + yy][c * 8:c * 8 + 8]) for yy in range(8))) for c in range(W)] for r in range(15)]
    print('Hoenn max colours/tile', max(len(set(c for row in t for c in row)) for r in htiles for t in r))
    htm, hbanks, _ = build_page('hoenn', htiles, HOENN_BANKS, frame, tile_alloc)
    pal_banks['hoenn'] = hbanks
    # section grid: source cell x -> int((x + 0.5) * 22 / 28); routes first so towns/cities win collisions
    hnew = [['MAPSEC_NONE'] * W for _ in range(15)]
    order = sorted(((y, x) for y in range(15) for x in range(HWd) if hgrid[y][x] != 'MAPSEC_NONE'),
                   key=lambda yx: (not hgrid[yx[0]][yx[1]].startswith(('MAPSEC_ROUTE_', 'MAPSEC_UNDERWATER')), yx))
    for y, x in order:
        hnew[y][min(W - 1, int((x + 0.5) * W / HWd))] = hgrid[y][x]
    hdrops = []

    # ---------------- sheet + palette ----------------
    tiles = tile_alloc['tiles']
    n = len(tiles)
    rows = (n + 15) // 16
    sheet = np.zeros((rows * 8, 128), dtype=np.uint8)
    for i, t in enumerate(tiles):
        if t is None: continue
        sheet[(i // 16) * 8:(i // 16) * 8 + 8, (i % 16) * 8:(i % 16) * 8 + 8] = np.array(t, dtype=np.uint8)
    im = Image.fromarray(sheet, 'P')
    im.putpalette([v for i in range(16) for v in (i * 17, i * 17, i * 17)] + [0] * (240 * 3))
    os.makedirs(ROOT + '/graphics/region_map', exist_ok=True)
    im.save(ROOT + '/graphics/region_map/region_map_ext.png', bits=4)
    lines = ['JASC-PAL', '0100', '80']
    for key in ('johto', 'hoenn'):
        for b in pal_banks[key]:
            ent = [(0, 0, 0)] + [tuple(v << 3 for v in c) for c in b]
            ent += [(0, 0, 0)] * (16 - len(ent))
            lines += ['%d %d %d' % e for e in ent]
    open(ROOT + '/graphics/region_map/region_map_ext.pal', 'w').write('\n'.join(lines) + '\n')
    for nm, tm in (('johto', jtm), ('hoenn', htm)):
        open(ROOT + '/graphics/region_map/%s.bin' % nm, 'wb').write(struct.pack('<600H', *tm))
    print('ext tiles', n, 'ends at tile', EXT_TILE_BASE + n, '(limit 960)')
    json.dump({'johto_grid': jnew, 'hoenn_grid': hnew, 'johto_drops': drops, 'hoenn_drops': hdrops,
               'ext_tiles': n}, open(os.path.dirname(__file__) + '/page_grids.json', 'w'))

if __name__ == '__main__':
    main()
