#!/usr/bin/env python3
"""One-shot patcher: Indigo Plateau rooms 1-4 host the E4 round 2 cast (Will, Koga, Bruno, Karen) once round 2 is
unlocked. Idempotent (skips a room that already has _EventScript_Round2). Run from the worktree root."""
import json, os, re
ROOMS = [
  # map, npc script, defeated flag, trainer, key, name, r1 gfx, r2 gfx, intro, defeat, post, cleared
  ("PokemonLeague_LoreleisRoom", "Lorelei", "FLAG_DEFEATED_LORELEI", "TRAINER_E4R2_WILL", "WILL", "OBJ_EVENT_GFX_LORELEI", "OBJ_EVENT_GFX_COOLTRAINER_M",
   "WILL: I am WILL of the ELITE FOUR.\\p"
   "I trained in JOHTO, and now I have come\\n"
   "home to the INDIGO PLATEAU.\\p"
   "My POKéMON have already seen how this\\n"
   "battle ends. They saw you losing.$",
   "My POKéMON saw it wrong?\\n"
   "…How could that be?$",
   "Not even my POKéMON saw you coming.\\p"
   "Go on. The next room is KOGA's.$",
   "WILL: I still see a strong future\\n"
   "for you. Keep climbing.$"),
  ("PokemonLeague_BrunosRoom", "Bruno", "FLAG_DEFEATED_BRUNO", "TRAINER_E4R2_KOGA", "KOGA", "OBJ_EVENT_GFX_BRUNO", "OBJ_EVENT_GFX_KOGA",
   "KOGA: Fwahahaha!\p"
   "I am KOGA of the ELITE FOUR.\p"
   "My daughter JANINE keeps the FUCHSIA GYM\n"
   "now. I came back to the PLATEAU.\p"
   "A ninja's poison is patient.\n"
   "Your POKéMON will not outlast it!$",
   "Humph! You have proven your worth!$",
   "You are no ordinary challenger.\p"
   "Proceed. BRUNO is waiting.$",
   "KOGA: A ninja never rests.\n"
   "Neither should you.$"),
  ("PokemonLeague_AgathasRoom", "Agatha", "FLAG_DEFEATED_AGATHA", "TRAINER_E4R2_BRUNO", "BRUNO", "OBJ_EVENT_GFX_AGATHA", "OBJ_EVENT_GFX_BRUNO",
   "BRUNO: I am BRUNO of the ELITE FOUR.\p"
   "I have kept training since you last\n"
   "saw me. So have my POKéMON.\p"
   "Hoo hah! Show me what the road through\n"
   "JOHTO has made of you!$",
   "Why? How could I lose?$",
   "My job is done.\n"
   "KAREN is next. Do not take her lightly.$",
   "BRUNO: Training never ends.\n"
   "Hoo hah!$"),
  ("PokemonLeague_LancesRoom", "Lance", "FLAG_DEFEATED_LANCE", "TRAINER_E4R2_KAREN", "KAREN", "OBJ_EVENT_GFX_LANCE", "OBJ_EVENT_GFX_COOLTRAINER_F",
   "KAREN: I am KAREN of the ELITE FOUR.\p"
   "Strong or weak, the POKéMON that win\n"
   "are the ones their trainers trust.\p"
   "Let us see whom your POKéMON trust.$",
   "Hmm. They trust you very much.$",
   "You have earned the right to see\n"
   "the CHAMPION.\p"
   "LANCE is waiting beyond that door.$",
   "KAREN: Trust your POKéMON, as they\n"
   "trust you.$"),
]
def fmt_text(txt):
    """txt: real newlines = \\n line breaks, literal backslash-p = paragraph break, ends with $."""
    parts = [x for x in re.split(r"(\\p|\n)", txt.rstrip("$")) if x != ""]
    lines, cur = [], ""
    for x in parts:
        if x == "\n":
            lines.append(cur + "\\n"); cur = ""
        elif x == "\\p":
            lines.append(cur + "\\p"); cur = ""
        else:
            cur += x
    lines.append(cur + "$")
    return "\n".join('    .string "%s"' % l for l in lines)


for (mp, npc, dflag, trainer, key, g1, g2, intro, defeat, post, cleared) in ROOMS:
    base = "data/maps/%s/" % mp
    sp = base + "scripts.inc"
    s = open(sp).read()
    if "_EventScript_Round2::" in s:
        print("skip", mp); continue
    # 1. dispatch right after faceplayer in the NPC script
    head = "%s_EventScript_%s::\n\tlock\n\tfaceplayer\n" % (mp, npc)
    assert head in s, mp
    s = s.replace(head, head + "\tspecial CheckE4Round2Era\n\tgoto_if_eq VAR_RESULT, TRUE, %s_EventScript_Round2\n" % mp, 1)
    # 2. door stays open once round 2 is cleared
    m = re.search(r"(\tcall_if_set %s, %s_EventScript_SetDoorOpen\n)" % (dflag, mp), s)
    assert m, mp
    s = s.replace(m.group(1), m.group(1) + "\tcall_if_set FLAG_E4_ROUND2_CLEARED, %s_EventScript_SetDoorOpen\n" % mp, 1)
    # 3. OnTransition: gfx var
    setgfx = ("\tsetvar VAR_OBJ_GFX_ID_0, %s\n\tspecial CheckE4Round2Era\n"
              "\tcall_if_eq VAR_RESULT, TRUE, %s_EventScript_SetR2Gfx\n") % (g1, mp)
    if "MAP_SCRIPT_ON_TRANSITION" in s:
        s = re.sub(r"(%s_OnTransition::\n)" % mp, lambda mm: mm.group(1) + setgfx, s, 1)
    else:
        s = s.replace("\t.byte 0\n", "\tmap_script MAP_SCRIPT_ON_TRANSITION, %s_OnTransition\n\t.byte 0\n" % mp, 1)
        s = s.replace("%s_OnResume::" % mp, "%s_OnTransition::\n%s\tend\n\n%s_OnResume::" % (mp, setgfx, mp), 1)
    extra = ""
    if mp == "PokemonLeague_LancesRoom":
        extra = "\tsetvar VAR_OBJ_GFX_ID_1, OBJ_EVENT_GFX_GENGAR\n"
        s = s.replace("\tsetvar VAR_OBJ_GFX_ID_0, %s\n\tspecial" % g1, "\tsetvar VAR_OBJ_GFX_ID_1, OBJ_EVENT_GFX_DRAGONITE\n\tsetvar VAR_OBJ_GFX_ID_0, %s\n\tspecial" % g1, 1)
    s += """
@ ---- v3 Elite Four round 2: %(key)s holds this room ----
%(mp)s_EventScript_SetR2Gfx::
	setvar VAR_OBJ_GFX_ID_0, %(g2)s
%(extra)s	return

%(mp)s_EventScript_Round2::
	goto_if_set FLAG_E4_ROUND2_CLEARED, %(mp)s_EventScript_R2Cleared
	goto_if_set %(dflag)s, %(mp)s_EventScript_R2PostBattle
	msgbox %(mp)s_Text_R2Intro
	setflag FLAG_TEMP_3
	setflag FLAG_TEMP_5
	trainerbattle_no_intro %(trainer)s, %(mp)s_Text_R2Defeat
	clearflag FLAG_TEMP_5
	setflag %(dflag)s
	call PokemonLeague_EventScript_OpenDoor
	msgbox %(mp)s_Text_R2PostBattle
	release
	end

%(mp)s_EventScript_R2PostBattle::
	msgbox %(mp)s_Text_R2PostBattle
	release
	end

%(mp)s_EventScript_R2Cleared::
	msgbox %(mp)s_Text_R2Cleared
	release
	end
""" % dict(key=key, mp=mp, g2=g2, extra=extra.replace("\treturn\n", ""), dflag=dflag, trainer=trainer)
    open(sp, "w").write(s)
    t = open(base + "text.inc").read()
    for suffix, txt in (("R2Intro", intro), ("R2Defeat", defeat), ("R2PostBattle", post), ("R2Cleared", cleared)):
        t += "\n%s_Text_%s::\n%s\n" % (mp, suffix, fmt_text(txt))
    open(base + "text.inc", "w").write(t)
    # 4. map.json gfx -> var
    jp = base + "map.json"
    j = json.load(open(jp))
    for o in j["object_events"]:
        if o["graphics_id"] == g1:
            o["graphics_id"] = "OBJ_EVENT_GFX_VAR_0"
        elif mp == "PokemonLeague_LancesRoom" and o["graphics_id"] == "OBJ_EVENT_GFX_DRAGONITE":
            o["graphics_id"] = "OBJ_EVENT_GFX_VAR_1"
    open(jp, "w").write(json.dumps(j, indent=2) + "\n")
    print("patched", mp)
