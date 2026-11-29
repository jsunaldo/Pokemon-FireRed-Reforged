#!/usr/bin/env python3
"""Static reachability check for Johto gyms: can the player walk from the entrance warp to a tile next to the leader?
Collision from map.bin bits 10-11; blockers = object events (+extra), non-entrance warps (they fire on step)."""
import json, sys, os, struct, collections
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

def load(mapname):
    m = json.load(open('%s/data/maps/%s/map.json' % (ROOT, mapname)))
    lay = [l for l in json.load(open(ROOT + '/data/layouts/layouts.json'))['layouts'] if l.get('id') == m['layout']][0]
    b = open(ROOT + '/' + lay['blockdata_filepath'], 'rb').read()
    w, h = lay['width'], lay['height']
    grid = [[struct.unpack_from('<H', b, (y * w + x) * 2)[0] for x in range(w)] for y in range(h)]
    return m, lay, grid

def reach(mapname, extra_blockers=(), goal=None, ignore_warps=False, verbose=True):
    m, lay, grid = load(mapname)
    w, h = lay['width'], lay['height']
    blocked = set()
    for y in range(h):
        for x in range(w):
            if (grid[y][x] >> 10) & 3:
                blocked.add((x, y))
    objs = {(o['x'], o['y']) for o in m['object_events']}
    warps = [(wp['x'], wp['y']) for wp in m['warp_events']]
    start = warps[0]
    wset = set(warps[1:]) if not ignore_warps else set()
    seen = {start}
    dq = collections.deque([start])
    while dq:
        x, y = dq.popleft()
        for dx, dy in ((1,0),(-1,0),(0,1),(0,-1)):
            n = (x+dx, y+dy)
            if not (0 <= n[0] < w and 0 <= n[1] < h) or n in seen or n in blocked or n in wset:
                continue
            if n in objs or n in extra_blockers:
                continue
            seen.add(n); dq.append(n)
    return m, seen, objs, start

if __name__ == '__main__':
    name = sys.argv[1]
    m, seen, objs, start = reach(name)
    print(name, 'start', start, 'reachable tiles', len(seen), 'warps', len(m['warp_events']))
    for o in m['object_events']:
        near = [(o['x']+dx, o['y']+dy) for dx, dy in ((1,0),(-1,0),(0,1),(0,-1)) if (o['x']+dx, o['y']+dy) in seen]
        print('  obj', o.get('graphics_id'), (o['x'], o['y']), 'adjacent reachable:', near[:2])

def min_wall_path(mapname, start, goal_tiles, keep_blocked=(), bbox=None):
    """Dijkstra: cost 1 per wall tile crossed (0 for floor). Returns list of wall tiles to open."""
    import heapq
    m, lay, grid = load(mapname)
    w, h = lay['width'], lay['height']
    objs = {(o['x'], o['y']) for o in m['object_events']}
    warps = set((wp['x'], wp['y']) for wp in m['warp_events'][1:])
    dist = {start: 0}; prev = {}
    pq = [(0, start)]
    goal = None
    while pq:
        dcur, cur = heapq.heappop(pq)
        if dist.get(cur, 1e9) < dcur: continue
        if cur in goal_tiles:
            goal = cur; break
        x, y = cur
        for dx, dy in ((1,0),(-1,0),(0,1),(0,-1)):
            n = (x+dx, y+dy)
            if not (1 <= n[0] < w-1 and 1 <= n[1] < h-1) or n in objs or n in warps or n in keep_blocked: continue
            if bbox and not (bbox[0] <= n[0] <= bbox[2] and bbox[1] <= n[1] <= bbox[3]): continue
            wall = (grid[n[1]][n[0]] >> 10) & 3
            c = dcur + (1 if wall else 0) + 0.001
            if c < dist.get(n, 1e9):
                dist[n] = c; prev[n] = cur; heapq.heappush(pq, (c, n))
    path = []; cur = goal
    while cur != start:
        path.append(cur); cur = prev[cur]
    path.reverse()
    return [p for p in path if (grid[p[1]][p[0]] >> 10) & 3], path, grid
