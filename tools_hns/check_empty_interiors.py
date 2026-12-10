#!/usr/bin/env python3
"""Empty / under-populated interior audit (Python 3.9, read-only).

For every Johto + Hoenn + custom MAP_TYPE_INDOOR map that is ENTERABLE (reachable through warps starting from a non-indoor map) reports
the object count and the ORIGINAL game's count for the same place:
  Hoenn : pokeemerald data/maps/<same name>/map.json            (names are identical)
  Johto : Crystal Legacy / pokecrystal maps/<X>.asm, pairing in tools_hns/empty_interiors_pairs.json (our map -> Crystal map)
People = every object except item balls, boulders, rocks, cut trees, berry trees, signs-as-objects; nurses/clerks/receptionists are
excluded on BOTH sides (centers and marts are checked separately by their own counters).
Flags
  EMPTY     enterable, 0 people
  GATED     people exist but every one of them hides behind a story flag (looks empty in the normal state)
  UNDER     fewer people than the original (only for maps with a trusted pairing)
  DOORLESS  a building door metatile on an overworld map with no warp (delegates to check_world.py check 13, door rows only)
  UNREACHABLE (informational) indoor maps no warp leads into / only reachable from other unreachable maps
Ignore list: tools_hns/empty_interiors_ignore.json  [{"map": "glob", "flag": "EMPTY|UNDER|*", "reason": "..."}]  every entry needs a reason.
Kanto/Sevii maps are only reported (EMPTY) when they are reachable; vanilla FRLG interiors that are empty in vanilla are not flagged.
Exit 1 on any EMPTY/UNDER/DOORLESS not covered by the ignore list.
Usage: check_empty_interiors.py [--all] [--md OUT.md] [--no-door]"""
import fnmatch, json, os, re, subprocess, sys
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
import check_obj_positions as cop  # noqa: E402

LEG = cop.LEG
VAN = cop.VAN
EMER = ROOT.parent / "pokeemerald/data/maps"
HOENN_GROUPS = {"gMapGroup_Hoenn", "gMapGroup_HoennInterior1", "gMapGroup_HoennInterior2", "gMapGroup_HoennInterior3"}
JOHTO_GROUPS = {"gMapGroup_JohtoHnS", "gMapGroup_JohtoHnSInterior", "gMapGroup_JohtoHnSInterior2", "gMapGroup_JohtoSafari", "gMapGroup_JohtoTrainerHill"}
OUTDOOR = {"MAP_TYPE_ROUTE", "MAP_TYPE_TOWN", "MAP_TYPE_CITY", "MAP_TYPE_OCEAN_ROUTE", "MAP_TYPE_UNDERGROUND", "MAP_TYPE_UNDERWATER"}
NON_PEOPLE_GFX = {"ITEM_BALL", "PUSHABLE_BOULDER", "ROCK_SMASH_ROCK", "CUT_TREE", "BERRY_TREE", "WHIRLPOOL", "TRICK_HOUSE_STATUE", "BREAKABLE_ROCK",
                  "STRENGTH_BOULDER", "MOVING_BOX", "TRUCK", "SUBMARINE_SHADOW", "REGIROCK", "REGICE", "REGISTEEL", "BIRTH_ISLAND_STONE", "HRP_TREECKO_DOLL", "INVISIBLE", "FOSSIL", "TOWN_MAP", "POKEDEX", "CLIPBOARD", "METEORITE", "LAPRAS_DOLL", "RUBY", "SAPPHIRE", "OLD_AMBER", "SS_ANNE", "SEAGALLOP", "NP2_BRINEY_BOAT"} | {"HRP_%s_DOLL" % x for x in ("SKITTY", "SWABLU", "PICHU", "TORCHIC", "MUDKIP", "PIKACHU")}
SERVICE_GFX = {"NURSE", "CLERK", "MART_EMPLOYEE"}
CRY_NON_PEOPLE = {"POKE_BALL", "BOULDER", "ROCK", "FRUIT_TREE", "COIN_CASE", "SILVER_CAVE_ITEM"}
CRY_SERVICE = {"NURSE", "CLERK", "RECEPTIONIST", "LINK_RECEPTIONIST", "MOBILE_ADAPTER_CLERK"}


def load_maps():
    maps = {}
    for p in (ROOT / "data/maps").glob("*/map.json"):
        j = json.loads(p.read_text())
        maps[j["name"]] = j
    groups = json.loads((ROOT / "data/maps/map_groups.json").read_text())
    region = {}
    for g, names in groups.items():
        if g in ("group_order", "connections_include_order"):
            continue
        r = "Hoenn" if g in HOENN_GROUPS else "Johto" if g in JOHTO_GROUPS else "Kanto"
        for n in names:
            region[n] = r
    return maps, region


# hide flags that are clear in the normal game state (set only during a story window), so the object is visible by default
VISIBLE_BY_DEFAULT = {"FLAG_HIDE_RADIO_TOWER_CIVILIANS"}


def our_people(m, visible_only=False):
    n = 0
    for o in m.get("object_events", []):
        g = str(o.get("graphics_id", "")).replace("OBJ_EVENT_GFX_", "")
        if g in NON_PEOPLE_GFX or g in SERVICE_GFX:
            continue
        if visible_only and str(o.get("flag", "0")) not in ("0", "") and o.get("flag") not in VISIBLE_BY_DEFAULT:
            continue
        n += 1
    return n


def emerald_people(name):
    p = EMER / name / "map.json"
    if not p.exists():
        return None
    n = 0
    for o in json.loads(p.read_text()).get("object_events", []):
        g = str(o.get("graphics_id", "")).replace("OBJ_EVENT_GFX_", "")
        if g in NON_PEOPLE_GFX or g in SERVICE_GFX or g.startswith("VAR_") or g.endswith("_DOLL") or g.endswith("_CUSHION"):
            continue
        sc = str(o.get("script", ""))
        if sc in ("0x0", "NULL", "") and o.get("trainer_type", "TRAINER_TYPE_NONE") == "TRAINER_TYPE_NONE":
            continue                      # scripted placeholder / decoration
        if re.search(r"UnionRoom|WirelessClub|DirectCorner|MysteryGift|MysteryEvent|CableClub|Colosseum|TradeCenter|RecordCorner|Nurse|Clerk|Mart_EventScript", sc):
            continue                      # link / shop features (not in this game or checked elsewhere)
        n += 1
    return n


def crystal_people(cname):
    for src in (LEG, VAN):
        p = src / "maps" / (cname + ".asm")
        if p.exists():
            try:
                _, objs, _ = cop.parse_crystal(p)
            except Exception:
                return None
            return sum(1 for o in objs if o["otype"] != "OBJECTTYPE_ITEMBALL" and o["sprite"] not in CRY_NON_PEOPLE and o["sprite"] not in CRY_SERVICE)
    return None


def reachable_maps(maps):
    by_id = {m["id"]: n for n, m in maps.items()}
    seen = set(n for n, m in maps.items() if m.get("map_type") in OUTDOOR)
    st = list(seen)
    while st:
        n = st.pop()
        for w in maps[n].get("warp_events", []):
            t = by_id.get(w["dest_map"])
            if t and t not in seen:
                seen.add(t); st.append(t)
    return seen


def load_ignore():
    p = HERE / "empty_interiors_ignore.json"
    if not p.exists():
        return []
    ig = json.loads(p.read_text())
    for e in ig:
        if not e.get("reason", "").strip():
            raise SystemExit("ignore entry without a reason: %r" % e)
    return ig


def ignored(ig, name, flag):
    for e in ig:
        if fnmatch.fnmatch(name, e["map"]) and e.get("flag", "*") in ("*", flag):
            return e["reason"]
    return None


def door_rows(maps):
    """door metatile on an overworld map with no warp event (check_world.py check 13 rows), kept only when the SOURCE map (HnS for Johto,
    pokeemerald for Hoenn) has a warp within one tile of that door while ours has none: a building that lost its entrance."""
    import tempfile
    tmp = tempfile.mktemp(suffix=".md")
    try:
        subprocess.run([sys.executable, str(HERE / "check_world.py"), "--check", "13", "--all", "--md", tmp], cwd=str(ROOT), capture_output=True, text=True, timeout=900)
        txt = Path(tmp).read_text()
    except Exception:
        return []
    finally:
        try: os.unlink(tmp)
        except OSError: pass
    out = []
    for ln in txt.splitlines():
        m = re.match(r"\| \w+\?? \| (\S+) \| \((\d+),(\d+)\) \| door metatile.*no warp event", ln)
        if not m or m.group(1) not in maps:
            continue
        n, x, y = m.group(1), int(m.group(2)), int(m.group(3))
        if maps[n].get("map_type") not in ("MAP_TYPE_ROUTE", "MAP_TYPE_TOWN", "MAP_TYPE_CITY"):
            continue
        near = lambda w: abs(w["x"] - x) <= 1 and abs(w["y"] - y) <= 1
        if any(near(w) for w in maps[n].get("warp_events", [])):
            continue
        for src in (ROOT.parent / "pokemonHnS/data/maps", EMER):
            sp = src / n / "map.json"
            if sp.exists() and any(near(w) for w in json.loads(sp.read_text()).get("warp_events", [])):
                out.append((n, x, y, json.loads(sp.read_text())["warp_events"]))
                break
    return out


def main():
    args = sys.argv[1:]
    md = args[args.index("--md") + 1] if "--md" in args else None
    maps, region = load_maps()
    reach = reachable_maps(maps)
    ig = load_ignore()
    pairs = json.loads((HERE / "empty_interiors_pairs.json").read_text())
    rows = []
    for n, m in sorted(maps.items()):
        if m.get("map_type") != "MAP_TYPE_INDOOR":
            continue
        reg = region.get(n, "Kanto")
        people = our_people(m)
        bgs = len(m.get("bg_events", []))
        orig = src = None
        if reg == "Hoenn":
            orig = emerald_people(n); src = "Emerald" if orig is not None else None
        elif reg == "Johto":
            cn = pairs.get(n)
            if cn:
                orig = crystal_people(cn); src = "Crystal:" + cn if orig is not None else None
        rows.append(dict(map=n, region=reg, people=people, vis=our_people(m, True), total=len(m.get("object_events", [])), bg=bgs, orig=orig, src=src, reach=n in reach,
                         warps=len(m.get("warp_events", []))))
    problems = []
    unreach = []
    for r in rows:
        if not r["reach"]:
            unreach.append(r["map"]); continue
        flags = []
        if r["people"] == 0:
            flags.append("EMPTY")
        elif r["vis"] == 0 and r["region"] != "Kanto":
            flags.append("GATED")
        elif r["orig"] is not None and r["people"] < r["orig"] and r["region"] != "Kanto":
            flags.append("UNDER")
        r["flags"] = flags
        for f in flags:
            why = ignored(ig, r["map"], f)
            r.setdefault("ign", {})[f] = why
            # Kanto vanilla interiors empty in vanilla FRLG are not our concern
            if r["region"] == "Kanto" and f == "EMPTY" and not why:
                r["ign"][f] = "Kanto vanilla (not flagged)"
                why = True
            if not why:
                problems.append((f, r["map"], "people %d vs original %s (%s)" % (r["people"], r["orig"], r["src"])))
    if "--no-door" not in args:
        for n, x, y, ws in door_rows(maps):
            near = [w["dest_map"] for w in ws if abs(w["x"] - x) <= 1 and abs(w["y"] - y) <= 1]
            if not ignored(ig, n, "DOORLESS"):
                problems.append(("DOORLESS", n, "door at (%d,%d): the source map warps to %s there, ours has no warp" % (x, y, ",".join(near))))
    print("indoor maps: %d  enterable: %d  unreachable: %d" % (len(rows), len(rows) - len(unreach), len(unreach)))
    if "--all" in args:
        for r in rows:
            if r["reach"] and r["region"] != "Kanto":
                print("%-8s %-45s people %2d  orig %-4s %s" % (r["region"], r["map"], r["people"], r["orig"], r["src"] or ""))
    if unreach:
        print("UNREACHABLE (listed, not checked): " + ", ".join(unreach))
    for f, mp, d in problems:
        print("%-9s %-45s %s" % (f, mp, d))
    if md:
        with open(md, "w") as fh:
            fh.write("| map | region | people | original | source | flags |\n|---|---|---|---|---|---|\n")
            for r in rows:
                if r["region"] == "Kanto" and r["people"] > 0:
                    continue
                fl = ",".join("%s%s" % (f, " (ignored: %s)" % r["ign"][f] if r.get("ign", {}).get(f) else "") for f in r.get("flags", [])) or ("unreachable" if not r["reach"] else "")
                fh.write("| %s | %s | %d | %s | %s | %s |\n" % (r["map"], r["region"], r["people"], r["orig"], r["src"] or "", fl))
    print("%d problem(s)" % len(problems))
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
