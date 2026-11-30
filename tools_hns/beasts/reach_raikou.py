"""BFS (engine rules, kit.reach) from the plateau entry warp to Raikou's interaction tiles and every warp;
and on Route 43 from the gate arrival to the new cave mouth's approach tile."""
import sys; sys.path.insert(0, ".")
import lib
from lib import kit
N4 = ((1, 0), (-1, 0), (0, 1), (0, -1))
def check(name, start, targets, label):
    mj = kit.map_json(name); lay = kit.current_layout(mj["layout"])
    r = kit.reach(lay, [start], surf=False)
    print(f"[{name}] start {start} reachable tiles: {len(r)}")
    ok = True
    for lab, (tx, ty), kind in targets:
        if kind == "tile": hit = (tx, ty) in r
        else: hit = any((tx + dx, ty + dy) in r for dx, dy in N4)
        print(f"  {lab} @({tx},{ty}) [{kind}]:", "REACHED" if hit else "NOT REACHED")
        ok &= hit
    return ok
if __name__ == "__main__":
    mj = kit.map_json("Route43_StormPlateau")
    w = mj["warp_events"][0]; o = mj["object_events"][0]
    a = check("Route43_StormPlateau", (w["x"], w["y"]), [("exit warp", (w["x"], w["y"]), "tile"), ("Raikou (talk from adjacent)", (o["x"], o["y"]), "adj")], "plateau")
    m43 = kit.map_json("Route43")
    gate = m43["warp_events"][2]            # gate arrival side, the south entrance
    new = [x for x in m43["warp_events"] if x["dest_map"] == "MAP_ROUTE43_STORM_PLATEAU"][0]
    b = check("Route43", (gate["x"], gate["y"] + 1), [("new cave mouth", (new["x"], new["y"]), "tile")], "route")
    print("ALL OK" if a and b else "FAIL")
