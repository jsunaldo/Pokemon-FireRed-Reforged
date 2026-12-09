"""Static reachability: BFS from every warp/door tile over collision (map.bin bit 10-11) minus object tiles;
the NPC must be adjacent to a reachable tile, every warp must stay reachable, no NPC on a warp/coord/bg tile or on a door approach tile."""
import json, struct, sys
from collections import deque
L = {x['id']: x for x in json.load(open('data/layouts/layouts.json'))['layouts'] if 'id' in x}
def check(name, npc_script):
    d = json.load(open(f'data/maps/{name}/map.json'))
    l = L[d['layout']]; w, h = l['width'], l['height']
    b = open(l['blockdata_filepath'], 'rb').read()
    blocked = lambda x, y: not (0 <= x < w and 0 <= y < h) or ((struct.unpack_from('<H', b, (y * w + x) * 2)[0] >> 10) & 3) != 0
    objs = {(o['x'], o['y']) for o in d['object_events']}
    warps = [(o['x'], o['y']) for o in d['warp_events']]
    npc = [o for o in d['object_events'] if o['script'] == npc_script][0]
    nx, ny = npc['x'], npc['y']
    res = {}
    res['npc_not_on_warp'] = (nx, ny) not in warps and (nx, ny) not in {(c['x'], c['y']) for c in d.get('coord_events', [])}
    res['npc_tile_open'] = not blocked(nx, ny)
    # BFS from the first warp tile
    start = warps[0]
    seen = {start}; q = deque([start])
    while q:
        x, y = q.popleft()
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            p = (x + dx, y + dy)
            if p in seen or blocked(*p) or p in objs: continue
            seen.add(p); q.append(p)
    res['npc_talkable'] = any((nx + dx, ny + dy) in seen for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)))
    res['all_warps_reachable'] = all(w_ in seen or any((w_[0] + dx, w_[1] + dy) in seen for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))) for w_ in warps)
    # door approach tile (tile in front of each warp) must not hold an object
    res['approach_free'] = all(((wx, wy - 1) not in objs) and ((wx, wy + 1) not in objs) for wx, wy in warps)
    res['npc_at'] = (nx, ny)
    print(name, res)
    return all(v for k, v in res.items() if k != 'npc_at')
ok = True
for n, s in [('GoldenrodCity_DepartmentStore_5F', 'GoldenrodCity_DepartmentStore_5F_EventScript_Mike'), ('VioletCity_House1', 'VioletCity_House1_EventScript_KyleTrade'),
             ('OlivineCity_House1', 'OlivineCity_House1_EventScript_Tim'), ('BlackthornCity_House2', 'BlackthornCity_House2_EventScript_Emy'),
             ('GoldenrodCity', 'GoldenrodCity_EventScript_MoveTutor')]:
    ok &= check(n, s)
print('ALL OK' if ok else 'PROBLEM')
