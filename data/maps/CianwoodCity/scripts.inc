CianwoodCity_MapScripts::
	.byte 0

@ ---- v3-npc ambient NPCs (tools_hns/npc/specs) BEGIN ----
CianwoodCity_EventScript_PokefanM::
	msgbox CianwoodCity_Text_PokefanM, MSGBOX_NPC
	end

CianwoodCity_Text_PokefanM:
	.string "Boulders to the north of town can\n"
	.string "be broken.\p"
	.string "They may be hiding something.\p"
	.string "A PICKAXE would make short work\n"
	.string "of them.$"

CianwoodCity_EventScript_Youngster::
	msgbox CianwoodCity_Text_Youngster, MSGBOX_NPC
	end

CianwoodCity_Text_Youngster:
	.string "A FLY WHISTLE lets you zip back\n"
	.string "to any town you've already visited.$"

CianwoodCity_EventScript_Lass::
	msgbox CianwoodCity_Text_Lass, MSGBOX_NPC
	end

CianwoodCity_Text_Lass:
	.string "CHUCK, the GYM LEADER, spars with\n"
	.string "his fighting POKéMON.$"

CianwoodCity_EventScript_ChucksWife::
	lock
	faceplayer
	goto_if_set FLAG_BADGE_JOHTO_STORM, CianwoodCity_EventScript_ChucksWifeBeaten
	msgbox CianwoodCity_Text_ChucksWifeCrossedSea, MSGBOX_DEFAULT
	release
	end

CianwoodCity_EventScript_ChucksWifeBeaten::
	msgbox CianwoodCity_Text_ChucksWifeChubby, MSGBOX_DEFAULT
	release
	end

CianwoodCity_Text_ChucksWifeCrossedSea:
	.string "You crossed the sea to get here?\p"
	.string "That must have been hard.\p"
	.string "If you take on my husband, go\n"
	.string "easy on him. He bruises easily!$"

CianwoodCity_Text_ChucksWifeChubby:
	.string "My husband lost to you, so he needs\n"
	.string "to train harder.\p"
	.string "That's good, since he was getting\n"
	.string "a little chubby.$"
@ ---- v3-npc END ----

CianwoodCity_EventScript_CitySign::
	lock
	msgbox CianwoodCity_Text_Sign, MSGBOX_SIGN
	closemessage
	release
	end

CianwoodCity_Text_Sign:
	.string "CIANWOOD CITY\p"
	.string "A Port Surrounded by Rough Seas$"

CianwoodCity_EventScript_Pharmacy::
	lock
	msgbox CianwoodCity_Text_PharmacySign, MSGBOX_SIGN
	closemessage
	release
	end

CianwoodCity_Text_PharmacySign:
	.string "500 Years of Tradition\p"
	.string "CIANWOOD CITY PHARMACY\p"
	.string "We Await Your Medicinal Queries$"

CianwoodCity_EventScript_GymSign::
	lock
	msgbox CianwoodCity_Text_GymSign, MSGBOX_SIGN
	closemessage
	release
	end

CianwoodCity_Text_GymSign:
	.string "CIANWOOD CITY POKéMON GYM\p"
	.string "LEADER: CHUCK\p"
	.string "His Roaring Fists Do the Talking$"

CianwoodCity_EventScript_CaveSign::
	lock
	msgbox CianwoodCity_Text_Safari, MSGBOX_SIGN
	closemessage
	release
	end

CianwoodCity_Text_Safari:
	.string "CLIFF EDGE CAVE\n"
	.string "Road to the SAFARI ZONE.$"

@ HGSS teacher on the beach: islands hint (Jason OK 2026-12-11)
CianwoodCity_EventScript_Teacher::
	msgbox CianwoodCity_Text_Teacher, MSGBOX_NPC
	end

CianwoodCity_Text_Teacher:
	.string "There are several islands between\n"
	.string "here and OLIVINE.\p"
	.string "A mythical sea creature supposedly\n"
	.string "lives there.$"
