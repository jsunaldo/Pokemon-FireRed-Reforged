"""reach_entei.py - BFS from the entry warp; Rock Smash rock objects count as passable only for the gated pocket check.
Checks Entei, every item ball, every hidden item, every trainer (talk tile) and each trainer's sight line."""
import sys; sys.path.insert(0, "."); import lib, kit
mj = kit.map_json("MtMortar_EnteiChamber"); lay = kit.current_layout(mj["layout"])
w = mj["warp_events"][0]; objs = mj["object_events"]
adj = lambda x, y: [(x + dx, y + dy) for dx, dy in ((0, 1), (1, 0), (-1, 0), (0, -1))]
DIRS = {"MOVEMENT_TYPE_FACE_LEFT": (-1, 0), "MOVEMENT_TYPE_FACE_RIGHT": (1, 0), "MOVEMENT_TYPE_FACE_UP": (0, -1), "MOVEMENT_TYPE_FACE_DOWN": (0, 1)}
ok = True
for label, smash in (("walking only (rocks solid)", False), ("with Rock Smash", True)):
    blocked = {(o["x"], o["y"]) for o in objs if not (smash and "ROCK_SMASH" in o["graphics_id"])}
    r = kit.reach(lay, [(w["x"], w["y"])], blocked=blocked)
    print(f"{label}: {len(r)} tiles, Surf needed: {any(r.values())}")
    for o in objs:
        if "ROCK_SMASH" in o["graphics_id"]:
            continue
        hit = [c for c in adj(o["x"], o["y"]) if c in r]
        tag = o["graphics_id"].replace("OBJ_EVENT_GFX_", "")
        print(f"   {tag:10} ({o['x']},{o['y']}) {o['script'].split('_')[-1]:24} reachable from {hit}")
        if smash and not hit:
            ok = False
        if o["trainer_type"] != "TRAINER_TYPE_NONE":
            dx, dy = DIRS[o["movement_type"]]
            sight = [(o["x"] + dx * k, o["y"] + dy * k) for k in range(1, int(o["trainer_sight_or_berry_tree_id"]) + 1)]
            print(f"      sight {sight}: walkable+reached {[c in r for c in sight]}")
            ok &= all(c in r for c in sight)
    for b in mj["bg_events"]:
        hit = (b["x"], b["y"]) in r
        print(f"   hidden {b['item']} ({b['x']},{b['y']}) reachable: {hit}")
        ok &= hit
print("ALL OK" if ok else "PROBLEM")
