AzaleaTown_House1_MapScripts::
	.byte 0

@ ---- v3-npc ambient NPCs (tools_hns/npc/specs) BEGIN ----
AzaleaTown_House1_EventScript_Boss::
	msgbox AzaleaTown_House1_Text_Boss, MSGBOX_NPC
	end

AzaleaTown_House1_Text_Boss:
	.string "The SLOWPOKE are back in town.\n"
	.string "Good to see them lazing about.\p"
	.string "Charcoal burns slow and steady,\n"
	.string "just like a SLOWPOKE naps.$"

AzaleaTown_House1_EventScript_Apprentice::
	lock
	faceplayer
	goto_if_set FLAG_JNPC_AZALEATOWN_HOUSE1_APPRENTICE, AzaleaTown_House1_EventScript_ApprenticeDone
	msgbox AzaleaTown_House1_Text_ApprenticeIntro, MSGBOX_DEFAULT
	checkitemspace ITEM_CHARCOAL, 1
	goto_if_eq VAR_RESULT, FALSE, AzaleaTown_House1_EventScript_ApprenticeNoRoom
	giveitem ITEM_CHARCOAL, 1
	setflag FLAG_JNPC_AZALEATOWN_HOUSE1_APPRENTICE
	msgbox AzaleaTown_House1_Text_ApprenticeAfter, MSGBOX_DEFAULT
	release
	end

AzaleaTown_House1_EventScript_ApprenticeDone::
	msgbox AzaleaTown_House1_Text_ApprenticeDone, MSGBOX_DEFAULT
	release
	end

AzaleaTown_House1_EventScript_ApprenticeNoRoom::
	msgbox AzaleaTown_House1_Text_ApprenticeNoRoom, MSGBOX_DEFAULT
	release
	end

AzaleaTown_House1_Text_ApprenticeIntro:
	.string "I'm the CHARCOAL MAKER's apprentice.\n"
	.string "Our kiln burns day and night.\p"
	.string "Here, take some CHARCOAL I made.$"

AzaleaTown_House1_Text_ApprenticeAfter:
	.string "FIRE-type POKéMON would be happy\n"
	.string "to hold that.$"

AzaleaTown_House1_Text_ApprenticeDone:
	.string "Is that CHARCOAL working out?\n"
	.string "A FIRE-type POKéMON should hold it.$"

AzaleaTown_House1_Text_ApprenticeNoRoom:
	.string "Your BAG is full.\n"
	.string "Make room and come back for it.$"
@ ---- v3-npc END ----
