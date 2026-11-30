"""build_silver_edit_b.py - option B (clean, no gate) entrance to Suicune's basin.

MtSilver_1F_WaterfallRoom keeps its baseline blockdata except that the existing vanilla cave mouth at (50,5)
(294, placed blocked in the baseline) is made enterable: collision 0, elevation 0, exactly as the vanilla
mouth at (13,4) is placed, and the 2x2 boulder at (50..51,7..8) that sealed the snow pocket under it off from
the snow field (warp 3 side) is cleared to plain snow floor. Warp 7 -> MtSilver_SuicuneGrotto warp 0 sits on
the mouth. Zero new tile windows (every 2x2 window still occurs in a vanilla layout on this pair)."""
import sys, json; sys.path.insert(0, ".")
import lib

LID = "LAYOUT_MT_SILVER_1F_WATERFALL_ROOM"
DOOR = (50, 5)
if __name__ == "__main__":
    l, base = lib.baseline_blocks(LID)
    W = l["width"]
    ref = base[4 * W + 13]                      # vanilla enterable mouth (Moltres' door)
    i = DOOR[1] * W + DOOR[0]
    assert base[i] & 0x3FF == ref & 0x3FF == 0x294
    out = list(base)
    out[i] = ref
    floor = base[10 * W + 48]                   # 291 snow floor, walkable
    for (x, y) in ((50, 7), (51, 7), (50, 8), (51, 8)):
        out[y * W + x] = floor
    lib.write_blocks(l, out)
    mj = lib.baseline_json("data/maps/MtSilver_1F_WaterfallRoom/map.json")
    mj["warp_events"].append({"x": DOOR[0], "y": DOOR[1], "elevation": 0, "dest_map": "MAP_MT_SILVER_SUICUNE_GROTTO", "dest_warp_id": "0"})
    (lib.ROOT / "data/maps/MtSilver_1F_WaterfallRoom/map.json").write_text(json.dumps(mj, indent=2) + "\n")
    ap = lib.ROOT / "tools_hns/beasts/lint/map_lint_allow.json"
    al = json.loads(ap.read_text())
    al["entries"] = [e for e in al["entries"] if not (e.get("map") == "MtSilver_1F_WaterfallRoom" and e.get("check") == "tile")]
    ap.write_text(json.dumps(al, indent=2) + "\n")
    print("option B written: warp 7 on the vanilla mouth", DOOR)
