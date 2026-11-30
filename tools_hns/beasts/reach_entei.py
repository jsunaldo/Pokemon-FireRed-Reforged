import sys; sys.path.insert(0, "."); import lib, kit
mj = kit.map_json("MtMortar_EnteiChamber"); lay = kit.current_layout(mj["layout"])
w = mj["warp_events"][0]
r = kit.reach(lay, [(w["x"], w["y"])])
o = mj["object_events"][0]
print("entry warp", (w["x"], w["y"]), "| Entei", (o["x"], o["y"]), "| interaction tile", (o["x"], o["y"] + 1),
      "reachable:", (o["x"], o["y"] + 1) in r, "| no Surf needed:", not any(r.values()), "| reachable tiles:", len(r))
