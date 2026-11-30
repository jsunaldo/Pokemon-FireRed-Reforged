OlivineCity_House3_MapScripts::
	.byte 0

@ ---- v3-npc ambient NPCs (tools_hns/npc/specs) BEGIN ----
OlivineCity_House3_EventScript_FishingGuru::
	lock
	faceplayer
	goto_if_set FLAG_JNPC_OLIVINEHOUSE3_FISHER, OlivineCity_House3_EventScript_FishingGuruHave
	checkitemspace ITEM_SHELL_BELL, 1
	goto_if_eq VAR_RESULT, FALSE, OlivineCity_House3_EventScript_FishingGuruNoRoom
	msgbox OlivineCity_House3_Text_Offer, MSGBOX_DEFAULT
	giveitem ITEM_SHELL_BELL, 1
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
	.string "I've walked this beach for 30\n"
	.string "years, and just yesterday I\l"
	.string "found this SHELL BELL in the sand.\p"
	.string "Its chime soothes POKéMON. A\n"
	.string "CHAMPION ought to have it. Take\l"
	.string "it!$"

OlivineCity_House3_Text_Gave:
	.string "Hold it, and your POKéMON will\n"
	.string "recover a little HP with each\l"
	.string "hit it lands.$"

OlivineCity_House3_Text_Have:
	.string "How are things?\n"
	.string "Did you land the big one?$"

OlivineCity_House3_Text_NoRoom:
	.string "Your PACK is full. Make some\n"
	.string "room and come see me again.$"
@ ---- v3-npc END ----
