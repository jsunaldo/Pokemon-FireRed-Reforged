"""Route 43 entrance: the vanilla cave-mouth stamp (cap 068 069 069 069 06A / face 078 079 0A9 079 07A, grass below)
at x5..9, y38..39, door (7,39). Only the cells the exact vanilla-window rule forces to change are re-tiled
(growing free region, r43_grow.py); everything else keeps its vanilla id. Idempotent (works from the v3 baseline)."""
import sys, json; sys.path.insert(0, ".")
import lib, r43_grow, scan_r43 as s
DOOR = (7, 39)
if __name__ == "__main__":
    out, F, st = r43_grow.grow(*DOOR)
    l, base = lib.baseline_blocks("LAYOUT_ROUTE43")
    W, H = l["width"], l["height"]
    P = s.P
    blocks = list(base)
    ch = 0
    for (x, y), mid in out.items():
        i = y * W + x
        if mid == (base[i] & 0x3FF) and (x, y) not in st:
            continue
        if (x, y) in st:
            col, el = (0, 3) if mid == 0xA9 else (1, 0)
        else:
            col, el = lib._guess_attr(P, mid, base, W, x, y)
            if mid in (0x000, 0x001, 0x008, 0x009, 0x004, 0x00D):
                col, el = 0, 3
        blocks[i] = lib.raw(mid, col, el); ch += 1
    lib.write_blocks(l, blocks)
    print("changed cells", ch)
    for y in range(34, 46):
        print(y, " ".join(f"{blocks[y*W+x]&0x3FF:03X}" for x in range(0, 14)))
    p = lib.ROOT / "data/maps/Route43/map.json"
    mj = json.loads(p.read_text())
    for w in mj["warp_events"]:
        if w["dest_map"] == "MAP_ROUTE43_STORM_PLATEAU":
            w["x"], w["y"] = DOOR
    p.write_text(json.dumps(mj, indent=2) + "\n")
