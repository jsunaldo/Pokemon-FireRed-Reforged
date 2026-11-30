#!/usr/bin/env python3
"""v3 Hoenn gyms: leader scripts, badges, TMs, gym guides, statues (+ the puzzle hooks in gym_puzzles.py).
Runs AFTER gen_trainers.py on the same tree (see build_all.sh):  python3 -B tools_hns/htrain/gen_gyms.py"""
import os, re, sys, json, collections
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import el
import gym_puzzles as GP
ROOT = el.ROOT

# map, leader script label (the NPC already on the map), EL leader text stem, FR trainer const, badge flag, badge name,
# TM item, TM flag, TM text label, badge gfx note
GYMS = [
    dict(map="RustboroCity_Gym", leader="Roxanne", trainer="TRAINER_HLEADER_ROXANNE", badge="FLAG_BADGE_HOENN_STONE", bname="Stone",
         tm="ITEM_TM39_ROCK_TOMB", tmtext="ExplainRockTomb", tmname="ROCK TOMB", info="StoneBadgeInfoTakeThis", got="ReceivedStoneBadge"),
    dict(map="DewfordTown_Gym", leader="Brawly", trainer="TRAINER_HLEADER_BRAWLY", badge="FLAG_BADGE_HOENN_KNUCKLE", bname="Knuckle",
         tm="ITEM_TM08_BULK_UP", tmtext="ExplainBulkUp", info="KnuckleBadgeInfoTakeThis", got="ReceivedKnuckleBadge"),
    dict(map="MauvilleCity_Gym", leader="Wattson", trainer="TRAINER_HLEADER_WATTSON", badge="FLAG_BADGE_HOENN_DYNAMO", bname="Dynamo",
         tm="ITEM_TM34_SHOCK_WAVE", tmtext="ExplainShockWave", info="ExplainDynamoBadgeTakeThis", got="ReceivedDynamoBadge"),
    dict(map="LavaridgeTown_Gym_1F", leader="Flannery", trainer="TRAINER_HLEADER_FLANNERY", badge="FLAG_BADGE_HOENN_HEAT", bname="Heat",
         tm="ITEM_TM50_OVERHEAT", tmtext="ExplainOverheat", info="ExplainHeatBadgeTakeThis", got="ReceivedHeatBadge"),
    dict(map="PetalburgCity_Gym", leader="Norman", trainer="TRAINER_HLEADER_NORMAN", badge="FLAG_BADGE_HOENN_BALANCE", bname="Balance",
         tm="ITEM_TM42_FACADE", tmtext="ExplainFacade", info="ExplainBalanceBadgeTakeThis", got="ReceivedBalanceBadge"),
    dict(map="FortreeCity_Gym", leader="Winona", trainer="TRAINER_HLEADER_WINONA", badge="FLAG_BADGE_HOENN_FEATHER", bname="Feather",
         tm="ITEM_TM40_AERIAL_ACE", tmtext="ExplainAerialAce", info="ExplainFeatherBadgeTakeThis", got="ReceivedFeatherBadge"),
    dict(map="MossdeepCity_Gym", leader="TateAndLiza", trainer="TRAINER_HLEADER_TATE_LIZA", badge="FLAG_BADGE_HOENN_MIND", bname="Mind", double=True,
         tm="ITEM_TM04_CALM_MIND", tmtext="ExplainCalmMind", info="ExplainMindBadgeTakeThis", got="ReceivedMindBadge"),
    dict(map="SootopolisCity_Gym_1F", leader="Wallace", trainer="TRAINER_HLEADER_WALLACE", badge="FLAG_BADGE_HOENN_RAIN", bname="Rain",
         tm="ITEM_TM03_WATER_PULSE", tmtext="ExplainWaterPulse", info="ExplainRainBadgeTakeThis", got="ReceivedRainBadgeWallace",
         intro="WallaceIntro", defeat="WallaceDefeat", post="WallacePostBattle", statuecert="GymStatueWallaceCertified"),
]
TMFLAG = {g["map"]: "FLAG_HOENN_GOT_TM_" + g["bname"].upper() for g in GYMS}

# NPCs the interiors job dropped (story-flagged in Emerald): label suffix, gfx, x, y
ADD_OBJECTS = {
    "MauvilleCity_Gym": [("Wattson", "OBJ_EVENT_GFX_HOENN_WATTSON", 5, 2, "MOVEMENT_TYPE_FACE_DOWN")],
    "PetalburgCity_Gym": [("Norman", "OBJ_EVENT_GFX_HOENN_NORMAN", 4, 2, "MOVEMENT_TYPE_FACE_DOWN"), ("GymGuide", "OBJ_EVENT_GFX_MAN", 3, 109, "MOVEMENT_TYPE_FACE_DOWN")],
    "SootopolisCity_Gym_1F": [("Wallace", "OBJ_EVENT_GFX_HOENN_WALLACE", 8, 2, "MOVEMENT_TYPE_FACE_DOWN")],
}

def add_object(d, script, gfx, x, y, mov, ttype="TRAINER_TYPE_NONE", sight="0"):
    d["object_events"].append(collections.OrderedDict([("graphics_id", gfx), ("x", x), ("y", y), ("elevation", 3), ("movement_type", mov),
        ("movement_range_x", 0), ("movement_range_y", 0), ("trainer_type", ttype), ("trainer_sight_or_berry_tree_id", sight),
        ("script", script), ("flag", "0"), ("type", "object")]))

def blocks_of(text):
    """split a scripts.inc into (label, text) blocks (a block runs until the next label)"""
    out, cur, lab = [], [], None
    for line in text.split("\n"):
        m = re.match(r"^(\w+)::?\s*$", line)
        if m:
            if lab is not None:
                out.append((lab, "\n".join(cur).rstrip("\n") + "\n"))
            lab, cur = m.group(1), [line]
        else:
            cur.append(line)
    if lab is not None:
        out.append((lab, "\n".join(cur).rstrip("\n") + "\n"))
    return out

def main():
    summary = []
    for g in GYMS:
        m = g["map"]
        spath = ROOT + "/data/maps/%s/scripts.inc" % m
        mpath = ROOT + "/data/maps/%s/map.json" % m
        d = json.load(open(mpath), object_pairs_hook=collections.OrderedDict)
        kept = [(l, b) for l, b in blocks_of(open(spath).read())
                if "_MapScripts" not in l and "Hoenn_Text_NpcStub" not in b and "Hoenn_Text_SignStub" not in b]
        T = lambda s: "%s_Text_%s" % (m, s)
        lead = g["leader"]
        intro = T(g.get("intro", lead + "Intro")); defeat = T(g.get("defeat", lead + "Defeat")); post = T(g.get("post", lead + "PostBattle"))
        got, info, tmtext = T(g["got"]), T(g["info"]), T(g["tmtext"])
        pre = m + "_EventScript_"
        tmflag = TMFLAG[m]
        texts = [intro, defeat, post, got, info, tmtext, T("GymGuideAdvice"), T("GymGuidePostVictory"), T("GymStatue"), T(g.get("statuecert", "GymStatueCertified"))]
        if g.get("double"):
            texts.append(T("TateAndLizaNeedTwoMons"))
        lines = []
        if g.get("double"):
            lines.append("%sTateAndLiza::\n\ttrainerbattle_double %s, %s, %s, %s, %sTateAndLizaDefeated, NO_MUSIC" % (pre, g["trainer"], intro, defeat, T("TateAndLizaNeedTwoMons"), pre))
            lead_label = "TateAndLiza"
        else:
            lines.append("%s%s::\n\ttrainerbattle_single %s, %s, %s, %s%sDefeated, NO_MUSIC" % (pre, lead, g["trainer"], intro, defeat, pre, lead))
            lead_label = lead
        lines.append("\tgoto_if_unset %s, %sGiveTM\n\tmsgbox %s, MSGBOX_DEFAULT\n\trelease\n\tend\n" % (tmflag, pre, post))
        lines.append("%s%sDefeated::\n\tmessage %s\n\twaitmessage\n\tplayfanfare MUS_OBTAIN_BADGE\n\twaitfanfare\n\tmsgbox %s, MSGBOX_DEFAULT\n\tsetflag %s\n%s\tgoto %sGiveTM\n\tend\n"
                     % (pre, lead_label, got, info, g["badge"], GP.on_badge(m), pre))
        lines.append("%sGiveTM::\n\tgiveitem %s\n\tgoto_if_eq VAR_RESULT, FALSE, %sTMBagFull\n\tmsgbox %s, MSGBOX_DEFAULT\n\tsetflag %s\n\trelease\n\tend\n" % (pre, g["tm"], pre, tmtext, tmflag))
        lines.append("%sTMBagFull::\n\trelease\n\tend\n" % pre)
        lines.append("%sGymGuide::\n\tlock\n\tfaceplayer\n\tgoto_if_set %s, %sGymGuidePostVictory\n\tmsgbox %s, MSGBOX_DEFAULT\n\trelease\n\tend\n" % (pre, g["badge"], pre, T("GymGuideAdvice")))
        lines.append("%sGymGuidePostVictory::\n\tmsgbox %s, MSGBOX_DEFAULT\n\trelease\n\tend\n" % (pre, T("GymGuidePostVictory")))
        lines.append("%sGymStatue::\n\tlockall\n\tgoto_if_set %s, %sGymStatueCertified\n\tmsgbox %s, MSGBOX_DEFAULT\n\treleaseall\n\tend\n" % (pre, g["badge"], pre, T("GymStatue")))
        lines.append("%sGymStatueCertified::\n\tmsgbox %s, MSGBOX_DEFAULT\n\treleaseall\n\tend\n" % (pre, T(g.get("statuecert", "GymStatueCertified"))))
        # puzzle hooks
        for suffix, gfx, x, y, mov in ADD_OBJECTS.get(m, []):
            if not any(o["script"] == pre + suffix for o in d["object_events"]):
                add_object(d, pre + suffix, gfx, x, y, mov)
        res = GP.puzzle(m, d)
        ms_lines, extra_blocks, extra_texts = res[:3]
        edits = res[3] if len(res) > 3 else []
        if m == "SootopolisCity_Gym_1F":      # Juan: a trainer inside Wallace's gym (like Koga in Janine's)
            add_object(d, pre + "Juan", "OBJ_EVENT_GFX_HOENN_JUAN", 6, 3, "MOVEMENT_TYPE_FACE_RIGHT", "TRAINER_TYPE_NORMAL", "2")
            extra_blocks = list(extra_blocks) + ["%sJuan::\n\ttrainerbattle_single TRAINER_HG_JUAN, %s, %s\n\tmsgbox %s, MSGBOX_AUTOCLOSE\n\tend\n" % (pre, T("JuanIntro"), T("JuanDefeat"), T("JuanPostBattle"))]
            texts += [T("JuanIntro"), T("JuanDefeat"), T("JuanPostBattle")]
        # leader object: Mossdeep has two (Tate, Liza)
        if g.get("double"):
            for o in d["object_events"]:
                if o["script"] == pre + "TateAndLiza":
                    o["graphics_id"] = "OBJ_EVENT_GFX_HOENN_TATE" if o["x"] == 23 else "OBJ_EVENT_GFX_HOENN_LIZA"
        for b in d["bg_events"]:
            if b["script"].startswith(pre + "SignStub"):
                b["script"] = pre + "GymStatue"
        gtexts = [el.text_block(t) for t in texts]
        kept_text = "".join(b for _, b in kept)
        for old, new in edits:
            kept_text, n = re.subn(old, new, kept_text)
            assert n == 1, (m, old, n)
        header = "%s_MapScripts::\n%s\t.byte 0\n" % (m, "".join("\t" + x + "\n" for x in ms_lines))
        body = header + "\n" + "\n".join(lines) + "\n" + "".join(extra_blocks) + "\n" + kept_text + "\n" + "\n".join(gtexts) + "\n" + "".join(extra_texts)
        open(spath, "w").write(body)
        with open(mpath, "w") as f:
            json.dump(d, f, indent=2); f.write("\n")
        summary.append(m)
    # sibling maps that only carry puzzle state / trainers (no leader)
    GP.finish(ROOT)
    print("gyms", len(summary))

main()
