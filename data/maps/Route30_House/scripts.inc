Route30_House_MapScripts::
	.byte 0

@ ---- v3-npc ambient NPCs (tools_hns/npc/specs) BEGIN ----
Route30_House_EventScript_BaldMan::
	lock
	faceplayer
	goto_if_set FLAG_JNPC_ROUTE30_BERRYMAN, Route30_House_EventScript_BaldMan_Done
	msgbox Route30_House_Text_BaldMan_Intro, MSGBOX_DEFAULT
	checkitemspace ITEM_CHERI_BERRY, 1
	goto_if_eq VAR_RESULT, FALSE, Route30_House_EventScript_BaldMan_NoRoom
	giveitem ITEM_CHERI_BERRY, 1
	setflag FLAG_JNPC_ROUTE30_BERRYMAN
	release
	end

Route30_House_EventScript_BaldMan_NoRoom:
	msgbox Route30_House_Text_BaldMan_NoRoomText, MSGBOX_DEFAULT
	release
	end

Route30_House_EventScript_BaldMan_Done:
	msgbox Route30_House_Text_BaldMan_After, MSGBOX_DEFAULT
	release
	end

Route30_House_Text_BaldMan_Intro:
	.string "When you follow that path up north,\n"
	.string "you will see MR. POKéMON's house.\p"
	.string "But before you go, allow me to\n"
	.string "tell you about BERRIES!\p"
	.string "POKéMON get healthier by eating\n"
	.string "BERRIES.\p"
	.string "They can even eat BERRIES\n"
	.string "they're holding in battle.\p"
	.string "Here. I'll share one with you!$"

Route30_House_Text_BaldMan_NoRoomText:
	.string "Oh, your BAG is full.\p"
	.string "Come back when you've made\n"
	.string "room and I'll give it to you.$"

Route30_House_Text_BaldMan_After:
	.string "Check trees for BERRIES.\n"
	.string "They grow back after a few hours.$"
@ ---- v3-npc END ----
