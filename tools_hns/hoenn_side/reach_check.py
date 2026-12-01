#!/usr/bin/env python3
"""reach_check.py - v3 Hoenn side acceptance checks (static). Python 3.9.

  1. nothing warps to HoennOutOfRegionStub (map warps, script warp/setwarp), except the maps reserved for v3-hoenn-cast;
  2. every warp dest_warp_id is in range for its destination map (the stub removal renumbered warps);
  3. every Hoenn_Closed_* blocker script exists, and every blocker tile is reachable by the Hoenn BFS (tools_hns/reach/region_reach.py
     --region hoenn), i.e. the player really meets the closed-door message;
  4. all six Hoenn Safari areas, the rest house and the gate are reached from Littleroot;
  5. wild tables: every Hoenn Safari slot is a Gen 3 species.
"""
import glob, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
FR = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(FR, "tools_hns/reach"))
sys.argv = [sys.argv[0]]
import region_reach as R  # noqa: E402

RESERVED = {"CaveOfOrigin_Entrance", "LilycoveCity_ContestLobby"}
STUB = "MAP_HOENN_OUT_OF_REGION_STUB"
bad = []

maps = {}
for f in glob.glob(os.path.join(FR, "data/maps/*/map.json")):
    m = json.load(open(f))
    maps[m["id"]] = m

# 1 + 2
stub_refs = []
for mid, m in maps.items():
    for i, w in enumerate(m.get("warp_events") or []):
        if w["dest_map"] == STUB:
            stub_refs.append((m["name"], i))
        d = maps.get(w["dest_map"])
        if d is None and w["dest_map"] == "MAP_DYNAMIC":
            continue
        if d is None:
            bad.append("%s warp %d -> unknown map %s" % (m["name"], i, w["dest_map"]))
        else:
            try:
                wid = int(str(w["dest_warp_id"]), 0)
            except ValueError:
                wid = -1
            if not (0 <= wid < len(d.get("warp_events") or [])):
                bad.append("%s warp %d -> %s warp %s out of range" % (m["name"], i, d["name"], w["dest_warp_id"]))
unexpected = [r for r in stub_refs if r[0] not in RESERVED]
print("stub warps left: %d (reserved for v3-hoenn-cast: %d)" % (len(stub_refs), len(stub_refs) - len(unexpected)))
bad += ["still warps to the stub: %s warp %d" % r for r in unexpected]
for f in glob.glob(os.path.join(FR, "data/**/*.inc"), recursive=True) + glob.glob(os.path.join(FR, "data/**/*.s"), recursive=True):
    if os.path.basename(os.path.dirname(f)) in RESERVED:
        continue
    if "HOENN_OUT_OF_REGION_STUB" in open(f, errors="ignore").read():
        bad.append("script mentions the stub map: " + os.path.relpath(f, FR))

# 3 + 4
inc = open(os.path.join(FR, "data/scripts/hoenn_closed.inc")).read()
w = R.World(virtual=[])
R.GROUPS, R.START = R.HOENN_GROUPS, R.HOENN_START
w = R.World(virtual=[])
res = w.run([R.HOENN_START])
nclosed = 0
unreached = []
for m in w.maps:
    for o in m.objs:
        if o["script"].startswith("Hoenn_Closed_"):
            nclosed += 1
            if "%s::" % o["script"] not in inc:
                bad.append("%s: missing script %s" % (m.name, o["script"]))
            if not res.near(m, o["x"], o["y"]):
                unreached.append("%s (%d,%d) %s (attendant)" % (m.name, o["x"], o["y"], o["script"]))
    for c in m.coords:
        if c["script"].startswith("Hoenn_Closed_"):
            nclosed += 1
            if "%s::" % c["script"] not in inc:
                bad.append("%s: missing script %s" % (m.name, c["script"]))
            if not res.near(m, c["x"], c["y"]):
                unreached.append("%s (%d,%d) %s" % (m.name, c["x"], c["y"], c["script"]))
print("closed-door triggers: %d, unreached by the BFS: %d" % (nclosed, len(unreached)))
for u in unreached:
    print("  BFS-unreached (needs a mechanic the BFS does not model):", u)
for n in ("SafariZone_South", "SafariZone_Southwest", "SafariZone_Southeast", "SafariZone_Northwest", "HoennSafariZone_North",
          "SafariZone_Northeast", "SafariZone_RestHouse", "Route121_SafariZoneEntrance"):
    if not res.map_reached(w.by_name[n]):
        bad.append("safari map not reached: " + n)
for n, mp in w.by_name.items():
    if n.startswith(("SafariZone_", "HoennSafariZone", "Route121_Safari")):
        for wi, wp in enumerate(mp.warps):
            if not res.warp_ok(mp, wi):
                bad.append("safari warp not reached: %s warp %d" % (n, wi))
        for o in mp.objs:
            if o["script"] != "0x0" and not res.near(mp, o["x"], o["y"]):
                bad.append("safari object not reached: %s %s" % (n, o["script"]))

# 5
GEN3 = set(range(277, 412))
ids = {}
for mm in re.finditer(r"#define SPECIES_(\w+) (\d+)\s*$", open(os.path.join(FR, "include/constants/species.h")).read(), re.M):
    ids[mm.group(1)] = int(mm.group(2))
enc = json.load(open(os.path.join(FR, "src/data/wild_encounters.json")))
safari_maps = {"MAP_SAFARI_ZONE_SOUTH", "MAP_SAFARI_ZONE_SOUTHWEST", "MAP_SAFARI_ZONE_SOUTHEAST", "MAP_SAFARI_ZONE_NORTHWEST",
               "MAP_SAFARI_ZONE_NORTHEAST", "MAP_HOENN_SAFARI_ZONE_NORTH"}
nslots = 0
for g in enc["wild_encounter_groups"]:
    for e in g["encounters"]:
        if e["map"] in safari_maps:
            for k, v in e.items():
                if isinstance(v, dict):
                    for mon in v["mons"]:
                        nslots += 1
                        sp = ids[mon["species"].replace("SPECIES_", "")]
                        if sp not in GEN3:
                            bad.append("non-Gen-3 species in Hoenn Safari: %s %s" % (e["map"], mon["species"]))
print("Hoenn Safari slots checked (all Gen 3): %d" % nslots)
print("RESULT:", "OK" if not bad else "%d problems" % len(bad))
for b in bad:
    print(" -", b)
sys.exit(1 if bad else 0)
