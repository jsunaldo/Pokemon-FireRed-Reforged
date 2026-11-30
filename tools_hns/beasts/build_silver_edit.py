"""Edit MtSilver_1F_WaterfallRoom: widen Moltres' door platform (behind the pool-1 waterfall, Ascender-only)
east to a second cave mouth that leads to Suicune's grotto; the right-hand bay under it is filled in.
Uses softfit (greedy) for the flanks because no exact solution exists; leftovers go to the allowlist."""
import sys, json; sys.path.insert(0, ".")
import lib, softfit
LID = "LAYOUT_MT_SILVER_1F_WATERFALL_ROOM"
REGION = (14, 1, 26, 11)
DOOR = (19, 4)
l, base = lib.baseline_blocks(LID)
W = l["width"]
B = lambda x, y: base[y * W + x]
R = lib.raw
stamp = {}
for dx in (-1, 0, 1):
    stamp[(DOOR[0] + dx, DOOR[1] - 1)] = B(13 + dx, 3)     # 28B 28C 28D
    stamp[(DOOR[0] + dx, DOOR[1])] = B(13 + dx, 4)         # 293 294 295
for x in range(15, 22):
    stamp[(x, 5)] = B(13, 5)                               # 281 platform floor
    stamp[(x, 6)] = B(13, 6)                               # 2E1 platform face
stamp[(22, 5)] = B(15, 5)                                  # 2DA
stamp[(22, 6)] = B(15, 6)                                  # 2E2
if __name__ == "__main__":
    cand = sorted({B(x, y) & 0x3FF for y in range(0, 14) for x in range(5, 28)})
    l2, out, changed, viol = softfit.softfit(LID, REGION, stamp, cand)
    lib.write_blocks(l2, out)
    mj = lib.baseline_json("data/maps/MtSilver_1F_WaterfallRoom/map.json")
    mj["warp_events"].append({"x": DOOR[0], "y": DOOR[1], "elevation": 0, "dest_map": "MAP_MT_SILVER_SUICUNE_GROTTO", "dest_warp_id": "0"})
    (lib.ROOT / "data/maps/MtSilver_1F_WaterfallRoom/map.json").write_text(json.dumps(mj, indent=2) + "\n")
    # allowlist requests (approved:false) for the windows no vanilla layout contains
    ap = lib.ROOT / "tools_hns/beasts/lint/map_lint_allow.json"
    al = json.loads(ap.read_text())
    al["entries"] = [e for e in al["entries"] if not (e.get("map") == "MtSilver_1F_WaterfallRoom" and e.get("check") == "tile")]
    P = softfit.T.Pair((l["primary_tileset"], l["secondary_tileset"]))
    import struct
    for (x, y) in viol:
        w = [out[(y + dy) * W + x + dx] & 0x3FF for dy in (0, 1) for dx in (0, 1)]
        al["entries"].append({"map": "MtSilver_1F_WaterfallRoom", "check": "tile", "x": x, "y": y,
                              "ids": [f"{v:03X}" for v in w],
                              "why": "second cave mouth on Moltres' widened door platform: same mouth/platform/face/wall tiles as the existing alcove, joined along the wall; this exact 2x2 seam has no vanilla twin",
                              "approved": False})
    ap.write_text(json.dumps(al, indent=2) + "\n")
    print("changed", len(changed), "remaining violating windows", len(viol), viol)
