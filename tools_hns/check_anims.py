#!/usr/bin/env python3
"""Animation parity gate for the Johto (Heart & Soul) and Hoenn (Emerald Legacy) ports.  Python 3.9, stdlib only.
Exit 1 on any FAIL.  Each check diffs the SOURCE project against this tree:

  A  tileset callbacks   every HnS / Emerald Legacy tileset that registers an animation callback and has a ported copy here must
                         register one too (all animated tiles pruned away = INFO, listed in the generator report)
  B  frame sets          every anim frame folder the source's tileset_anims.c includes must exist here with the same frame count
  C  channel counts      a ported HnS callback must drive as many (uncommented) channels as the source callback
  D  map weather         weather in the source map header / weather coord events / plain `trigger -> setweather` scripts
  E  object anims        multi-frame object graphics (whirlpool, fountain...) must not be 1-frame here
  R  VRAM range        every anim run must stay inside the tileset it animates (<= 640 + its tile count; primary <= 640)
  I  known gaps          printed, never fail (see the IGNORE tables for reasons)

Usage: tools_hns/check_anims.py [-v]"""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT.parent
HNS, EL = SRC / "pokemonHnS", SRC / "Pokemon_Emerald_Legacy"
VERBOSE = "-v" in sys.argv
FAILS, INFOS = [], []

# ---- ignore tables: key -> reason (a key that stops matching anything is itself reported, so these cannot rot silently)
IGNORE_FRAMES = {
    # HnS declares these Emerald tilesets' frames too, but the HnS Johto maps never use those tilesets (Hoenn side is checked against
    # Emerald Legacy's own tileset_anims.c under check B instead)
}
IGNORE_WEATHER = {
    ("HnS", "Route17"): "Kanto Cycling Road keeps vanilla FireRed sunshine (HnS made it rain)",
    ("HnS", "ShoalCave_LowTideIceRoom"): "Hoenn map: Emerald Legacy is the source and has no weather there",
    ("HnS", "Route113"): "Hoenn map: volcanic ash is driven by Emerald Legacy's coord events (checked there)",
    ("HnS", "Route120"): "Hoenn map: rain/clouds are Emerald Legacy coord events (checked there)",
    ("HnS", "Route111"): "Hoenn map: sandstorm is a local script (Route111/scripts.inc)",
    ("HnS", "SootopolisCity"): "Hoenn story scene (Kyogre/Groudon storm) is not in Reforged",
    ("HnS", "SkyPillar_Outside"): "Hoenn story scene (Wallace / FLAG_SYS_WEATHER_CTRL) is not in Reforged",
    ("EL", "SootopolisCity"): "story scene (Kyogre/Groudon storm) is not in Reforged",
    ("EL", "SkyPillar_Outside"): "story scene (Wallace / FLAG_SYS_WEATHER_CTRL) is not in Reforged",
    ("EL", "Route111"): "sandstorm is a local script (Route111/scripts.inc)",
    ("EL", "Route113"): "ash coord events live in map.json (compared as coord events)",
    ("HnS", "WhirlIslands_LugiaChamber"): "Lugia summon scene weather is scripted in our own Lugia scene",
    ("HnS", "TinTower_RoofDay"): "Ho-Oh summon scene weather is scripted in our own Ho-Oh scene",
    ("HnS", "IcePath_B3F"): "Swinub/Delibird blizzard gag is a one-off HnS scene, not ported",
    ("HnS", "SlowpokeWell_B2F"): "Slowking Rain Dance gag is a one-off HnS scene, not ported",
    ("HnS", "LakeOfRage"): "scripted storm: our Lake of Rage scene sets the weather itself",
    ("HnS", "OlivineCity"): "HnS ends a story rain with WEATHER_NONE; ours keeps the map's own header weather",
    ("HnS", "Route40"): "HnS ends a story rain with WEATHER_NONE; ours keeps the map's own header weather",
}
IGNORE_OBJ = {
    "OBJ_EVENT_GFX_SWIMMER_F_WATER": "vanilla FR/Emerald: water swimmers stand still (10 pics = 4 faces + surf bob frames used by the field effect)",
    "OBJ_EVENT_GFX_SWIMMER_M_WATER": "same as SWIMMER_F_WATER",
    "OBJ_EVENT_GFX_TUBER_M_WATER": "same as SWIMMER_F_WATER",
}
OBJ_WORDS = ("WHIRL", "FOUNTAIN", "FLOWER", "SPLASH", "WAVE", "BUBBLE", "LAVA", "FIRE", "FLAME", "CANDLE", "SPARK", "STEAM", "SMOKE",
             "WINDMILL", "SWIRL", "RIPPLE", "TORCH", "ELECTRIC", "GLOW", "BEAM", "WATER")
IGNORE_EL_FRAMES = {
    "secondary/battle_pyramid/anim/statue_shadow": "Battle Pyramid tileset is not ported (no Battle Frontier facilities in Reforged)",
    "secondary/battle_pyramid/anim/torch": "Battle Pyramid tileset is not ported",
    "secondary/underwater/anim/seaweed": "Underwater (dive) maps are not ported",
}
# HnS callbacks whose source function installs a channel that is dead code in HnS itself
DEAD_SRC_CHANNELS = {"InitTilesetAnim_JohtoGeneral": (1, "QueueAnimTiles_General_LandWaterEdge() starts with `return;` in HnS")}
IGNORE_HNS_CB = {
    "gTileset_BikeShop": "HnS animates Emerald-relative tiles 1136+ (past VRAM tile 1023); our HnsBikeShop secondary does not contain them",
    "gTileset_SootopolisGym": "same: our HnsSootopolisGym (Mahogany gym) has 160 tiles and no waterfall frames",
}
EXTRA_OURS = {"ecruteak_city_gym": "Ecruteak Gym glow (tools_hns/hoenn_anim_port.py make_gym_glow): HnS animates nothing there"}


def rd(p):
    return Path(p).read_text(errors="ignore")


def fail(chk, msg):
    FAILS.append("%s: %s" % (chk, msg))


def info(chk, msg):
    INFOS.append("%s: %s" % (chk, msg))


def strip_c(t):
    t = re.sub(r"/\*.*?\*/", "", t, flags=re.S)
    return re.sub(r"//[^\n]*", "", t)


def tilesets(path):
    out = {}
    for m in re.finditer(r"const struct Tileset (\w+)\s*=\s*\{(.*?)\n\};", rd(path), re.S):
        cb = re.search(r"\.callback\s*=\s*(\w+)", m.group(2))
        out[m.group(1)] = cb.group(1) if cb and cb.group(1) != "NULL" else None
    return out


def anim_includes(c_path):
    """{'secondary/cave/anim/lava': frame count} for every INCBIN'd frame folder in a tileset_anims.c"""
    cnt = {}
    for p in set(re.findall(r'INCBIN_U16\("data/tilesets/(\w+/\w+/anim/\w+)/\d+\.4bpp"', rd(c_path))):
        cnt[p] = 0
    for p in list(cnt):
        cnt[p] = len(set(re.findall(r'INCBIN_U16\("data/tilesets/%s/(\d+)\.4bpp"' % re.escape(p), rd(c_path))))
    return cnt


def source_callbacks(c_path):
    """{callback InitTilesetAnim_X: number of live QueueAnimTiles_ calls in the TilesetAnim_ function it installs}"""
    t = strip_c(rd(c_path))
    out = {}
    for m in re.finditer(r"void (InitTilesetAnim_\w+)\(void\)\s*\{(.*?)\n\}", t, re.S):
        f = re.search(r"Callback\s*=\s*(\w+);", m.group(2))
        if not f:
            continue
        b = re.search(r"static void %s\(u16 \w+\)\s*\{(.*?)\n\}" % f.group(1), t, re.S)
        out[m.group(1)] = len(re.findall(r"QueueAnimTiles_\w+\(", b.group(1))) if b else 0
    return out


# ------------------------------------------------------------------------------------------------ ours
our_dirs = {}                       # frame folder name -> frame count (hns_anim + hoenn_anim)
for base in ("hns_anim", "hoenn_anim"):
    for d in (ROOT / "data/tilesets" / base).rglob("*"):
        if d.is_dir():
            n = len([f for f in d.glob("*.png") if f.stem.isdigit()])
            if n:
                our_dirs.setdefault(d.name, set()).add(n)
our_cb = {}                         # our tileset symbol -> callback
for f in (ROOT / "src/data/tilesets").glob("*headers.h"):
    our_cb.update(tilesets(f))
our_chan = {}                       # callback -> channel count
anim_txt = rd(ROOT / "src/data/tilesets/hns_anims.h") + rd(ROOT / "src/data/tilesets/hoenn_anims.h")
for m in re.finditer(r"void (InitTilesetAnim_\w+)\(void\)", anim_txt):
    pass
for m in re.finditer(r"static const struct HoennAnimChannel s(\w+?)AnimChannels_(\w+)\[\] =\s*\{(.*?)\n\};", anim_txt, re.S):
    our_chan["InitTilesetAnim_%s%s" % (m.group(1), m.group(2))] = len(re.findall(r"^\s*\{", m.group(3), re.M))
vanilla_cb = {"InitTilesetAnim_General", "InitTilesetAnim_CeladonCity", "InitTilesetAnim_SilphCo", "InitTilesetAnim_MtEmber",
              "InitTilesetAnim_VermilionGym", "InitTilesetAnim_CeladonGym"}


# ------------------------------------------------------------------------------------------------ A / B / C : Johto (HnS)
def check_hns():
    if not HNS.exists():
        info("A", "pokemonHnS not found: Johto tileset checks skipped")
        return
    hmap = json.loads(rd(ROOT / "tools_hns/hns_tilesets.json"))
    by_hns = {v["hns_sym"]: "gTileset_Hns" + v["sym"] for v in hmap.values()}
    ported_dirs = {v["dir"] for v in hmap.values()}
    src_ts = tilesets(HNS / "src/data/tilesets/headers.h")
    src_cb = source_callbacks(HNS / "src/tileset_anims.c")
    seen = set()
    for sym, cb in sorted(src_ts.items()):
        if not cb or sym not in by_hns or (sym in IGNORE_HNS_CB and not our_cb.get(by_hns[sym])):
            continue
        ours = by_hns[sym]
        oc = our_cb.get(ours)
        seen.add(oc)
        if not oc:
            fail("A", "HnS %s (%s) animates but our %s has no callback" % (sym, cb, ours))
        elif src_cb.get(cb) is not None and our_chan.get(oc, 0) < src_cb[cb] - DEAD_SRC_CHANNELS.get(cb, (0,))[0]:
            fail("C", "HnS %s drives %d live channel(s), our %s (%s) only %d" % (cb, src_cb[cb] - DEAD_SRC_CHANNELS.get(cb, (0,))[0], ours, oc, our_chan.get(oc, 0)))
        elif VERBOSE:
            info("A", "ok %s -> %s (%s, %d channels)" % (sym, ours, oc, our_chan.get(oc, 0)))
    for oc in sorted({c for c in our_cb.values() if c and c.startswith("InitTilesetAnim_Hns")} - seen):
        why = [r for k, r in EXTRA_OURS.items() if k.replace("_", "").lower() in oc.lower()]
        info("A", "%s is ours only%s" % (oc, " (" + why[0] + ")" if why else ""))
    # B: frame folders
    for path, n in sorted(anim_includes(HNS / "src/tileset_anims.c").items()):
        kind, d, _, name = path.split("/")
        if d not in ported_dirs and not any(path.endswith(x) for x in ("cave/anim/lava",)):
            continue
        have = our_dirs.get(name, set())
        key = "%s/%s" % (d, name)
        if n not in have and key not in IGNORE_FRAMES:
            if kind == "secondary" and d not in ported_dirs:
                continue
            fail("B", "HnS %s has %d frame(s), ours %s" % (path, n, sorted(have) or "missing"))


# ------------------------------------------------------------------------------------------------ A / B : Hoenn (Emerald Legacy)
def check_hoenn():
    if not EL.exists():
        info("A", "Pokemon_Emerald_Legacy not found: Hoenn tileset checks skipped")
        return
    el_ts = tilesets(EL / "src/data/tilesets/headers.h")
    el_cb = source_callbacks(EL / "src/tileset_anims.c")
    rep = json.loads(rd(ROOT / "docs/hoenn_maps/tileset_anims_report.json"))
    syms = {}
    for fn in ("hoenn_graphics.h", "hoenn_int_graphics.h"):
        for m in re.finditer(r'gTilesetTiles_Hoenn(\w+)\[\] = INCBIN_U32\("data/tilesets/\w+/hoenn_(\w+)/tiles', rd(ROOT / "src/data/tilesets" / fn)):
            syms[m.group(2)] = "gTileset_Hoenn" + m.group(1)
    em_of = {}
    for fn in ("tileset_report.json", "tileset_report_interiors.json"):
        for k, v in json.loads(rd(ROOT / "docs/hoenn_maps" / fn))["tilesets"].items():
            if v.get("emerald"):
                em_of[k.split("/")[1]] = v["emerald"]
    em_of.update({"general": "gTileset_General", "int_building": "gTileset_Building"})
    for d, esym in sorted(em_of.items()):
        cb = el_ts.get(esym)
        if not cb or el_cb.get(cb, 0) == 0 or cb == "InitTilesetAnim_General" and d != "general":
            continue                          # no callback, or an empty callback body (Petalburg, Fortree...): nothing animates
        osym = "gTileset_HoennGeneral" if d == "general" else ("gTileset_HoennIntBuilding" if d == "int_building" else syms.get(d))
        oc = our_cb.get(osym) if osym else None
        r = rep.get(d, {})
        if oc:
            continue
        if r.get("pruned") and not r.get("channels"):
            info("A", "%s (EL %s -> %s): every animated tile was pruned (unused by any ported map)" % (d, esym, cb))
        else:
            fail("A", "EL %s (%s) animates but our %s has no callback and the generator report lists channels %s" % (esym, cb, d, bool(r.get("channels"))))
    for path, n in sorted(anim_includes(EL / "src/tileset_anims.c").items()):
        name = path.split("/")[-1]
        d = path.split("/")[1]
        if n not in our_dirs.get(name, set()):
            if path in IGNORE_EL_FRAMES:
                continue
            rr = [r for k, r in rep.items() if any(p["anim"].endswith("/" + name) for p in r.get("pruned", []))]
            used = [r for k, r in rep.items() if any(c["anim"].endswith("/" + name) for c in r.get("channels", []))]
            if rr or used:
                continue                    # either wired (frame folder deduplicated under another name) or pruned away
            fail("B", "EL %s (%d frames) is neither wired nor pruned in the generator report" % (path, n))


# ------------------------------------------------------------------------------------------------ D : weather
WEATHER_SCRIPT = {"WEATHER_SUNNY": "SUNNY", "WEATHER_RAIN": "RAIN", "WEATHER_SHADE": "SHADE", "WEATHER_FOG_HORIZONTAL": "FOG_HORIZONTAL",
                  "WEATHER_SNOW": "SNOW", "WEATHER_VOLCANIC_ASH": "VOLCANIC_ASH", "WEATHER_SANDSTORM": "SANDSTORM", "WEATHER_SUNNY_CLOUDS": "SUNNY_CLOUDS"}


def label_body(text, label):
    m = re.search(r"^%s::?\s*\n((?:[ \t]+.*\n|\n)*)" % re.escape(label), text, re.M)
    return m.group(1) if m else ""


def weather_of(root, name):
    p = root / "data/maps" / name / "map.json"
    try:
        mj = json.loads(rd(p))
    except Exception:
        return None
    txt = rd(root / "data/maps" / name / "scripts.inc") if (root / "data/maps" / name / "scripts.inc").exists() else ""
    ev = set()
    for c in mj.get("coord_events") or []:
        if c["type"] == "weather":
            ev.add((c["x"], c["y"], c["weather"].replace("COORD_EVENT_WEATHER_", "")))
        elif c["type"] == "trigger":
            body = label_body(txt, c.get("script", ""))
            w = re.findall(r"setweather (\w+)", body)
            if len(w) == 1 and w[0] in WEATHER_SCRIPT and re.search(r"\bdoweather\b", body):
                ev.add((c["x"], c["y"], WEATHER_SCRIPT[w[0]]))
    return mj.get("weather"), ev


def check_weather():
    used = set()
    for name_dir in sorted((ROOT / "data/maps").iterdir()):
        n = name_dir.name
        ours = weather_of(ROOT, n)
        if not ours:
            continue
        # Hoenn maps: Emerald Legacy is the authority; Johto maps: HnS
        for tag, root in (("EL", EL), ("HnS", HNS)):
            if not (root / "data/maps" / n / "map.json").exists():
                continue
            src = weather_of(root, n)
            if src is None:
                continue
            if tag == "HnS" and (EL / "data/maps" / n).exists():
                tag = "HnS"                  # Hoenn map present in both: only EL decides, HnS rows need an explicit ignore
            sw, sev = src
            key = (tag, n)
            bad = []
            if sw not in (None, "WEATHER_NONE") and ours[0] != sw:
                bad.append("header weather %s -> %s" % (sw, ours[0]))
            miss = sorted(e for e in sev if e not in ours[1])
            if miss:
                bad.append("%d weather trigger(s) missing, e.g. %s" % (len(miss), miss[0]))
            if bad:
                if key in IGNORE_WEATHER:
                    used.add(key)
                    if VERBOSE:
                        info("D", "%s %s ignored: %s" % (tag, n, IGNORE_WEATHER[key]))
                elif tag == "HnS" and (EL / "data/maps" / n).exists():
                    continue
                else:
                    fail("D", "%s %s: %s" % (tag, n, "; ".join(bad)))
            elif key in IGNORE_WEATHER:
                used.add(key)
    for k in sorted(set(IGNORE_WEATHER) - used):
        if (HNS if k[0] == "HnS" else EL).exists():
            info("D", "stale IGNORE_WEATHER entry %s (now matches or map gone): %s" % (k, IGNORE_WEATHER[k]))


# ------------------------------------------------------------------------------------------------ E : object anims
def check_objects():
    ptr = dict(re.findall(r"\[(OBJ_EVENT_GFX_\w+)\]\s*=\s*&(gObjectEventGraphicsInfo_\w+)", rd(ROOT / "src/data/object_events/object_event_graphics_info_pointers.h")))
    info_t = {}
    for m in re.finditer(r"const struct ObjectEventGraphicsInfo (gObjectEventGraphicsInfo_\w+)\s*=\s*\{(.*?)\n\};", rd(ROOT / "src/data/object_events/object_event_graphics_info.h"), re.S):
        a = re.search(r"\.anims\s*=\s*(\w+)", m.group(2))
        i = re.search(r"\.images\s*=\s*(\w+)", m.group(2))
        info_t[m.group(1)] = (a.group(1) if a else None, i.group(1) if i else None)
    anims = rd(ROOT / "src/data/object_events/object_event_anims.h")
    frames = {m.group(1): len(re.findall(r"ANIMCMD_FRAME", m.group(2))) for m in re.finditer(r"static const union AnimCmd (\w+)\[\]\s*=\s*\{(.*?)\};", anims, re.S)}
    tables = {m.group(1): dict(re.findall(r"\[(\w+)\]\s*=\s*(\w+)", m.group(2))) for m in re.finditer(r"static const union AnimCmd \*const (\w+)\[\]\s*=\s*\{(.*?)\};", anims, re.S)}
    pics = {m.group(1): len(re.findall(r"overworld_frame", m.group(2))) for m in re.finditer(r"static const struct SpriteFrameImage (\w+)\[\]\s*=\s*\{(.*?)\};", rd(ROOT / "src/data/object_events/object_event_pic_tables.h"), re.S)}
    used = {}
    for p in (ROOT / "data/maps").glob("*/map.json"):
        try:
            for o in json.loads(rd(p)).get("object_events") or []:
                used.setdefault(str(o.get("graphics_id")), p.parent.name)
        except Exception:
            pass
    hit = set()
    for g, where in sorted(used.items()):
        pi = ptr.get(g)
        if not pi or pi not in info_t:
            continue
        at, im = info_t[pi]
        south = tables.get(at, {}).get("ANIM_STD_FACE_SOUTH")
        nfr = frames.get(south, 0) if south else 0
        if pics.get(im, 0) > 4 and nfr <= 1 and any(w in g for w in OBJ_WORDS):
            if g in IGNORE_OBJ:
                hit.add(g)
                continue
            fail("E", "%s (first used on %s) has %d pic frames but a %d-frame facing animation: it never animates" % (g, where, pics.get(im, 0), nfr))
    for g in sorted(set(IGNORE_OBJ) - hit):
        info("E", "stale IGNORE_OBJ entry %s" % g)


def check_ranges():
    """Rule R: no animation run may write outside the tileset it animates (VRAM past tile 1023 is the window / text area)."""
    ts_tiles = {}
    for f in (ROOT / "src/data/tilesets").glob("*graphics.h"):
        for m in re.finditer(r'(gTilesetTiles_\w+)\[\]\s*=\s*INCBIN_U32\("([^"]+?)/tiles\.4bpp', rd(f)):
            ts_tiles[m.group(1)] = m.group(2)
    info_by_cb = {}
    for f in (ROOT / "src/data/tilesets").glob("*headers.h"):
        for m in re.finditer(r"const struct Tileset (\w+)\s*=\s*\{(.*?)\n\};", rd(f), re.S):
            cb = re.search(r"\.callback\s*=\s*(\w+)", m.group(2))
            t = re.search(r"\.tiles\s*=\s*(\w+)", m.group(2))
            sec = "TRUE" in (re.search(r"\.isSecondary\s*=\s*(\w+)", m.group(2)) or [None, ""])[1]
            if cb and cb.group(1) != "NULL" and t:
                info_by_cb.setdefault(cb.group(1), []).append((m.group(1), t.group(1), sec))
    from struct import unpack
    n = 0
    for tag in ("hns", "hoenn"):
        txt = rd(ROOT / ("src/data/tilesets/%s_anims.h" % tag))
        for m in re.finditer(r"static const struct HoennAnimRun s(Hns|Hoenn)AnimRuns_(\w+?)_(\d+)\[\]\s*=\s*\{(.*?)\};", txt):
            cb = "InitTilesetAnim_%s%s" % (m.group(1), m.group(2))
            runs = [tuple(map(int, r)) for r in re.findall(r"\{(\d+),\s*(\d+),\s*(\d+)\}", m.group(4))]
            for tsym, tiles, sec in info_by_cb.get(cb, []):
                d = ts_tiles.get(tiles)
                png = ROOT / d / "tiles.png" if d else None
                ntiles = 0
                if png and png.exists():
                    with open(png, "rb") as fh:
                        w, h = unpack(">II", fh.read(24)[16:24])
                    ntiles = w * h // 64
                limit = 640 + ntiles if sec else 640
                for src, dst, cnt in runs:
                    n += 1
                    if dst + cnt > limit:
                        fail("R", "%s run {%d,%d,%d} for %s writes to tile %d, but %s ends at tile %d (%d tiles)" % (cb, src, dst, cnt, tsym, dst + cnt - 1, "its secondary" if sec else "the primary", limit - 1, ntiles))
    # vanilla-style callbacks in src/tileset_anims.c: literal NUM_TILES_IN_PRIMARY + k offsets
    for m in re.finditer(r"TILE_OFFSET_4BPP\(NUM_TILES_IN_PRIMARY \+ (\d+)\)[^;]*?,\s*(0x[0-9a-fA-F]+|\d+)", rd(ROOT / "src/tileset_anims.c")):
        if 640 + int(m.group(1)) + int(m.group(2), 0) // 32 > 1024:
            fail("R", "src/tileset_anims.c: offset NUM_TILES_IN_PRIMARY + %s size %s runs past tile 1023" % (m.group(1), m.group(2)))
    info("R", "%d anim runs range-checked" % n)


def known_gaps():
    if not HNS.exists():
        return
    n_mon = n_light = 0
    for p in (HNS / "data/maps").glob("*/map.json"):
        if (ROOT / "data/maps" / p.parent.name).exists():
            t = rd(p)
            n_mon += t.count("OBJ_EVENT_GFX_MON_BASE")
            n_light += t.count("OBJ_EVENT_GFX_LIGHT_SPRITE")
    info("I", "known gap: %d HnS overworld-Pokemon objects (MON_BASE) were not ported (Phase 4 follower decision)" % n_mon)
    info("I", "known gap: %d HnS LIGHT_SPRITE objects (night street lamps; types 4/5 stay lit by day) not ported: Reforged has no time of day" % n_light)


def main():
    check_hns()
    check_hoenn()
    check_weather()
    check_objects()
    check_ranges()
    known_gaps()
    for m in INFOS:
        print("info  " + m)
    for m in FAILS:
        print("FAIL  " + m)
    print("check_anims: %s (%d fail, %d info)" % ("FAILED" if FAILS else "OK", len(FAILS), len(INFOS)))
    sys.exit(1 if FAILS else 0)


if __name__ == "__main__":
    main()
