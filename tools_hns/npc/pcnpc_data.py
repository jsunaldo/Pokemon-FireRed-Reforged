# exec()'d by gen_pcnpc.py: defines MAPS = {map name: [N(...)]}.  Source = Crystal Legacy maps/*.asm, adapted (see planning/johto_missing_npcs.md).
# N(who, gfx, x, y, movement, paragraphs, rx, ry, kind=..., **extras)

ROCKET_DONE = ("ge", "VAR_ROCKET_ARC", 6)

MAPS["VioletCity_PokemonCenter"] = [
    N("GameboyKid", "GBA_KID", 13, 5, "down", ["A guy named BILL made the POKéMON PC storage system."]),
    N("Gentleman", "GENTLEMAN", 2, 5, "look", ["It was around three years ago.",
        "TEAM ROCKET was up to no good with POKéMON.", "But justice prevailed. A young kid broke them up."]),
    N("Youngster", "YOUNGSTER", 10, 5, "down", ["POKéMON are smart. They won't obey a trainer they don't respect.",
        "Without the right GYM BADGES, they will just do as they please."]),
]

MAPS["AzaleaTown_PokemonCenter"] = [
    N("Gentleman", "GENTLEMAN", 9, 6, "ud", ["Back in my day, a POKéMON had to know CUT just to clear a bush.",
        "Now you just carry a MACHETE! Trainers have it easy these days."], ry=1),
    N("FishingGuru", "FISHER", 13, 4, "down", ["BILL's PC can store 30 POKéMON in each BOX, and there are 14 BOXES.",
        "That's plenty of room for a collector!"]),
    N("PokefanF", "WOMAN_2", 2, 5, "wander", ["Do you know about APRICORNS?",
        "Crack one open, hollow it out and fit it with a special device. Then you can catch POKéMON with it.",
        "Before POKé BALLS were invented, everyone used APRICORNS.", "KURT in this town still makes BALLS by hand."], rx=1, ry=1),
]

MAPS["BlackthornCity_PokemonCenter"] = [
    N("CooltrainerM", "COOLTRAINER_M", 5, 6, "lr", None, rx=1, kind="friend3",
      low=["You haven't tamed your POKéMON.", "If you aren't nice, it'll pout."],
      mid=["POKéMON get more friendly if you spend time with them."],
      high=["Wow! You and your POKéMON are really close!"]),
]

MAPS["CherrygroveCity_PokemonCenter"] = [
    N("Fisher", "FISHER", 2, 3, "up", ["It's great. I can store hundreds of POKéMON, and it's all free."]),
    N("Gentleman", "GENTLEMAN", 9, 6, "up", ["That PC is free for any trainer to use."]),
    N("Teacher", "WOMAN_3", 2, 6, "right", ["If your POKéMON are hurt, the nurse will heal them for free.",
        "And you can store the ones you can't carry in any PC here."]),
]

MAPS["CianwoodPokecenter"] = [
    N("Lass", "LASS", 1, 5, "ud", ["Don't you get the urge to show off your POKéMON to friends?",
        "I wish I could show the POKéMON I raised to my pal in VIOLET."], ry=1),
    N("GymGuide", "GYM_GUY", 5, 4, "down", ["The POKéMON GYM trainers here are macho bullies.",
        "If I stick around, they might come after me.",
        "Here's some advice: the GYM LEADER uses the FIGHTING-type.",
        "So you should confound him with psychic POKéMON. Wipe out his POKéMON before they can use their physical strength.",
        "And those boulders in the middle of the GYM? If you don't move them correctly, you won't reach the GYM LEADER.",
        "If you get stuck, go outside and come back in."],
      kind="flag", cond=("set", "FLAG_BADGE_JOHTO_STORM"), alt=["{PLAYER}! You won!", "I could tell by looking at you!"]),
    N("SuperNerd", "SCIENTIST", 9, 6, "lr", ["I love showing off the POKéMON that I've raised. Don't you?",
        "I'm going to get into a bunch of battles, and show off my POKéMON!"], rx=1),
]

MAPS["EcruteakCity_PokemonCenter"] = [
    N("PokefanM", "FAT_MAN", 9, 6, "look", ["The way the KIMONO GIRLS dance is marvelous.",
        "Just like the way they use their POKéMON."]),
    N("CooltrainerF", "COOLTRAINER_F", 2, 5, "look", ["MORTY, the GYM LEADER, is soooo cool.",
        "His POKéMON are really tough too."]),
    N("GymGuide", "GYM_GUY", 13, 4, "down", ["LAKE OF RAGE...", "The appearance of a GYARADOS swarm...",
        "I smell a conspiracy. I know it!"],
      kind="flag", cond=ROCKET_DONE, alt=["I knew it! A conspiracy!", "TEAM ROCKET was behind those GYARADOS at LAKE OF RAGE all along!"]),
]

MAPS["GoldenrodCity_PokemonCenter"] = [
    N("GameboyKid", "GBA_KID", 14, 6, "down", ["Don't spend your whole wallet at the GAME CORNER!",
        "Save some for the DEPT. STORE."]),
    N("Lass", "LASS", 2, 5, "lr", ["A higher level POKéMON doesn't always win.",
        "After all, it may have a type disadvantage.",
        "I don't think there is a single POKéMON that is the toughest."], rx=1),
    N("PokefanF", "WOMAN_2", 9, 5, "down", ["Oh my, your pack looks so heavy!",
        "You should leave some POKéMON in the PC. It's free to use."]),
]

MAPS["MtSilver_PokemonCenter"] = [
    N("Granny", "OLD_WOMAN", 1, 5, "look", ["Trainers who seek power climb MT. SILVER despite its many dangers.",
        "With their trusted POKéMON, they must feel they can go anywhere."]),
]

MAPS["OlivineCity_PokemonCenter"] = [
    N("FishingGuru", "OLD_MAN_2", 9, 5, "lr", None, rx=1, kind="friend3",
      low=["You haven't tamed your POKéMON.", "If you aren't nice, it'll pout."],
      mid=["POKéMON get more friendly if you spend time with them."],
      high=["Wow! You and your POKéMON are really close!"]),
    N("Fisher", "FISHER", 2, 4, "down", ["The OLIVINE CAFE next door is packed with SAILORS.",
        "Those guys sure can eat. The sea builds a big appetite!"]),
    N("Teacher", "WOMAN_3", 13, 4, "down", ["There's a person in CIANWOOD CITY across the sea.",
        "I heard him bragging about his rare POKéMON."]),
]

MAPS["Route32_PokemonCenter"] = [
    N("FishingGuru", "FISHER", 2, 5, "down", ["Yo, kid. How are they biting?"], kind="gift", item="ITEM_OLD_ROD",
      ask=["This is a great fishing spot.", "You saw people fishing? How about you?", "Would you like one of my RODS?"],
      yes=["Heh, that's good to hear.", "Now you're an angler too!"],
      gave=["Fishing is great!", "If there's water, be it the sea or a stream, try out your ROD."],
      refused=["Oh. That's rather disappointing."],
      noroom=["Your BAG is full.", "Make some room and come see me again."]),
    N("CooltrainerF", "COOLTRAINER_F", 10, 5, "down", ["What should I make my POKéMON hold?",
        "Maybe an item that increases ATTACK power."]),
]

# ---------------------------------------------------------------- marts
MAPS["AzaleaTown_Mart"] = [
    N("CooltrainerM", "COOLTRAINER_M", 9, 5, "down", ["There's no GREAT BALL here, so POKé BALLS will have to do.",
        "But KURT makes special BALLS by hand. His house is right here in town."]),
    N("BugCatcher", "BUG_CATCHER", 10, 3, "lr", ["A GREAT BALL is better for catching POKéMON than a POKé BALL.",
        "But KURT's special BALLS can be even better, depending on the POKéMON."], rx=1),
]
MAPS["CherrygroveCity_Mart"] = [
    N("CooltrainerM", "COOLTRAINER_M", 9, 6, "lr", ["POKé BALLS are in stock! Now I can catch POKéMON!"], rx=1),
    N("Youngster", "YOUNGSTER", 6, 5, "down", ["When I was walking in the grass, a bug POKéMON poisoned my POKéMON!",
        "I just kept going, but then my POKéMON fainted.", "You should keep an ANTIDOTE with you."]),
]
MAPS["EcruteakCity_Mart"] = [
    N("SuperNerd", "SCIENTIST", 10, 3, "lr", ["My EEVEE evolved into an ESPEON. But my friend's EEVEE turned into an UMBREON. I wonder why?",
        "We both were raising our EEVEE in the same way."], rx=1),
    N("Granny", "OLD_WOMAN", 9, 5, "up", ["If you use REVIVE, a POKéMON that's fainted will wake right up."]),
]
MAPS["VioletCity_Mart"] = [
    N("Granny", "OLD_WOMAN", 9, 6, "lr", ["When you first catch a POKéMON, it may be weak. But it will eventually grow to be strong.",
        "It's important to treat POKéMON with love."], rx=1),
    N("CooltrainerM", "COOLTRAINER_M", 10, 3, "look", ["POKéMON can hold items like POTION and ANTIDOTE.",
        "But they don't appear to know how to use manmade items."]),
]
MAPS["OlivineCity_Mart"] = [
    N("CooltrainerF", "COOLTRAINER_F", 10, 3, "lr", ["Do you carry a RAFT?", "There's plenty of water to cross around here."], rx=1),
    N("Lass", "LASS", 9, 5, "down", ["My BUTTERFREE came from my boyfriend overseas.", "It carried some MAIL from him.",
        "Want to know what it says?", "Let's see... Nope! It's a secret!"]),
]

# ---------------------------------------------------------------- houses / gates
MAPS["CianwoodHouse2"] = [
    N("Lass", "LASS", 9, 6, "lr", ["I heard that you can only see it if you have a SILVER WING.",
        "It must have the same scent as the creature."], rx=1),
]
MAPS["CianwoodHouse3"] = [
    N("Mania", "ROCKER", 2, 3, "down", None, kind="raw", raw_paras={
        "Ask": ["I, I'm in shock!", "A guy about your age with piercing eyes and long hair came in.",
                "He scared me into giving him my prized POKéMON!", "I still have one left, but what if he comes back?",
                "You look strong. Could you look after my POKéMON for a while?"],
        "Thanks": ["Oh, thank you!", "Take good care of it, please!"],
        "Refuse": ["Oh, no... What'll I do if he comes back?"],
        "Back": ["Hi! How's my POKéMON?", "Hmm, it has come to like you.", "All right, you should keep it.",
                 "But promise to be good to it!"],
        "After": ["For POKéMON, happiness is being with a person who treats them well."]},
      raw="""
\tlock
\tfaceplayer
\tgoto_if_set FLAG_JOHTO_GOT_SHUCKLE, {s}_Got
\tmsgbox {t}_Ask, MSGBOX_YESNO
\tgoto_if_eq VAR_RESULT, NO, {s}_Refused
\tsetvar VAR_TEMP_1, SPECIES_SHUCKLE
\tsetvar VAR_TEMP_2, 15
\tcall JohtoGift_GiveMon
\tgoto_if_eq VAR_RESULT, FALSE, {s}_End
\tsetflag FLAG_JOHTO_GOT_SHUCKLE
\tmsgbox {t}_Thanks, MSGBOX_DEFAULT
\trelease
\tend

{s}_Got:
\tgoto_if_set FLAG_JOHTO_MANIA_DONE, {s}_Done
\tmsgbox {t}_Back, MSGBOX_DEFAULT
\tsetflag FLAG_JOHTO_MANIA_DONE
\trelease
\tend

{s}_Done:
\tmsgbox {t}_After, MSGBOX_DEFAULT
{s}_End:
\trelease
\tend

{s}_Refused:
\tmsgbox {t}_Refuse, MSGBOX_DEFAULT
\trelease
\tend
"""),
]
MAPS["EcruteakCity_House2"] = [
    N("ItemfinderGuy", "COOLTRAINER_M", 2, 3, "down",
      ["There are many items lying about that aren't obvious.",
       "Use the ITEMFINDER to check if there is an item on the ground near you.",
       "It doesn't show the exact spot, so you'll have to look yourself."],
      kind="gift", item="ITEM_ITEMFINDER",
      ask=["Ah. You're on an adventure with your POKéMON?", "Well, what's an adventure without treasure hunting?", "Am I right, or am I right?"],
      yes=["Good! You understand the true spirit of adventure.", "I like that! Take this with you."],
      gave=["There are many items lying about that aren't obvious.", "Use the ITEMFINDER to check if there is an item on the ground near you.",
            "It doesn't show the exact spot, so you'll have to look yourself."],
      refused=["To each his own."],
      noroom=["Your BAG is full.", "Make some room and come see me again."]),
]
MAPS["GoldenrodCity_House3"] = [
    N("Teacher", "WOMAN_3", 2, 4, "down", ["It's quite cute. If you treat your POKéMON nicely, they will love you in return.",
        "Oh? Let me see your lead POKéMON."], kind="friend7",
      levels=[["It doesn't seem to like you at all. It looks mean."],
              ["You should treat it better. It's not used to you."],
              ["It's friendly toward you."],
              ["It looks sort of happy."],
              ["I get the feeling that it really trusts you."],
              ["It looks really happy!"],
              ["It looks really happy! It must love you a lot."]]),
]
MAPS["OlivineCity_Cafe"] = [
    N("FishingGuru", "FISHER", 5, 5, "ud", ["OLIVINE CAFE's menu is chock full of hearty fare for beefy SAILORS!"], ry=1),
]
MAPS["Route28_House"] = [
    N("Fearow", "FEAROW", 8, 5, "down", ["FEAROW: Feero!"], kind="mon", species="SPECIES_FEAROW"),
]
MAPS["VioletCity_House2"] = [
    N("Pidgey", "PIDGEY", 5, 2, "lr", ["STRAWBERRY: Pijji!"], rx=1, kind="mon", species="SPECIES_PIDGEY"),
]
MAPS["Gate_IlexForest_Route34"] = [
    N("Lass", "LASS", 9, 5, "ud", ["Did you see the shrine honoring the protector?",
        "It watches over the FOREST from across time.", "I think that it must be a GRASS-type POKéMON."], ry=1),
]
MAPS["Gate_RuinsOfAlph_Route32"] = [
    N("Officer", "POLICEMAN", 5, 2, "down", ["RUINS OF ALPH", "A Look-and-Touch Tourist Site", "Try the sliding stone panels!"]),
    N("PokefanM", "FAT_MAN", 9, 2, "lr", ["You're studying the RUINS?", "I see a scientist in the making."], rx=1),
]
MAPS["Gate_RuinsOfAlph_Route36"] = [
    N("GateOfficer", "POLICEMAN", 6, 3, "down", ["Don't you wonder who'd make something like this? And why?"]),
    N("Gramps", "OLD_MAN_1", 9, 7, "wander", ["Did you see that strange tree in the road?",
        "That may explain why fewer people are visiting the RUINS OF ALPH."], rx=1, ry=1,
      kind="flag", cond=("set", "FLAG_JOHTO_SUDOWOODO_GONE"),
      alt=["That strange tree in the road is gone.", "Now more people will come to see the RUINS OF ALPH again."]),
]
MAPS["Gate_Route40_TrainerHill_Courtyard"] = [
    N("Rocker", "ROCKER", 6, 3, "look", ["Are you headed up to TRAINER HILL?", "The trainers up there are tough, so get your team in shape first."]),
    N("Twin", "LITTLE_GIRL", 9, 6, "ud", ["The levels of the POKéMON I want to use are all different.", "I have to go train them now!"], ry=1),
]
