import sys; sys.path.insert(0, "."); import lib, kit
mj = kit.map_json("MtMortar_EnteiChamber"); lay = kit.current_layout(mj["layout"])
r = kit.reach(lay, [(9, 31)])
o = mj["object_events"][0]
print("object", (o["x"], o["y"]), "interaction tile (31,8) reachable:", (31, 8) in r, "no surf needed:", not any(r.values()))
