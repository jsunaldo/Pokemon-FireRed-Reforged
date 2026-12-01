#!/usr/bin/env python3
"""Pass 2: replace the neutral skip lines of Hoenn NPCs/signs with real dialogue (lines2_*.txt). Python 3.9.
Grammar: '== Map:Who' then either
  T =text      (| = new page, / = line break)  replaces the text label <Map>_Text_<Who>
  F tutor MOVETUTOR_X  + lines intro=/which=/declined=/taught=     one-time FR move tutor (own flag)
  F namer  + intro=      Name Rater (nickname change, like Lavender)
  F friend + intro=      Friendship Rater (GetLeadMonFriendship)
Run on a tree where pass 1 is applied. Re-run safe only after `git checkout -- data/maps include/constants/flags_hoenn_npcs.h tools_hns/hoenn_npc/flags_alloc.json`.
"""
import re, sys, json
from pathlib import Path
from hnpc_enum import *
import hnpc_apply as A
HERE = Path(__file__).resolve().parent

FRIEND = ["Your POKéMON dislikes you, I think.|It glares at you. What happened?",
 "It doesn't seem to like you much yet.|Spend more time together.",
 "It isn't used to you yet.|It's neither fond nor wary.",
 "It's warming up to you.|You're doing something right.",
 "It's quite friendly with you.|It trusts you in battle.",
 "It looks very happy!|I'm a little jealous.",
 "It couldn't love you more!|You two are inseparable."]

def parse():
    ent, cur = {}, None
    for p in sorted(HERE.glob("lines2_*.txt")):
        for ln in p.read_text().splitlines():
            if not ln.strip() or ln.startswith("#"): continue
            if ln.startswith("== "): cur = ln[3:].strip(); ent[cur] = []; continue
            ent[cur].append(ln.rstrip())
    return ent

def strs(label, txt):
    return "%s:\n%s" % (label, "".join('\t.string "%s"\n' % x for x in A.to_string_lines(txt)))

def block_re(lab):
    return re.compile(r"^%s(?:_\w+)?::\n(?:(?:\t.*)?\n)*" % re.escape(lab), re.M)

def main():
    ent = parse()
    flags = json.loads((HERE / "flags_alloc.json").read_text())
    log = json.loads((HERE / "apply_log.json").read_text())
    nT = nF = 0
    byfile = {}
    for key, lines in ent.items():
        fm, who = key.split(":")
        p = WT / "data/maps" / fm / "scripts.inc"
        t = byfile.get(fm) or p.read_text()
        slab = "%s_EventScript_%s" % (fm, who); tb = "%s_Text_%s" % (fm, who)
        cmd = lines[0]
        if not re.search(r"^%s::" % re.escape(slab), t, re.M): raise SystemExit("no script " + key)
        mtype = "MSGBOX_SIGN" if "SignStub" in who else "MSGBOX_NPC"
        textpat = re.compile(r"^%s:\n(?:\t\.string .*\n)+" % re.escape(tb), re.M)
        if cmd.startswith("T "):
            if not textpat.search(t): raise SystemExit("no text " + key)
            t = textpat.sub(lambda m: strs(tb, A.raw_to_text(cmd[3:])), t, count=1); nT += 1
        else:
            kv = {}
            for l in lines[1:]:
                k, v = l.split("=", 1); kv[k] = A.raw_to_text(v)
            new = []
            kind = cmd.split()[1]
            if kind == "tutor":
                mv = cmd.split()[2]
                fl = "FLAG_HNPC_" + re.sub(r"[^A-Z0-9]+", "_", (fm + "_" + who).upper())
                flags = A.alloc_flags([fl], flags)
                asm = ("{s}::\n\tlock\n\tfaceplayer\n\tgoto_if_set {f}, {s}_Taught\n\tmsgbox {t}Intro, MSGBOX_YESNO\n"
                       "\tgoto_if_eq VAR_RESULT, NO, {s}_Declined\n\tcall EventScript_CanOnlyBeLearnedOnce\n\tgoto_if_eq VAR_RESULT, NO, {s}_Declined\n"
                       "\tmsgbox {t}Which\n\tsetvar VAR_0x8005, {m}\n\tcall EventScript_ChooseMoveTutorMon\n\tgoto_if_eq VAR_RESULT, FALSE, {s}_Declined\n"
                       "\tsetflag {f}\n\tgoto {s}_Taught\n\tend\n\n{s}_Declined::\n\tmsgbox {t}Declined\n\trelease\n\tend\n\n{s}_Taught::\n\tmsgbox {t}Taught\n\trelease\n\tend\n").format(s=slab, t=tb, f=fl, m=mv)
                new = [("Intro", kv["intro"]), ("Which", kv["which"]), ("Declined", kv["declined"]), ("Taught", kv["taught"])]
                log.setdefault("tutors", []).append([fm, who, mv, fl])
            elif kind == "friend":
                asm = "{s}::\n\tlock\n\tfaceplayer\n\tmsgbox {t}Intro\n\tspecialvar VAR_RESULT, GetLeadMonFriendship\n\tswitch VAR_RESULT\n".format(s=slab, t=tb)
                for i in range(7): asm += "\tcase %d, %s_F%d\n" % (i, slab, i)
                asm += "\tend\n\n"
                for i in range(7): asm += "%s_F%d::\n\tmsgbox %sF%d\n\trelease\n\tend\n\n" % (slab, i, tb, i)
                asm = asm.rstrip("\n") + "\n"
                new = [("Intro", kv["intro"])] + [("F%d" % i, A.raw_to_text(FRIEND[i])) for i in range(7)]
            elif kind == "namer":
                asm = ("{s}::\n\tlock\n\tfaceplayer\n\tmsgbox {t}Intro, MSGBOX_YESNO\n\tgoto_if_eq VAR_RESULT, YES, {s}_Choose\n\tgoto {s}_No\n\tend\n\n"
                       "{s}_No::\n\tmsgbox {t}Bye\n\trelease\n\tend\n\n"
                       "{s}_Choose::\n\tmsgbox {t}Which\n\tspecial ChoosePartyMon\n\twaitstate\n\tgoto_if_ge VAR_0x8004, PARTY_SIZE, {s}_No\n"
                       "\tspecialvar VAR_RESULT, GetPartyMonSpecies\n\tgoto_if_eq VAR_RESULT, SPECIES_EGG, {s}_Egg\n\tspecial BufferMonNickname\n"
                       "\tspecial IsMonOTIDNotPlayers\n\tgoto_if_eq VAR_RESULT, TRUE, {s}_Perfect\n\tspecialvar VAR_RESULT, IsMonOTNameNotPlayers\n"
                       "\tspecial BufferMonNickname\n\tgoto_if_eq VAR_RESULT, TRUE, {s}_Perfect\n\tmsgbox {t}Better, MSGBOX_YESNO\n"
                       "\tgoto_if_eq VAR_RESULT, NO, {s}_No\n\tmsgbox {t}NewName\n\tcall EventScript_ChangePokemonNickname\n"
                       "\tspecialvar VAR_RESULT, NameRaterWasNicknameChanged\n\tspecial BufferMonNickname\n\tgoto_if_eq VAR_RESULT, TRUE, {s}_Changed\n"
                       "\tmsgbox {t}Same\n\trelease\n\tend\n\n{s}_Changed::\n\tmsgbox {t}Changed\n\trelease\n\tend\n\n"
                       "{s}_Egg::\n\tmsgbox {t}Egg\n\trelease\n\tend\n\n{s}_Perfect::\n\tmsgbox {t}Perfect\n\trelease\n\tend\n").format(s=slab, t=tb)
                R = A.raw_to_text
                new = [("Intro", kv["intro"]), ("Bye", R("Oh, I see.|Come back if you change your mind.")),
                       ("Which", R("Which POKéMON's nickname should I rate?")),
                       ("Better", R("Hmm. That's an honest name.|Shall I help you pick a nicer one?")),
                       ("NewName", R("A new name, then!|What shall it be?")),
                       ("Same", R("The nickname is the same as before.|It's a fine name, really.")),
                       ("Changed", R("There! A brand new name.|That's a better name than before!")),
                       ("Egg", R("An EGG? It has no name yet.|Come back after it hatches.")),
                       ("Perfect", R("That's a truly impeccable name!|Keep cherishing it."))]
            # replace script block (and any prior sub-labels) and the old text label
            if not block_re(slab).search(t): raise SystemExit("no block " + key)
            t = block_re(slab).sub(lambda m: asm + "\n", t, count=1)
            t = textpat.sub("", t, count=1)
            t = t.rstrip("\n") + "\n\n" + "\n".join(strs(tb + n, x) for n, x in new)
            nF += 1
        byfile[fm] = t
    for fm, t in byfile.items(): (WT / "data/maps" / fm / "scripts.inc").write_text(t)
    hdr = WT / "include/constants/flags_hoenn_npcs.h"
    out = [hdr.read_text().split("\n")[0] + "\n"]
    for n, v in sorted(flags.items(), key=lambda x: x[1]): out.append("#define %-48s FLAG_EXT_GENERAL(%d)\n" % (n, v))
    hdr.write_text("".join(out))
    (HERE / "flags_alloc.json").write_text(json.dumps(flags, indent=1))
    json.dump(log, open(HERE / "apply_log.json", "w"), indent=1)
    print("texts", nT, "functional", nF)
if __name__ == "__main__": main()
