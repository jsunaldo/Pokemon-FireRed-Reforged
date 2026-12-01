#!/usr/bin/env python3
"""v3 Hoenn Dewford gym: the real darkness puzzle (idempotent patch of data/maps/DewfordTown_Gym/scripts.inc).
Emerald: OnTransition sets the flash level from the number of beaten trainers (6 counted: Takao, Jocelyn, Laura, Brendan, Cristian,
Lilith; Kenji is not counted); each win brightens the room (animateflash + setflashlevel); beating Brawly lights the room fully.
No Flash needed."""
import os, re
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
P = "DewfordTown_Gym_EventScript_"
CH = [("TAKAO", "Takao"), ("JOCELYN", "Jocelyn"), ("LAURA", "Laura"), ("BRENDAN", "Brendan"), ("CRISTIAN", "Cristian"), ("LILITH", "Lilith")]
path = ROOT + "/data/maps/DewfordTown_Gym/scripts.inc"
s = open(path).read()
if "BrightenRoom" in s:
    print("dewford: already patched"); raise SystemExit
s = s.replace("DewfordTown_Gym_MapScripts::\n\t.byte 0\n", "DewfordTown_Gym_MapScripts::\n\tmap_script MAP_SCRIPT_ON_TRANSITION, DewfordTown_Gym_OnTransition\n\t.byte 0\n", 1)
blk = ["DewfordTown_Gym_OnTransition:", "\tcall %sSetFlashLevel" % P, "\tend\n"]
blk += ["%sSetFlashLevel::" % P, "\tgoto_if_set FLAG_BADGE_HOENN_KNUCKLE, %sSetLightsOn" % P,
        "\tgoto_if_defeated TRAINER_HLEADER_BRAWLY, %sSetLightsOn" % P, "\tcall %sCountTrainersDefeated" % P,
        "\tcopyvar VAR_0x8001, VAR_0x8000"]
for n in range(6):
    blk.append("\tgoto_if_eq VAR_0x8000, %d, %sSetFlashLevel%d" % (n, P, 7 - n))
blk += ["\tgoto %sSetFlashLevel1\n" % P, "%sSetLightsOn::\n\tsetflashlevel 0\n\treturn\n" % P]
for lv in range(1, 8):
    blk.append("%sSetFlashLevel%d::\n\tsetflashlevel %d\n\treturn\n" % (P, lv, lv))
blk += ["%sBrightenRoom::\n\tcall %sCountTrainersDefeated" % (P, P), "\tgoto_if_eq VAR_0x8000, VAR_0x8001, %sNoLightChange" % P, "\tcopyvar VAR_0x8001, VAR_0x8000"]
for n in range(1, 7):
    blk.append("\tgoto_if_eq VAR_0x8000, %d, %sAnimateFlash%dTrainers" % (n, P, n))
blk += ["", "%sNoLightChange::\n\treturn\n" % P, "@ a larger animateflash value is a smaller radius"]
for n in range(1, 7):
    blk.append("%sAnimateFlash%dTrainers::\n\tplayse SE_SWITCH\n\tanimateflash %d\n\tcall %sSetFlashLevel\n\treturn\n" % (P, n, 7 - n, P))
blk.append("%sAnimateFlashFullBrightness::\n\tplayse SE_SWITCH\n\tanimateflash 0\n\tcall %sSetFlashLevel\n\treturn\n" % (P, P))
cnt = ["%sCountTrainersDefeated::\n\tsetvar VAR_0x8000, 0" % P]
for i, (c, nm) in enumerate(CH):
    nxt = CH[i + 1][1] if i + 1 < len(CH) else "StopCountingTrainers"
    cnt.append("\tgoto_if_not_defeated TRAINER_HG_%s, %s%s%s" % (c, P, "Check" if i + 1 < len(CH) else "", nxt))
    cnt.append("\taddvar VAR_0x8000, 1")
    if i + 1 < len(CH):
        cnt.append("%sCheck%s::" % (P, nxt))
cnt.append("%sStopCountingTrainers::\n\treturn\n" % P)
# fix label of the first check entry: first check happens inline
cnt_txt = "\n".join(cnt)
cnt_txt = cnt_txt.replace("%sCheck%s::" % (P, CH[1][1]), "%sCheck%s::" % (P, CH[1][1]))
brighten = "".join("%s%sBrightenRoom::\n\tcall %sBrightenRoom\n\trelease\n\tend\n\n" % (P, nm, P) for _, nm in CH)
s = s.replace("DewfordTown_Gym_EventScript_GymGuide::", "\n".join(blk) + "\n" + cnt_txt + "\n" + brighten + "DewfordTown_Gym_EventScript_GymGuide::", 1)
for c, nm in CH:
    s, n = re.subn(r"(trainerbattle_single TRAINER_HG_%s, DewfordTown_Gym_Text_%sIntro, DewfordTown_Gym_Text_%sDefeat)\n" % (c, nm, nm),
                   r"\1, %s%sBrightenRoom\n" % (P, nm), s)
    assert n == 1, c
# leader: full brightness before the badge speech
s, n = re.subn(r"(DewfordTown_Gym_EventScript_BrawlyDefeated::\n)", r"\1\tcall %sAnimateFlashFullBrightness\n" % P, s)
assert n == 1
open(path, "w").write(s)
print("dewford: patched")
