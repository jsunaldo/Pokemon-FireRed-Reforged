#!/usr/bin/env python3
"""v3 route trainers (Johto): restore HnS route/dungeon trainers on the ported maps.
Writes (generated, committed):
  include/constants/opponents_johto_route.h, src/data/trainer_parties_johto_route.h, src/data/trainers_johto_route.h,
  map.json object_events + scripts.inc (script + texts) for every touched map, tools_hns/rt/rt_report.md.
Run from anywhere with python3 -B on a clean tree (git checkout -- data src include first)."""
import json, os, re, sys, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rt_common as C
import rt_catalog as K

ROOT = C.ROOT
JC = C.JC
FIRST_ID = 1000
# WARNING (beta 72): sequential ids hit 1024 == TRAINER_SECRET_BASE (Camper TODD). The shipped header moved TODD to 1200 by hand;
# re-running this generator would reintroduce the collision. Run tools_hns/check_trainer_ids.py after any regeneration.
report_species, report_move, report_team = [], [], []

SPECIES_FIX = {  # Gen 4+ -> nearest Gen 1-3 stage (HnS fallback teams only)
    "AMBIPOM": "AIPOM", "MISMAGIUS": "MISDREAVUS", "HONCHKROW": "MURKROW", "WEAVILE": "SNEASEL", "MAGNEZONE": "MAGNETON",
    "LICKILICKY": "LICKITUNG", "RHYPERIOR": "RHYDON", "TANGROWTH": "TANGELA", "ELECTIVIRE": "ELECTABUZZ", "MAGMORTAR": "MAGMAR",
    "TOGEKISS": "TOGETIC", "YANMEGA": "YANMA", "LEAFEON": "EEVEE", "GLACEON": "EEVEE", "GLISCOR": "GLIGAR", "MAMOSWINE": "PILOSWINE",
    "PORYGON_Z": "PORYGON2", "PROBOPASS": "NOSEPASS", "DUSKNOIR": "DUSCLOPS", "FROSLASS": "SNORUNT", "MUNCHLAX": "SNORLAX",
    "BONSLY": "SUDOWOODO", "DUDUNSPARCE": "DUNSPARCE", "HAPPINY": "CHANSEY", "MANTYKE": "MANTINE", "MIME_JR": "MR_MIME", "BUDEW": "ROSELIA",
}

def species_ok(sp):
    return JC["norm"](sp) in JC["SPECIES"]

def fallback_mons(ht, who):
    mons = []
    for m in ht["party"]:
        sp = m["species"].replace("SPECIES_", "")
        if not species_ok(sp):
            fx = SPECIES_FIX.get(sp)
            if fx is None or not species_ok(fx):
                raise SystemExit("no Gen1-3 substitute for %s (%s)" % (sp, who))
            report_species.append("- %s: HnS species %s -> %s" % (who, sp, fx)); sp = fx
        item = (m["item"] or "NO_ITEM").replace("ITEM_", "")
        if item in ("NONE", "NO_ITEM"):
            item = "NO_ITEM"
        mv = [x.replace("MOVE_", "") for x in m["moves"]]
        if any(JC["norm"](x) not in JC["MOVES"] and JC["norm"](x) not in JC["MOVE_FIX"] for x in mv):
            report_move.append("- %s: HnS moves not all Gen 1-3 -> default moveset" % who); mv = []
        mons.append((m["lvl"], sp, item, mv))
    return mons

def lenient_mons(tr, who):
    """like JC mons_of, but tolerant of NICKNAME/DVS/etc. flags (ignored) - returns (lvl, species, item, moves)"""
    t = tr["type"]
    has_item = "ITEM" in t
    has_moves = "MOVES" in t
    out = []
    for p in tr["mons"]:
        lvl = int(p[0]); sp = p[1]; i = 2
        item = "NO_ITEM"
        if has_item:
            item = p[i]; i += 1
        moves = []
        if has_moves:
            moves = [m for m in p[i:i + 4] if m != "NO_MOVE"]
            bad = [m for m in moves if JC["norm"](m) not in JC["MOVES"] and JC["norm"](m) not in JC["MOVE_FIX"]]
            if bad:
                report_move.append("- %s: Crystal Legacy lists non-move %s on %s -> dropped (source data typo)" % (who, bad, sp))
                moves = [m for m in moves if m not in bad]
        out.append((lvl, sp, item, moves))
    return out

def fix_text(t):
    return t.replace("…", "...").replace("’", "'").replace("{RIVAL}", "SILVER")

def mapname_label(hns_label, mapname):
    suffix = hns_label.split("_EventScript_", 1)[1] if "_EventScript_" in hns_label else hns_label
    return "%s_EventScript_%s" % (mapname, suffix)

def existing_labels():
    labs = set()
    import glob
    for p in glob.glob(ROOT + "/data/**/*.inc", recursive=True) + glob.glob(ROOT + "/data/*.s"):
        for l in open(p, encoding="utf-8", errors="ignore"):
            m = re.match(r"^(\w+)::?\s*$", l)
            if m:
                labs.add(m.group(1))
    return labs

def main():
    keep, skip, HT, CL = K.collect()
    # ---- order + ids
    maporder = list(C.DROPPED)
    keep.sort(key=lambda r: (maporder.index(r["map"]), r["idx"]))
    ids = collections.OrderedDict()
    for r in keep:
        if r["hns_trainer"] not in ids:
            ids[r["hns_trainer"]] = FIRST_ID + len(ids)
    parties, rows, defs = [], [], []
    info = []
    done = set()
    for r in keep:
        tc = r["hns_trainer"]
        if tc in done:
            continue
        done.add(tc)
        ht = r["ht"]
        cm, fem = K.class_map(ht["class"], ht["pic"])
        frclass, frpic, _ = cm
        g, t, why = K.find_cl(r, CL)
        who = "%s (%s)" % (tc[8:], r["map"])
        if t is not None:
            mons = lenient_mons(t, who); src = "CL " + g.replace("Group", "")
            if ht["class"] != K.class_map(ht["class"], ht["pic"])[0] and False:
                pass
        else:
            mons = fallback_mons(ht, who); src = "HnS team (%s)" % why
        if not mons:
            raise SystemExit("empty team " + who)
        const = "TRAINER_JR_" + tc[8:]
        pname = "sParty_JohtoRoute" + "".join(w.capitalize() for w in tc[8:].split("_"))
        pt, macro = JC["emit_party"](pname, mons, who, 100)
        parties.append(pt)
        defs.append("#define %-44s %d" % (const, ids[tc]))
        mu = ht["music"]
        if ht["double"] and frclass == "TWINS":
            music = "TRAINER_ENCOUNTER_MUSIC_TWINS | F_TRAINER_FEMALE"
        elif ht["double"]:
            music = "TRAINER_ENCOUNTER_MUSIC_COOL"
        elif "GIRL" in mu:
            music = "TRAINER_ENCOUNTER_MUSIC_FEMALE | F_TRAINER_FEMALE"
        elif "SUSPICIOUS" in mu:
            music = "TRAINER_ENCOUNTER_MUSIC_SUSPICIOUS"
        elif "SAGE" in mu:
            music = "TRAINER_ENCOUNTER_MUSIC_INTENSE"
        else:
            music = "TRAINER_ENCOUNTER_MUSIC_MALE"
        rows.append("""    [%s] = {
        .trainerClass = TRAINER_CLASS_%s,
        .encounterMusic_gender = %s,
        .trainerPic = TRAINER_PIC_%s,
        .trainerName = _("%s"),
        .items = {},
        .doubleBattle = %s,
        .aiFlags = AI_SCRIPT_CHECK_BAD_MOVE,
        .party = %s(%s),
    },""" % (const, frclass, music, frpic, ht["name"], "TRUE" if ht["double"] else "FALSE", macro, pname))
        info.append((ids[tc], tc[8:], r["map"], ht["class"], frclass, src, [(m[0], m[1]) for m in mons]))
    last = FIRST_ID + len(ids) - 1
    defs += ["#define TRAINER_JOHTO_ROUTE_FIRST         %d" % FIRST_ID, "#define TRAINER_JOHTO_ROUTE_LAST          %d" % last,
             "#define TRAINER_JOHTO_ROUTE_COUNT_END     %d // first id after the Johto route-trainer block" % (last + 1)]
    open(ROOT + "/include/constants/opponents_johto_route.h", "w").write(
        "// v3 route trainers (generated by tools_hns/rt/rt_gen.py). Ids 1000+ use the extended trainer-flag range.\n" + "\n".join(defs) + "\n")
    open(ROOT + "/src/data/trainer_parties_johto_route.h", "w").write(
        "// Generated by tools_hns/rt/rt_gen.py (Crystal Legacy teams by class+name, else HnS). Levels are source levels; rescaled at party creation.\n" + "\n".join(parties))
    open(ROOT + "/src/data/trainers_johto_route.h", "w").write("// Generated; included inside gTrainers[].\n" + "\n".join(rows) + "\n")

    # ---- maps
    labels_existing = existing_labels()
    by_map = collections.OrderedDict()
    for r in keep:
        by_map.setdefault(r["map"], []).append(r)
    usedlabels = set(); objcount = 0
    for mapname, recs in by_map.items():
        mpath = ROOT + "/data/maps/%s/map.json" % mapname
        d = json.load(open(mpath), object_pairs_hook=collections.OrderedDict)
        sp = ROOT + "/data/maps/%s/scripts.inc" % mapname
        s = open(sp).read().rstrip("\n")
        blocks, texts = [], []
        for r in recs:
            o = r["obj"]
            label = mapname_label(o["script"], mapname)
            if label in labels_existing or label in usedlabels:
                raise SystemExit("label collision " + label)
            usedlabels.add(label)
            gfx = K.__dict__.get("FIXGFX", {}).get(o["graphics_id"]) or o["graphics_id"]
            gfx = json.load(open(C.FRL + "/hns_johto/sprite_map.json"))["table"].get(o["graphics_id"]) or {"OBJ_EVENT_GFX_BURGLAR": "OBJ_EVENT_GFX_BIKER", "OBJ_EVENT_GFX_GIRL_1": "OBJ_EVENT_GFX_LASS"}.get(o["graphics_id"], o["graphics_id"])
            if o["graphics_id"] == "OBJ_EVENT_GFX_BURGLAR":
                gfx = "OBJ_EVENT_GFX_BIKER"
            ob = collections.OrderedDict()
            ob["graphics_id"] = gfx; ob["x"] = o["x"]; ob["y"] = o["y"]; ob["elevation"] = o["elevation"]
            ob["movement_type"] = o["movement_type"]; ob["movement_range_x"] = o["movement_range_x"]; ob["movement_range_y"] = o["movement_range_y"]
            ob["trainer_type"] = "TRAINER_TYPE_NORMAL"; ob["trainer_sight_or_berry_tree_id"] = str(o["trainer_sight_or_berry_tree_id"])
            ob["script"] = label; ob["flag"] = "0"
            d["object_events"] = list(d["object_events"]) + [ob]
            objcount += 1
            const = "TRAINER_JR_" + r["hns_trainer"][8:]
            if r["kind"] == "single":
                blocks.append("%s::\n\ttrainerbattle_single %s, %s, %s\n\tmsgbox %s, MSGBOX_AUTOCLOSE\n\tend\n" % (label, const, r["seen"], r["beaten"], r["after"]))
            else:
                blocks.append("%s::\n\ttrainerbattle_double %s, %s, %s, JohtoCore_Text_NotEnoughMons\n\tmsgbox %s, MSGBOX_AUTOCLOSE\n\tend\n" % (label, const, r["seen"], r["beaten"], r["after"]))
            for tl in (r["seen"], r["beaten"], r["after"]):
                if tl in usedlabels or tl in labels_existing:
                    continue
                usedlabels.add(tl)
                texts.append(fix_text(C.text_block(tl)))
        with open(mpath, "w") as f:
            json.dump(d, f, indent=2); f.write("\n")
        with open(sp, "w") as f:
            f.write(s + "\n\n" + "\n".join(blocks) + "\n" + "\n".join(texts))

    # ---- hook includes (idempotent)
    def patch(path, anchor, add, after=True):
        t = open(path).read()
        if add in t:
            return
        assert anchor in t, (path, anchor)
        t = t.replace(anchor, anchor + "\n" + add if after else add + "\n" + anchor, 1)
        open(path, "w").write(t)
    patch(ROOT + "/include/constants/opponents.h", '#include "constants/opponents_johto_core.h"', '#include "constants/opponents_johto_route.h"')
    patch(ROOT + "/src/data.c", '#include "data/trainer_parties_johto_core.h"', '#include "data/trainer_parties_johto_route.h"')
    patch(ROOT + "/src/data/trainers.h", '    #include "trainers_johto_core.h"', '    #include "trainers_johto_route.h"')

    # ---- report
    md = ["# Johto route trainers (v3)", "",
          "Restored: %d objects, %d distinct trainers (ids %d..%d). Skipped: %d objects." % (len(keep), len(ids), FIRST_ID, last, len(skip)), ""]
    md += ["## Skipped", ""]
    for r in skip:
        md.append("- %s idx %s %s: %s" % (r["map"], r["idx"], r.get("hns_trainer", r.get("script", "")), r["reason"]))
    md += ["", "## Restored (id, name, map, HnS class -> FR class, team source, team)", ""]
    for i, n, m, hc, fc, src, mons in info:
        md.append("- %d %s | %s | %s->%s | %s | %s" % (i, n, m, hc, fc, src, ", ".join("%s L%d" % (sp, l) for l, sp in mons)))
    md += ["", "## Species substitutions (Gen 4+ -> Gen 1-3)", ""] + sorted(set(report_species))
    md += ["", "## Move fallbacks", ""] + sorted(set(report_move))
    md += ["", "## CL conversion notes (items etc.)", ""] + sorted(set(x for x in JC["report"]))
    open(C.HERE + "/rt_report.md", "w").write("\n".join(md) + "\n")
    print("trainers", len(ids), "objects", objcount, "skipped", len(skip), "ids", FIRST_ID, last)

main()
