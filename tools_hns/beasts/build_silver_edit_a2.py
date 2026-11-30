"""build_silver_edit_a2.py DX LO HI - option A (Ascender-gated) entrance to Suicune's basin, reduced-seam variant.

Moltres' door platform in MtSilver_1F_WaterfallRoom (reached only by climbing the pool-1 waterfall with the
Ascender, then the stairs) is widened to x LO..HI and a second cave mouth (the alcove's own 3x2 cap+mouth
stamp) is cut at (DX,4). The flanks are filled by softfit (greedy, vanilla ids from the room); the windows
that have no vanilla twin are written to the lint allowlist as unapproved requests.
Default 16 11 17 (9 non-vanilla windows, down from 14 in build_silver_edit.py)."""
import sys, json; sys.path.insert(0, ".")
import lib, softfit
import wr_try as w

if __name__ == "__main__":
    dx, lo, hi = (int(v) for v in (sys.argv[1:4] or (16, 11, 17)))
    cand = sorted({w.B(x, y) & 0x3FF for y in range(0, 14) for x in range(5, 28)})
    st = w.variant(dx, lo, hi)
    reg = (min(lo, dx - 1) - 2, 1, max(hi, dx + 1) + 2, 9)
    l2, out, changed, viol = softfit.softfit(w.LID, reg, st, cand)
    lib.write_blocks(l2, out)
    mj = lib.baseline_json("data/maps/MtSilver_1F_WaterfallRoom/map.json")
    mj["warp_events"].append({"x": dx, "y": 4, "elevation": 0, "dest_map": "MAP_MT_SILVER_SUICUNE_GROTTO", "dest_warp_id": "0"})
    (lib.ROOT / "data/maps/MtSilver_1F_WaterfallRoom/map.json").write_text(json.dumps(mj, indent=2) + "\n")
    ap = lib.ROOT / "tools_hns/beasts/lint/map_lint_allow.json"
    al = json.loads(ap.read_text())
    al["entries"] = [e for e in al["entries"] if not (e.get("map") == "MtSilver_1F_WaterfallRoom" and e.get("check") == "tile")]
    W = l2["width"]
    for (x, y) in viol:
        ids = [out[(y + b) * W + x + a] & 0x3FF for b in (0, 1) for a in (0, 1)]
        al["entries"].append({"map": "MtSilver_1F_WaterfallRoom", "check": "tile", "x": x, "y": y, "ids": [f"{v:03X}" for v in ids],
                              "why": "second cave mouth on Moltres' widened door platform (Ascender-gated): same cap/mouth/platform/face tiles as the existing alcove; this seam has no vanilla twin",
                              "approved": False})
    ap.write_text(json.dumps(al, indent=2) + "\n")
    print("changed", len(changed), "non-vanilla windows", len(viol), viol)
