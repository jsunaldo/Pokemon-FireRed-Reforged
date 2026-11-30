"""reach_entei.py - BFS from the entry warp; Rock Smash rock objects count as passable only for the gated pocket check."""
import sys; sys.path.insert(0, "."); import lib, kit
mj = kit.map_json("MtMortar_EnteiChamber"); lay = kit.current_layout(mj["layout"])
w = mj["warp_events"][0]; objs = mj["object_events"]
ent = [o for o in objs if "ENTEI" in o["graphics_id"]][0]
item = [o for o in objs if "ITEM_BALL" in o["graphics_id"]][0]
adj = lambda o: [(o["x"] + dx, o["y"] + dy) for dx, dy in ((0, 1), (1, 0), (-1, 0), (0, -1))]
for label, smash in (("walking only (rocks solid)", False), ("with Rock Smash", True)):
    blocked = {(o["x"], o["y"]) for o in objs if not (smash and "ROCK_SMASH" in o["graphics_id"])}
    r = kit.reach(lay, [(w["x"], w["y"])], blocked=blocked)
    print(f"{label}: entry warp {(w['x'], w['y'])}; Entei tile reachable from {[c for c in adj(ent) if c in r]}; "
          f"item ball tile reachable from {[c for c in adj(item) if c in r]}; exit warp is the entry itself; Surf needed: {any(r.values())}; {len(r)} tiles")
