#!/usr/bin/env python3
"""Write np1_review.md (every new/changed line + every new team) from data/scripts/np1_nostalgia.inc and the generated party files."""
import re, sys
ROOT = "."
inc = open(ROOT + "/data/scripts/np1_nostalgia.inc", encoding="utf-8").read()
texts = {}
for m in re.finditer(r"^(\w+):\n((?:\t\.string .*\n)+)", inc, re.M):
    s = "".join(re.findall(r'\.string "(.*)"', m.group(2)))
    s = s.replace("\\n", "\n").replace("\\l", "\n").replace("\\p", "\n\n").rstrip("$")
    texts[m.group(1)] = s
def T(label):
    return "> " + texts[label].replace("\n", "\n> ")
def entry(label, who, where, when):
    return "**%s** | %s | %s\n\n%s\n\n" % (who, where, when, T(label))

out = ["# np1 review: nostalgia pack A (story replacements)\n\nBranch `np1`. Every new or changed line, every new team. `{PLAYER}` = the player's name; `{PLAYER}` may be 7 letters.\n\nFormat: who | where | when it appears, then the full text.\n"]
def sec(t): out.append("\n## %s\n\n" % t)
sec("1. Birch and the Zigzagoon, again (Route 101)")
out.append("Trigger: FLAG_HCAST_LAB_DONE set (the Brendan & May tag battle in Birch's lab won) and FLAG_NP1_R101_DONE not yet set. Walk onto Route 101 from Littleroot (south edge, trigger tiles (10,19)/(11,19), Emerald's). One time only. Birch's lines never refer to Littleroot as the player's home.\n\nFlow: Emerald's Zigzagoon chase and exit blockers, unchanged. The player saves Birch with THEIR OWN party: a scripted wild battle vs ZIGZAGOON Lv 3 (Route 101's wild level), no party swap. Won or caught: Birch thanks the player, the screen fades, and the player is warped into Birch's lab (arrives at (6,5), directly below Birch at (6,4)). If the player runs (or the ZIGZAGOON flees): Birch says the exit-blocker line and the exits stay blocked; talking to Birch or to the ZIGZAGOON restarts the battle. If the player whites out: the scene stays pending (FLAG_NP1_R101_DONE unset) and re-arms on the next entry to Route 101.\n\nIn the lab: Birch's speech, then the player picks TREECKO / TORCHIC / MUDKIP (multichoice 130, POKéMON picture, YES/NO), receives it at Lv 5 (same level as Steven's Beldum), nickname prompt, goes to a box if the party is full (randomizer-aware, as before). If party AND boxes are full, Birch keeps it (FLAG_NP1_STARTER_OWED stays set) and talking to him re-offers the choice until received. FLAG_NP1_R101_DONE is set once the lab scene starts, so the Route 101 trigger never fires again. Afterwards Birch's normal lab dialogue resumes.\n\n")
for lab, who, where, when in [
 ("Route101_Text_HelpMe", "PROF. BIRCH (off screen)", "Route 101", "scene start"),
 ("Route101_Text_PleaseHelp", "PROF. BIRCH", "Route 101", "after the Zigzagoon chase (then the wild battle starts)"),
 ("Route101_Text_DontLeaveMe", "PROF. BIRCH", "Route 101", "if the player walks toward an exit during the scene (Emerald line), and after running from / losing track of the ZIGZAGOON"),
 ("Route101_Text_ThankYou", "PROF. BIRCH", "Route 101", "after the win or catch, before the fade and warp"),
 ("NP1_Lab_Text_Thanks", "PROF. BIRCH", "Birch's lab", "first speech; the starter menu opens at the end"),
 ("NP1_Lab_Text_PickAgain", "PROF. BIRCH", "Birch's lab", "after answering NO at the confirm (fragment of the line above)"),
 ("NP1_Lab_Text_TakeThisOne", "narration", "Birch's lab", "after picking a POKéMON (shows it, YES/NO)"),
 ("NP1_Lab_Text_AfterReceiving", "PROF. BIRCH", "Birch's lab", "after the starter is received"),
 ("NP1_Lab_Text_NoRoom", "PROF. BIRCH", "Birch's lab", "only if party and boxes are completely full"),
 ("NP1_Lab_Text_Reoffer", "PROF. BIRCH", "Birch's lab", "talking to him while the starter is still owed")]:
    out.append(entry(lab, who, where, when))
out.append("Menu: TREECKO / TORCHIC / MUDKIP (new multichoice MULTICHOICE_NP1_STARTERS = 130). Wild battle: ZIGZAGOON Lv 3 vs the player's own party.\n")

sec("2. Ex-grunts with new jobs")
out.append("Talk to them, YES/NO for the battle \"for old times' sake\". One-time battles (trainer flag), route-scaled like Hoenn route trainers (top mon = 73 + Hoenn badges, Hard Mode capped; the lower mon keeps its Emerald level gap). Always there (no gating).\n\n")
for lab, who, where, when in [
 ("SlateportCity_Harbor_Text_AquaGrunt1Intro", "EX-GRUNT (Aqua, male, battle)", "Slateport Harbor (7,10)", "talk"),
 ("SlateportCity_Harbor_Text_AquaGrunt1Decline", "same", "same", "answer NO"),
 ("SlateportCity_Harbor_Text_AquaGrunt1Defeat", "same", "same", "after the battle"),
 ("SlateportCity_Harbor_Text_AquaGrunt1After", "same", "same", "every later talk"),
 ("SlateportCity_Harbor_Text_AquaGrunt2Intro", "EX-GRUNT (Aqua, female, battle)", "Slateport Harbor (3,12)", "talk"),
 ("SlateportCity_Harbor_Text_AquaGrunt2Decline", "same", "same", "answer NO"),
 ("SlateportCity_Harbor_Text_AquaGrunt2Defeat", "same", "same", "after the battle"),
 ("SlateportCity_Harbor_Text_AquaGrunt2After", "same", "same", "every later talk"),
 ("SlateportCity_Harbor_Text_AquaGrunt3", "Aqua ex-grunt (male, chat only)", "Slateport Harbor (15,12)", "talk"),
 ("MtChimney_CableCarStation_Text_MagmaGrunt2Intro", "EX-GRUNT (Magma, female, battle)", "Mt. Chimney Cable Car Station (9,9)", "talk"),
 ("MtChimney_CableCarStation_Text_MagmaGrunt2Decline", "same", "same", "answer NO"),
 ("MtChimney_CableCarStation_Text_MagmaGrunt2Defeat", "same", "same", "after the battle"),
 ("MtChimney_CableCarStation_Text_MagmaGrunt2After", "same", "same", "every later talk"),
 ("MtChimney_CableCarStation_Text_MagmaGrunt3", "Magma ex-grunt (male, chat only)", "Mt. Chimney Cable Car Station (3,9)", "talk"),
 ("LavaridgeTown_Text_MagmaGrunt1Intro", "EX-GRUNT (Magma, male, battle)", "Lavaridge Town hot springs (6,5)", "talk"),
 ("LavaridgeTown_Text_MagmaGrunt1Decline", "same", "same", "answer NO"),
 ("LavaridgeTown_Text_MagmaGrunt1Defeat", "same", "same", "after the battle"),
 ("LavaridgeTown_Text_MagmaGrunt1After", "same", "same", "every later talk")]:
    out.append(entry(lab, who, where, when))
parties = open(ROOT + "/src/data/trainer_parties_np1.h").read()
def team(sym):
    body = re.search(sym + r"\[\] = \{\n(.*?)\n\};", parties, re.S).group(1)
    return ", ".join("%s Lv %s" % (m.group(3)[8:].title(), m.group(2)) for m in re.finditer(r"\.iv = (\d+), \.lvl = (\d+), \.species = (\w+)", body)) + "  (iv %s)" % re.search(r"\.iv = (\d+)", body).group(1)
out.append("### Ex-grunt teams (Emerald Legacy grunt teams; IV floor 100; levels are the EL data levels, rescaled at battle time)\n\n")
for const, sym, src in [("TRAINER_NP1_GRUNT_AQUA_1 (2510)", "sParty_Np1GruntAqua1", "EL GRUNT_RUSTURF_TUNNEL"), ("TRAINER_NP1_GRUNT_AQUA_2 (2511)", "sParty_Np1GruntAqua2", "EL GRUNT_UNUSED"), ("TRAINER_NP1_GRUNT_MAGMA_1 (2512)", "sParty_Np1GruntMagma1", "EL GRUNT_JAGGED_PASS"), ("TRAINER_NP1_GRUNT_MAGMA_2 (2513)", "sParty_Np1GruntMagma2", "EL GRUNT_SPACE_CENTER_3")]:
    out.append("- %s, class TEAM AQUA/MAGMA, name EX-GRUNT, from %s: %s\n" % (const, src, team(sym)))

sec("3. Reformed admins (after the Hoenn League)")
out.append("Appear only once FLAG_HOENN_LEAGUE_CLEARED is set (Steven beaten); their map's OnTransition shows or hides them. One-time battle each (trainer flag). Teams = Emerald Legacy admin teams, scaled like the HCAST cast (E4Round2ScaleLevel: top mon at GetProgressLevelCap(), the others keep their EL gaps). Shelly is untouched.\n\n")
for lab, who, where, when in [
 ("SlateportCity_Harbor_Text_MattIntro", "MATT", "Slateport Harbor (8,10)", "talk (after the Hoenn League)"),
 ("SlateportCity_Harbor_Text_MattDecline", "MATT", "same", "answer NO"),
 ("SlateportCity_Harbor_Text_MattDefeat", "MATT", "same", "after the battle"),
 ("SlateportCity_Harbor_Text_MattAfter", "MATT", "same", "every later talk"),
 ("LavaridgeTown_Text_TabithaIntro", "TABITHA", "Lavaridge Town hot springs (3,4)", "talk (after the Hoenn League)"),
 ("LavaridgeTown_Text_TabithaDecline", "TABITHA", "same", "answer NO"),
 ("LavaridgeTown_Text_TabithaDefeat", "TABITHA", "same", "after the battle"),
 ("LavaridgeTown_Text_TabithaAfter", "TABITHA", "same", "every later talk"),
 ("MeteorFalls_1F_1R_Text_CourtneyIntro", "COURTNEY", "Meteor Falls 1F (13,20)", "talk (after the Hoenn League)"),
 ("MeteorFalls_1F_1R_Text_CourtneyDecline", "COURTNEY", "same", "answer NO"),
 ("MeteorFalls_1F_1R_Text_CourtneyDefeat", "COURTNEY", "same", "after the battle"),
 ("MeteorFalls_1F_1R_Text_CourtneyAfter", "COURTNEY", "same", "every later talk")]:
    out.append(entry(lab, who, where, when))
out.append("### Admin teams (2514-2516; ITEM_CUSTOM_MOVES, held items and moves exactly as Emerald Legacy, 2 Full Restores)\n\n")
for const, sym, src in [("TRAINER_NP1_MATT (2514)", "sParty_Np1Matt", "EL TRAINER_MATT"), ("TRAINER_NP1_TABITHA (2515)", "sParty_Np1Tabitha", "EL TRAINER_TABITHA_MOSSDEEP"), ("TRAINER_NP1_COURTNEY (2516)", "sParty_Np1Courtney", "EL TRAINER_COURTNEY_2")]:
    body = re.search(sym + r"\[\] = \{\n(.*?)\n\};", parties, re.S).group(1)
    mons = [ "%s Lv %s %s [%s]" % (m.group(3)[8:].title(), m.group(2), "" if m.group(4) == "ITEM_NONE" else m.group(4)[5:].title().replace("_", " "), m.group(5).replace("MOVE_", "").title().replace("_", " ")) for m in re.finditer(r"\.iv = (\d+), \.lvl = (\d+), \.species = (\w+), \.heldItem = (\w+), \.moves = \{([^}]*)\}", body)]
    out.append("- %s from %s:\n" % (const, src) + "".join("  - %s\n" % x for x in mons) + "  - ace = the last mon (highest level in the data) is set to the progress level cap (96..100 after the League); the rest keep their EL gaps.\n")

sec("4. Mauville storyteller (Mauville Pokemon Center 1F, (2,3), Emerald's MauvilleOldMan spot)")
out.append("Old man sprite (FR OLD_MAN_1). Each talk: intro YES/NO, then one fixed tale, rotating (VAR_NP1_OLDMAN_TALE). Before the Hoenn League: Brendan tale, Champion tale, Brendan, ... After the League: Brendan, Champion, player's tale, Brendan, ... No easy-chat or record mixing. Champion verified in code as STEVEN (Ever Grande Champion's Room, TRAINER_HLEAGUE_STEVEN, Champion 95; Wallace leads the Sootopolis gym).\n\n")
for lab, who, when in [
 ("MauvilleCity_PokemonCenter_1F_Text_WillYouHearMyTale", "STORYTELLER (Emerald's line)", "every talk"),
 ("MauvilleCity_PokemonCenter_1F_Text_StorytellerFeelingTheBlues", "STORYTELLER (Emerald's line)", "answer NO"),
 ("MauvilleCity_PokemonCenter_1F_Text_TaleBrendan", "STORYTELLER", "tale 1"),
 ("MauvilleCity_PokemonCenter_1F_Text_TaleChampion", "STORYTELLER", "tale 2"),
 ("MauvilleCity_PokemonCenter_1F_Text_CouldThereBeOtherLegends", "STORYTELLER (Emerald's line)", "end of tales 1 and 2"),
 ("MauvilleCity_PokemonCenter_1F_Text_TalePlayer", "STORYTELLER", "tale 3, only after the Hoenn League"),
 ("MauvilleCity_PokemonCenter_1F_Text_NewLegend", "STORYTELLER (Emerald's line)", "end of tale 3")]:
    out.append(entry(lab, who, "Mauville PC 1F", when))

sec("5. Lilycove Trainer Fan Club")
out.append("Eight members: the four already in v3 (Lass, Man, Pokefan M, Little Girl; their old lines are replaced) plus the four hr1 skipped (Ninja Boy at (7,11) shown with LITTLE_BOY, Boy (1,9), Woman (3,10), Expert F (10,10) shown with OLD_WOMAN; Emerald positions). The interviewer and the fan-count TV show are not restored (they need the fan-club engine). Before FLAG_HOENN_LEAGUE_CLEARED: the members are fans of the Champion (Emerald's \"favourite trainer\" lines with STEVEN filled in). After: Emerald's \"you're our favourite\" lines for the player.\n\n")
pairs = [("Lass (3,11)", "LassStevenFan", "ImPullingForYou"), ("Man (8,10)", "ManStevenFan", "YoureOneWeWantToWin"), ("Pokefan M (6,11)", "WeDiscussStrongestTrainers", "YouveSurpassedUs"), ("Little Girl (5,8)", "LittleGirlStevenFan", "OhWoweeItsPlayer"), ("Ninja Boy (7,11)", "NinjaBoyStevenFan", "WantToBeStrongLikeYou"), ("Boy (1,9)", "BoyStevenFan", "YoureAmazingAfterAll"), ("Woman (3,10)", "WomanStevenFan", "YouChangedMyMind"), ("Expert F (10,10)", "HaventRealizedPotential", "YouImpressive")]
for who, a, b in pairs:
    out.append("**%s** | Lilycove Trainer Fan Club\n\nBefore the Hoenn League:\n\n%s\n\nAfter the Hoenn League:\n\n%s\n\n" % (who, T("LilycoveCity_PokemonTrainerFanClub_Text_" + a), T("LilycoveCity_PokemonTrainerFanClub_Text_" + b)))
out.append("Changed from Emerald: Pokefan M's after-line (\"You've surpassed your own father in every regard!\" would imply the player is Norman's child) now says \"all of us\". The Lass's old Brawly line is gone (before the League she is a Steven fan like the others).\n")
sec("Appendix: ids, flags, reclaimed graphics")
out.append("""- Flags FLAG_EXT_GENERAL(640..647; 642 retired) incl. FLAG_NP1_STARTER_OWED = 647, vars VAR_EXT(246) VAR_NP1_ROUTE101_STATE and VAR_EXT(247) VAR_NP1_OLDMAN_TALE (include/constants/flags_np1.h).
- Trainers 2510..2516 (include/constants/opponents_np1.h). Route-style (list for the route_peak_table regen): 2510-2513 (the four ex-grunts). HCAST-style: 2514-2516 (admins).
- Multichoice id 130 (MULTICHOICE_NP1_STARTERS). VAR_NP1_ROUTE101_STATE values: 0 idle, 1 pending, 2 running, 4 lab thank-you scene (lab ON_FRAME_TABLE).
- Object gfx: new 236 (Birch's bag, now unused), 237 (Aqua grunt M), 238 (Magma grunt M); RECLAIMED 67 (was UNUSED_MALE_RECEPTIONIST -> Aqua grunt F), 104 (TRAINER_TIPS -> Magma grunt F), 148 (DEOXYS_D -> Matt), 149 (DEOXYS_A -> Tabitha), 21 (SITTING_BOY -> Courtney). NUM_OBJ_EVENT_GFX is now 239.
  Proof (grep of data/, src/, include/, tools_hns/, tools/, asm/ at the base commit 05ca378b5): each of those five OBJ_EVENT_GFX_* names appeared only in its #define, in object_event_graphics_info_pointers.h (the table) and, for the text-colour table, as a comment in src/dynamic_placeholder_text_util.c; zero map.json objects, zero scripts, no numeric VAR_OBJ_GFX_ID use, and none is a player avatar. (scratchpad/nostalgia/gfxrefs.py is the scan.) The old info structs and picture data stay in the tree as dead, unreferenced data.
- Palette tags 0x1190 (bag), 0x1191 (Aqua: grunt M/F + Matt share one palette), 0x1192 (Magma: grunt M/F + Tabitha + Courtney share one); OBJ_EVENT_PAL_TAG_ACE_LAST moved to 0x1192.
""")
open(sys.argv[1] if len(sys.argv) > 1 else "np1_review.md", "w", encoding="utf-8").write("".join(out))
print("ok")
