OlivineCity_MapScripts::
	.byte 0

OlivineCity_EventScript_GymSign::
	msgbox OlivineCity_Text_GymSign, MSGBOX_SIGN
	end

OlivineCity_EventScript_LighthouseSign::
	msgbox OlivineCity_Text_LighthouseSign, MSGBOX_SIGN
	end

OlivineCity_EventScript_PortSign::
	msgbox OlivineCity_Text_PortSign, MSGBOX_SIGN
	end

OlivineCity_EventScript_Sign::
	msgbox OlivineCity_Text_Sign, MSGBOX_SIGN
	end

OlivineCity_EventScript_CafeSign::
	msgbox OlivineCity_Text_CafeSign, MSGBOX_SIGN
	end

OlivineCity_Text_GymSign:
	.string "OLIVINE CITY POKéMON GYM\n"
	.string "LEADER: JASMINE\p"
	.string "The Steel-Clad Defense Girl$"

OlivineCity_Text_LighthouseSign:
	.string "OLIVINE LIGHTHOUSE\n"
	.string "Also known as the GLITTER\l"
	.string "LIGHTHOUSE$"

OlivineCity_Text_PortSign:
	.string "OLIVINE PORT\n"
	.string "FAST SHIP PIER$"

OlivineCity_Text_Sign:
	.string "OLIVINE CITY\p"
	.string "The Port Closest to Foreign Lands$"

OlivineCity_Text_CafeSign:
	.string "OLIVINE CAFE\n"
	.string "WHERE STRONG SAILORS ENJOY\l"
	.string "HEARTY MEALS OF STRENGTH$"

@ ---- v3-npc ambient NPCs (tools_hns/npc/specs) BEGIN ----
OlivineCity_EventScript_Sailor2::
	msgbox OlivineCity_Text_Sailor2, MSGBOX_NPC
	end

OlivineCity_Text_Sailor2:
	.string "The LEAGUE has JASMINE pegged\n"
	.string "as the sixth strongest GYM LEADER!\p"
	.string "Hah! That's a load of crud.\p"
	.string "There's no way PRYCE could hurt\n"
	.string "JASMINE's STEEL-type POKéMON!\p"
	.string "She's something to be feared,\n"
	.string "that's for sure!$"

OlivineCity_EventScript_Sailor1::
	msgbox OlivineCity_Text_Sailor1, MSGBOX_NPC
	end

OlivineCity_Text_Sailor1:
	.string "Dark roads are dangerous at night.\p"
	.string "But in the pitch-black of night,\n"
	.string "the sea is even more treacherous!\p"
	.string "Without the beacon of the\n"
	.string "LIGHTHOUSE to guide it,\l"
	.string "no ship can sail.$"
@ ---- v3-npc END ----

@ HGSS singing sailor on the harbor boardwalk (Jason OK 2026-12-11)
OlivineCity_EventScript_SingingSailor::
	msgbox OlivineCity_Text_SingingSailor, MSGBOX_NPC
	end

OlivineCity_Text_SingingSailor:
	.string "You, young trainer!\n"
	.string "The sea is sweet!\p"
	.string "Sing with me!\p"
	.string "The sea is blue!\n"
	.string "The sea is salty!$"
