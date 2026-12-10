# exec()'d by gen_emptysweep.py.  MAPS = {map name: [N(...)]}.  Sources: Crystal / Crystal Legacy (Johto), Emerald (Hoenn), HnS for the Tin Tower sages.
CIV = "FLAG_HIDE_RADIO_TOWER_CIVILIANS"       # set only while Team Rocket holds the tower (VAR_ROCKET_ARC 3..5)

MAPS["EcruteakCity_SageOffice1"] = [
    N("SageGuard", "CHANNELER", 15, 2, "down", None, kind="raw",
      raw="\tlock\n\tfaceplayer\n\tcheckitem ITEM_CLEAR_BELL\n\tgoto_if_eq VAR_RESULT, TRUE, {s}_Bell\n\tmsgbox {t}_NoBell, MSGBOX_DEFAULT\n\trelease\n\tend\n\n{s}_Bell:\n\tmsgbox {t}_Bell, MSGBOX_DEFAULT\n\trelease\n\tend",
      raw_paras={"NoBell": ["The TIN TOWER is open only to those who carry the CLEAR BELL.", "Its chime tells us who the tower can trust."],
                 "Bell": ["That bell's chime is indicative of the bearer's soul.", "You... Truly are worthy."]}),
    N("SageWanderer", "CHANNELER", 10, 3, "down", ["The TIN TOWER ahead is a nine-tier tower of divine beauty.",
        "It soothes the soul of all who see it."]),
    N("Gramps", "OLD_MAN_1", 3, 3, "down", ["Two towers... Two POKéMON...",
        "But when one burned down, both POKéMON flew away, never to return."]),
]
MAPS["EcruteakCity_SageOffice2"] = [
    N("WiseSage", "CHANNELER", 6, 3, "down", ["We, the WISE TRIO, are the protectors of the legendary POKéMON."]),
    N("HistorySage", "CHANNELER", 2, 12, "right", ["In the past, there were two nine-tier towers here.",
        "The BRASS TOWER, which was said to awaken POKéMON, and the TIN TOWER, where POKéMON were said to rest.",
        "About 150 years ago, a lightning bolt struck one of the TOWERS. It burned for three days, until a sudden downpour put out the blaze.",
        "And that is how the BURNED TOWER came to be."]),
]

MAPS["Gate_Route43"] = [
    N("Officer", "POLICEMAN", 5, 5, "right", None, kind="raw",
      raw="\tlock\n\tfaceplayer\n\tgoto_if_set FLAG_GOT_ROUTE43_GATE_TM, {s}_Done\n\tmsgbox {t}_Found, MSGBOX_DEFAULT\n\tcheckitemspace ITEM_TM36, 1\n\tgoto_if_eq VAR_RESULT, FALSE, {s}_NoRoom\n\tgiveitem ITEM_TM36\n\tsetflag FLAG_GOT_ROUTE43_GATE_TM\n\trelease\n\tend\n\n{s}_NoRoom:\n\tmsgbox {t}_NoRoom, MSGBOX_DEFAULT\n\trelease\n\tend\n\n{s}_Done:\n\tmsgbox {t}_Avoid, MSGBOX_DEFAULT\n\trelease\n\tend",
      raw_paras={"Found": ["I got chased from my post by these thugs in black.", "They left this behind.",
                           "It makes me uncomfortable. Could you take it away?"],
                 "NoRoom": ["Your BAG is full. Make some room and come back."],
                 "Avoid": ["Use this gate to avoid walking in the grass."]}),
]
MAPS["Gate_MahoganyTown_Route43"] = [
    N("Officer", "POLICEMAN", 5, 5, "right", ["Only people headed up to LAKE OF RAGE have been through here lately."],
      kind="flag", cond=("ge", "VAR_ROCKET_ARC", 3), alt=["Nobody goes up to LAKE OF RAGE these days."]),
]

MAPS["NewBarkTown_PlayersHouse_1F"] = [
    N("MotherOfGold", "MOM", 11, 4, "down", ["My son GOLD is off on his own again. He never sends word home.",
        "You're the champion from KANTO, aren't you? I'm glad he has such strong trainers to look up to.",
        "Please, make yourself at home."]),
]

MAPS["Route26_House2"] = [
    N("Resident", "OLD_WOMAN", 3, 4, "down", ["Trainers heading for VICTORY ROAD stop in here to rest.",
        "Please, take your time and put your feet up."]),
]

MAPS["Route114_LanettesHouse"] = [
    N("Lanette", "WOMAN_2", 5, 4, "down", ["LANETTE: Oh! {PLAYER}!",
        "I'm sorry everything is so cluttered. When I get engrossed in research, things end up this way.",
        "May I offer advice about my POKéMON Storage System?",
        "You should organize your BOXES so you can tell which POKéMON are in them."]),
]

# ---- Goldenrod Radio Tower: civilians (hidden only while Team Rocket holds the tower) -------------------------------------------
MAPS["GoldenrodCity_RadioTower_1F"] = [
    N("Receptionist", "CABLE_CLUB_RECEPTIONIST", 10, 6, "down", ["Welcome!", "Hello. I'm sorry, but we're not offering any tours today."], hide=CIV),
    N("Lass", "LASS", 17, 8, "left", ["BEN is a fabulous DJ.", "His sweet voice makes me melt!"], hide=CIV),
    N("Youngster", "YOUNGSTER", 16, 8, "right", ["I love MARY, from POKéMON TALK.", "I only know what she sounds like, though."], hide=CIV),
]
MAPS["GoldenrodCity_RadioTower_2F"] = [
    N("SuperNerd", "BALDING_MAN", 8, 10, "right", ["Radio waves from this tower reach all of JOHTO.", "Tune in!"], hide=CIV),
    N("Teacher", "WOMAN_3", 16, 10, "lr", ["Lullabies on the radio may make POKéMON sleep."], rx=1, hide=CIV),
    N("Jigglypuff", "JIGGLYPUFF", 20, 6, "down", ["JIGGLYPUFF: Jiggly..."], kind="mon", species="SPECIES_JIGGLYPUFF", hide=CIV),
]
MAPS["GoldenrodCity_RadioTower_3F"] = [
    N("SuperNerd", "BALDING_MAN", 10, 8, "up", ["We have recordings of the cries of all POKéMON that have been found.",
        "We must have about 200 kinds."], hide=CIV),
    N("GymGuide", "GYM_GUY", 12, 11, "down", ["To trainers, POKéMON are their beloved partners.",
        "It was terrible how TEAM ROCKET tried to control POKéMON."], hide=CIV),
]
MAPS["GoldenrodCity_RadioTower_4F"] = [
    N("Fisher", "FISHER", 9, 8, "up", ["I listened to the radio while I was at the RUINS.", "I heard a strange broadcast there."], hide=CIV),
    N("DjMary", "WOMAN_3", 15, 11, "down", ["MARY: Please tune in to me on PROF. OAK's POKéMON TALK show."], hide=CIV),
    N("Meowth", "MEOWTH", 16, 11, "down", ["MEOWTH: Meowth..."], kind="mon", species="SPECIES_MEOWTH", hide=CIV),
]
MAPS["GoldenrodCity_RadioTower_5F"] = [
    N("Ben", "ROCKER", 13, 7, "left", ["BEN: Do you listen to our music?"], hide=CIV),
]

# ---- plain gap fills ------------------------------------------------------------------------------------------------------------
MAPS["CherrygroveCity_House2"] = [
    N("Lass", "LASS", 8, 5, "left", ["POKéMON change?", "I would be shocked if one did that!"]),
    N("Youngster", "YOUNGSTER", 2, 3, "right", ["POKéMON gain experience in battle and change their form."]),
]
MAPS["GoldenrodCity_BillsHouse"] = [
    N("BillsMother", "WOMAN_3", 9, 3, "down", ["My husband was once known as a POKéMANIAC.", "BILL must have taken after his father."]),
    N("BillsSister", "LITTLE_GIRL", 2, 5, "wander", ["My big brother BILL made the PC POKéMON storage system."], rx=1, ry=1),
]
MAPS["MahoganyTown_House1"] = [
    N("Teacher", "WOMAN_3", 3, 3, "ud", ["My favorite radio program? I'd say POKéMON MUSIC."], ry=1),
]
MAPS["Gate_IlexForest_Route34"] = [
    N("Teacher", "WOMAN_3", 9, 3, "left", ["Oh, honey. You're making a POKéDEX?", "It must be hard if POKéMON won't appear. Be patient, and try a different patch of grass."]),
]
MAPS["GoldenrodCity_DepartmentStore_5F"] = [
    N("TradeFan", "FAT_MAN", 14, 8, "wander", ["You can't rename a POKéMON you get in a trade.",
        "The name is a reflection of the original trainer's feelings for it."], rx=1, ry=1),
]
MAPS["GoldenrodCity_DepartmentStoreBasement"] = [
    N("Machop", "MACHOP", 7, 8, "down", ["MACHOP: Gugooh!"], kind="mon", species="SPECIES_MACHOP"),
]
