OlivineCity_Lighthouse_MapScripts::
	.byte 0

OlivineCity_Lighthouse_EventScript_Huey::
	trainerbattle_single TRAINER_JR_HUEY, OlivineLighthouse_Text_SailorHueySeen, OlivineLighthouse_Text_SailorHueyBeaten
	msgbox OlivineLighthouse_Text_SailorHueyAfter, MSGBOX_AUTOCLOSE
	end

OlivineCity_Lighthouse_EventScript_GentlemanAlfred::
	trainerbattle_single TRAINER_JR_ALFRED, OlivineLighthouse_Text_GentlemanAlfredSeen, OlivineLighthouse_Text_GentlemanAlfredBeaten
	msgbox OlivineLighthouse_Text_GentlemanAlfredAfter, MSGBOX_AUTOCLOSE
	end

OlivineCity_Lighthouse_EventScript_SailorTerrell::
	trainerbattle_single TRAINER_JR_TERRELL, OlivineLighthouse_Text_SailorTerrellSeen, OlivineLighthouse_Text_SailorTerrellBeaten
	msgbox OlivineLighthouse_Text_SailorTerrellAfter, MSGBOX_AUTOCLOSE
	end

OlivineCity_Lighthouse_EventScript_BirdKeeperTheo::
	trainerbattle_single TRAINER_JR_THEO, OlivineLighthouse_Text_BirdKeeperTheoSeen, OlivineLighthouse_Text_BirdKeeperTheoBeaten
	msgbox OlivineLighthouse_Text_BirdKeeperTheoAfter, MSGBOX_AUTOCLOSE
	end

OlivineCity_Lighthouse_EventScript_GentlemanPreston::
	trainerbattle_single TRAINER_JR_PRESTON, OlivineLighthouse_Text_GentlemanPrestonSeen, OlivineLighthouse_Text_GentlemanPrestonBeaten
	msgbox OlivineLighthouse_Text_GentlemanPrestonAfter, MSGBOX_AUTOCLOSE
	end

OlivineCity_Lighthouse_EventScript_SailorKent::
	trainerbattle_single TRAINER_JR_KENT, OlivineLighthouse_Text_SailorKentSeen, OlivineLighthouse_Text_SailorKentBeaten
	msgbox OlivineLighthouse_Text_SailorKentAfter, MSGBOX_AUTOCLOSE
	end

OlivineCity_Lighthouse_EventScript_LassConnie::
	trainerbattle_single TRAINER_JR_CONNIE, OlivineLighthouse_Text_LassConnieSeen, OlivineLighthouse_Text_LassConnieBeaten
	msgbox OlivineLighthouse_Text_LassConnieAfter, MSGBOX_AUTOCLOSE
	end

OlivineCity_Lighthouse_EventScript_BirdKeeperDenis::
	trainerbattle_single TRAINER_JR_DENIS, OlivineLighthouse_Text_BirdKeeperDenisSeen, OlivineLighthouse_Text_BirdKeeperDenisBeaten
	msgbox OlivineLighthouse_Text_BirdKeeperDenisAfter, MSGBOX_AUTOCLOSE
	end

OlivineCity_Lighthouse_EventScript_SailorErnest::
	trainerbattle_single TRAINER_JR_ERNEST, OlivineLighthouse_Text_SailorErnestSeen, OlivineLighthouse_Text_SailorErnestBeaten
	msgbox OlivineLighthouse_Text_SailorErnestAfter, MSGBOX_AUTOCLOSE
	end

OlivineLighthouse_Text_SailorHueySeen:
	.string "Men of the sea are always\n"
	.string "spoiling for a good fight!$"

OlivineLighthouse_Text_SailorHueyBeaten:
	.string "Urf!\n"
	.string "I lose!$"

OlivineLighthouse_Text_SailorHueyAfter:
	.string "What power! How would you like\n"
	.string "to sail the seas with me?$"

OlivineLighthouse_Text_GentlemanAlfredSeen:
	.string "Hm? This is no place\n"
	.string "for playing.$"

OlivineLighthouse_Text_GentlemanAlfredBeaten:
	.string "Ah! I can see that you're\n"
	.string "serious.$"

OlivineLighthouse_Text_GentlemanAlfredAfter:
	.string "This LIGHTHOUSE is a fine place\n"
	.string "to train.\p"
	.string "Keep climbing.$"

OlivineLighthouse_Text_SailorTerrellSeen:
	.string "Sailors are both kind and strong.\n"
	.string "How about you?$"

OlivineLighthouse_Text_SailorTerrellBeaten:
	.string "You are both kind and strong...$"

OlivineLighthouse_Text_SailorTerrellAfter:
	.string "Every time I return to OLIVINE,\n"
	.string "I visit the GYM.\p"
	.string "The GYM LEADER's POKéMON type\n"
	.string "changed without me noticing.$"

OlivineLighthouse_Text_BirdKeeperTheoSeen:
	.string "Why are you here? Are you just\n"
	.string "going to gawk? I suggest you leave!$"

OlivineLighthouse_Text_BirdKeeperTheoBeaten:
	.string "You really are serious about\n"
	.string "this climb...$"

OlivineLighthouse_Text_BirdKeeperTheoAfter:
	.string "How the heck do you go up?\p"
	.string "I want to reach the top, but I\n"
	.string "can't find the way...$"

OlivineLighthouse_Text_GentlemanPrestonSeen:
	.string "I travel the world to train my\n"
	.string "POKéMON. I wish to battle you.$"

OlivineLighthouse_Text_GentlemanPrestonBeaten:
	.string "...sigh... I must train some more...$"

OlivineLighthouse_Text_GentlemanPrestonAfter:
	.string "JASMINE used to use ROCK-type\n"
	.string "POKéMON like ONIX.$"

OlivineLighthouse_Text_SailorKentSeen:
	.string "JASMINE is the GYM LEADER here.\p"
	.string "Her STEEL POKéMON are tough.$"

OlivineLighthouse_Text_SailorKentBeaten:
	.string "Ugh, I lost!$"

OlivineLighthouse_Text_SailorKentAfter:
	.string "I've heard there's a good\n"
	.string "PHARMACY in CIANWOOD.$"

OlivineLighthouse_Text_LassConnieSeen:
	.string "JASMINE is this city's GYM LEADER.\p"
	.string "I want to challenge her someday.\p"
	.string "Nobody had better get in my way!$"

OlivineLighthouse_Text_LassConnieBeaten:
	.string "Aaack! My POKéMON!$"

OlivineLighthouse_Text_LassConnieAfter:
	.string "I'll train harder so I can face\n"
	.string "JASMINE at the GYM.$"

OlivineLighthouse_Text_BirdKeeperDenisSeen:
	.string "We're pretty high up here. My bird\n"
	.string "POKéMON are in prime form.$"

OlivineLighthouse_Text_BirdKeeperDenisBeaten:
	.string "Oops... They crashed...$"

OlivineLighthouse_Text_BirdKeeperDenisAfter:
	.string "My bird POKéMON can carry me\n"
	.string "anywhere in the sky.\p"
	.string "Well, since I'm a loser, I'll FLY\n"
	.string "across the sea.$"

OlivineLighthouse_Text_SailorErnestSeen:
	.string "I'm training to take on JASMINE.\p"
	.string "How about a practice battle?$"

OlivineLighthouse_Text_SailorErnestBeaten:
	.string "Whoa, whoa. You're overwhelming!$"

OlivineLighthouse_Text_SailorErnestAfter:
	.string "A GYM LEADER isn't just about being\n"
	.string "strong.\p"
	.string "A LEADER also needs to be\n"
	.string "compassionate.$"

@ ---- v3-npc ambient NPCs (tools_hns/npc/specs) BEGIN ----
OlivineCity_Lighthouse_EventScript_PokefanF::
	msgbox OlivineCity_Lighthouse_Text_PokefanF, MSGBOX_NPC
	end

OlivineCity_Lighthouse_Text_PokefanF:
	.string "In the past, POKéMON used to light\n"
	.string "the sea around OLIVINE at night.\p"
	.string "The LIGHTHOUSE was built in honor\n"
	.string "of those noble POKéMON.$"

OlivineCity_Lighthouse_EventScript_Sailor1F::
	msgbox OlivineCity_Lighthouse_Text_Sailor1F, MSGBOX_NPC
	end

OlivineCity_Lighthouse_Text_Sailor1F:
	.string "People train at this LIGHTHOUSE.\p"
	.string "It's not easy to climb with all\n"
	.string "the trainers waiting inside.$"
@ ---- v3-npc END ----
