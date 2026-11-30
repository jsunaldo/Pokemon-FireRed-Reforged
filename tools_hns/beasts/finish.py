"""finish.py - write the solved basin into the worktree (layout, map.json). usage: finish.py [/tmp/basin_sol.pkl]"""
import sys, pickle, json; sys.path.insert(0, ".")
import build_suicune2 as B, lib
T = lib.T
sol = pickle.load(open(sys.argv[1] if len(sys.argv) > 1 else "/tmp/basin_sol.pkl", "rb"))
rows = B.mask(); H, W = len(rows), len(rows[0])
P = T.Pair(B.PAIR)
blocks = []
for y in range(H):
    for x in range(W):
        mid = sol[(x, y)]
        cl = B.CLASSES[rows[y][x]]
        if mid not in cl["domain"]:
            cl = next((v for k, v in B.CLASSES.items() if mid in v["domain"]), cl)
        if (x, y) == B.DOOR:
            col, el = 0, 3
        else:
            _, col, el = P.block(mid, cl.get("elev"), cl.get("col"))
        blocks.append(lib.raw(mid, col, el))
lid = lib.register_layout(B.NAME, W, H, *B.PAIR, blocks, (0x71,) * 4)
obj = {"local_id": "LOCALID_MT_SILVER_SUICUNE_GROTTO_SUICUNE", "graphics_id": "OBJ_EVENT_GFX_SUICUNE",
       "x": B.SUICUNE[0], "y": B.SUICUNE[1], "elevation": 3, "movement_type": "MOVEMENT_TYPE_FACE_LEFT",
       "movement_range_x": 0, "movement_range_y": 0, "trainer_type": "TRAINER_TYPE_NONE",
       "trainer_sight_or_berry_tree_id": "0", "script": "MtSilver_SuicuneGrotto_EventScript_Suicune", "flag": "0"}
warp = {"x": B.DOOR[0], "y": B.DOOR[1], "elevation": 0, "dest_map": "MAP_MT_SILVER_1F_WATERFALL_ROOM", "dest_warp_id": "7"}
lib.write_map_json(B.NAME, lid, "MUS_VIRIDIAN_FOREST", "MAPSEC_MT_SILVER", map_type="MAP_TYPE_ROUTE", weather="WEATHER_NONE",
                   objects=[obj], warps=[warp])
print("written", lid)
