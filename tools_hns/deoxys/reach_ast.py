"""reach_ast.py - engine-rule BFS on the BUILT SpaceAsteroid from the launch arrival tile (no Surf: the void is
collision 1 anyway). Checks Deoxys, the stone, the item ball, the capsule (talk tiles) and the hidden item."""
import json, sys
sys.path.insert(0, '.'); sys.path.insert(0, 'lint/crown_v2')
import kit, write_asteroid as WA
mj = kit.map_json('SpaceAsteroid')
lay = kit.current_layout(mj['layout'])
objs = {(o['x'], o['y']) for o in mj['object_events']}
r = kit.reach(lay, [WA.ARRIVAL], blocked=objs, surf=True)
surfed = [c for c, s in r.items() if s]
ok = True
def nb(c): return [(c[0] + 1, c[1]), (c[0] - 1, c[1]), (c[0], c[1] + 1), (c[0], c[1] - 1)]
for o in mj['object_events']:
    c = (o['x'], o['y'])
    hit = any(n in r for n in nb(c))
    onwall = lay.col(*c)
    need = o['graphics_id'] != 'OBJ_EVENT_GFX_INVISIBLE'
    print('%-28s %s talk-reachable=%s on_collision=%s' % (o['graphics_id'], c, hit, bool(onwall)))
    if need: ok &= hit and not onwall
for b in mj['bg_events']:
    c = (b['x'], b['y'])
    print('%-28s %s reachable=%s' % (b['type'], c, c in r)); ok &= c in r
print('arrival walkable:', not lay.col(*WA.ARRIVAL), ' surf-only tiles:', len(surfed), ' reachable tiles:', len(r))
print('BFS', 'PASS' if ok and not surfed else 'FAIL')
