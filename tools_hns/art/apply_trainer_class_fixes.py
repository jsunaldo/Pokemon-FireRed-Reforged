#!/usr/bin/env python3
"""One-shot applier for the trainer sprite / class audit (planning/trainer_sprite_audit.md).  Idempotent; run port_sage.py first. Python 3.9."""
import re
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent.parent

# trainer id -> (new class, new pic)   (None = keep)
TRAINERS = {
    **{"TRAINER_JR_" + n: ("SAGE", "SAGE") for n in ("CHOW", "NICO", "EDMOND", "NEAL", "JIN", "TROY", "SAGE_LI")},
    "TRAINER_JGYM_JEFFREY": ("SAGE", "SAGE"), "TRAINER_JGYM_PING": ("SAGE", "SAGE"),
    "TRAINER_JGYM_RONALD": ("EXPERT", "EXPERT_M"), "TRAINER_JGYM_DOUGLAS": ("EXPERT", "EXPERT_M"), "TRAINER_JGYM_BRAD": ("EXPERT", "EXPERT_M"),
    "TRAINER_JGYM_CLARISSA": ("EXPERT", "EXPERT_F"), "TRAINER_JGYM_ROXANNE": ("EXPERT", "EXPERT_F"),
    "TRAINER_WARDEN_KANTO": ("EXPERT", None),
    "TRAINER_BUTLER": ("RS_GENTLEMAN", None),
    "TRAINER_BUG_CATCHER_VICTOR": (None, "BUG_CATCHER"),
}
# (map, script label) -> new graphics id
OBJECTS = {
    ("SproutTower_1F", "SproutTower_1F_EventScript_Sage1"): "SAGE", ("SproutTower_1F", "SproutTower_1F_EventScript_Sage2"): "SAGE",
    ("SproutTower_1F", "SproutTower_1F_EventScript_SageChow"): "SAGE",
    ("SproutTower_2F", "SproutTower_2F_EventScript_SageEdmond"): "SAGE", ("SproutTower_2F", "SproutTower_2F_EventScript_SageNico"): "SAGE",
    ("SproutTower_3F", "SproutTower_3F_EventScript_SageNeal"): "SAGE", ("SproutTower_3F", "SproutTower_3F_EventScript_SageJin"): "SAGE",
    ("SproutTower_3F", "SproutTower_3F_EventScript_SageTroy"): "SAGE",
    ("EcruteakCity_Gym", "EcruteakCity_Gym_EventScript_Jeffrey"): "SAGE", ("EcruteakCity_Gym", "EcruteakCity_Gym_EventScript_Ping"): "SAGE",
    ("EcruteakCity", "EcruteakCity_EventScript_SageRight"): "SAGE",
    ("DragonsDen_Shrine", "DragonsDen_Shrine_EventScript_Elder2"): "SAGE", ("DragonsDen_Shrine", "DragonsDen_Shrine_EventScript_Elder3"): "SAGE",
    ("TinTower_1F", "TinTower_1F_EventScript_SageC"): "SAGE",
    ("BurnedTower_1F", "BurnedTower_1F_EventScript_Richardo"): "POKE_MANIAC",  # HnS BURGLAR sprite; FRLG burglars use POKE_MANIAC, not the biker
    ("MahoganyTown_Gym", "MahoganyTown_Gym_EventScript_Ronald"): "OLD_MAN_1",  # HnS uses OLD_MAN_1; was GENTLEMAN, wrong for an EXPERT
    ("Route121_SafariZoneEntrance", None): None,  # filled below by trainer lookup
}


def fix_trainers():
    for f in sorted(ROOT.glob("src/data/trainers*.h")):
        t = f.read_text()
        n = t
        for tid, (cls, pic) in TRAINERS.items():
            m = re.search(r"(\[%s\] = \{)(.*?)(\n    \},)" % tid, n, re.S)
            if not m:
                continue
            b = m.group(2)
            if cls:
                b = re.sub(r"(\.trainerClass = )TRAINER_CLASS_\w+", r"\1TRAINER_CLASS_" + cls, b)
            if pic:
                b = re.sub(r"(\.trainerPic = )TRAINER_PIC_\w+", r"\1TRAINER_PIC_" + pic, b)
            n = n[:m.start(2)] + b + n[m.end(2):]
        if n != t:
            f.write_text(n)


def set_gfx(mp, script, gfx):
    p = ROOT / "data/maps" / mp / "map.json"
    t = p.read_text()
    i = t.index('"script": "%s"' % script)
    j = t.rindex('"graphics_id"', 0, i)
    k = t.index("\n", j)
    new = re.sub(r'"OBJ_EVENT_GFX_\w+"', '"OBJ_EVENT_GFX_%s"' % gfx, t[j:k], count=1)
    if new != t[j:k]:
        p.write_text(t[:j] + new + t[k:])


def main():
    fix_trainers()
    for (mp, sc), g in OBJECTS.items():
        if sc:
            set_gfx(mp, sc, g)
    # Sage Li (Sprout Tower 3F): script label found through the trainer
    import json
    d = json.loads((ROOT / "data/maps/SproutTower_3F/map.json").read_text())
    for o in d["object_events"]:
        if o["graphics_id"] == "OBJ_EVENT_GFX_MR_FUJI":
            set_gfx("SproutTower_3F", o["script"], "SAGE")
    d = json.loads((ROOT / "data/maps/Route121_SafariZoneEntrance/map.json").read_text())
    for o in d["object_events"]:
        if o["graphics_id"] == "OBJ_EVENT_GFX_HIKER" and True:
            set_gfx("Route121_SafariZoneEntrance", o["script"], "CAMPER")
    print("ok")


if __name__ == "__main__":
    main()
