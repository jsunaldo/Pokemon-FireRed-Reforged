OlivineCity_House3_MapScripts::
	.byte 0

@ ---- v3-npc ambient NPCs (tools_hns/npc/specs) BEGIN ----
OlivineCity_House3_EventScript_FishingGuru::
	lock
	faceplayer
	checkitem ITEM_GOOD_ROD
	goto_if_eq VAR_RESULT, TRUE, OlivineCity_House3_EventScript_FishingGuruHave
	goto_if_set FLAG_JNPC_OLIVINEHOUSE3_FISHER, OlivineCity_House3_EventScript_FishingGuruHave
	checkitemspace ITEM_GOOD_ROD, 1
	goto_if_eq VAR_RESULT, FALSE, OlivineCity_House3_EventScript_FishingGuruNoRoom
	msgbox OlivineCity_House3_Text_Offer, MSGBOX_DEFAULT
	giveitem ITEM_GOOD_ROD, 1
	setflag FLAG_JNPC_OLIVINEHOUSE3_FISHER
	msgbox OlivineCity_House3_Text_Gave, MSGBOX_DEFAULT
	release
	end

OlivineCity_House3_EventScript_FishingGuruHave::
	msgbox OlivineCity_House3_Text_Have, MSGBOX_DEFAULT
	release
	end

OlivineCity_House3_EventScript_FishingGuruNoRoom::
	msgbox OlivineCity_House3_Text_NoRoom, MSGBOX_DEFAULT
	release
	end

OlivineCity_House3_Text_Offer:
	.string "OLIVINE is on the sea!\p"
	.string "And if it's on the sea, there\n"
	.string "are bound to be fish!\p"
	.string "I've fished here for 30 years.\n"
	.string "A CHAMPION ought to know the\l"
	.string "sea's bounty. Take this ROD!$"

OlivineCity_House3_Text_Gave:
	.string "Fish aren't only found in the\n"
	.string "sea, they're wherever there's\l"
	.string "water.$"

OlivineCity_House3_Text_Have:
	.string "How are things?\n"
	.string "Did you land the big one?$"

OlivineCity_House3_Text_NoRoom:
	.string "Your PACK is full. Make some\n"
	.string "room and come see me again.$"
@ ---- v3-npc END ----
