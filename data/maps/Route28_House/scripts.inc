Route28_House_MapScripts::
	.byte 0

@ ---- v3-npc ambient NPCs (tools_hns/npc/specs) BEGIN ----
Route28_House_EventScript_Celebrity::
	lock
	faceplayer
	goto_if_set FLAG_JNPC_ROUTE28_CELEBRITY, Route28_House_EventScript_Celebrity_Done
	msgbox Route28_House_Text_Celebrity_Intro, MSGBOX_DEFAULT
	checkitemspace ITEM_TM47_STEEL_WING, 1
	goto_if_eq VAR_RESULT, FALSE, Route28_House_EventScript_Celebrity_NoRoom
	giveitem ITEM_TM47_STEEL_WING, 1
	setflag FLAG_JNPC_ROUTE28_CELEBRITY
	release
	end

Route28_House_EventScript_Celebrity_NoRoom:
	msgbox Route28_House_Text_Celebrity_NoRoomText, MSGBOX_DEFAULT
	release
	end

Route28_House_EventScript_Celebrity_Done:
	msgbox Route28_House_Text_Celebrity_After, MSGBOX_DEFAULT
	release
	end

Route28_House_Text_Celebrity_Intro:
	.string "Oh, dear. You've found me.\p"
	.string "Please don't tell anyone about me.\p"
	.string "I'll give you this for keeping my\n"
	.string "secret. Please?$"

Route28_House_Text_Celebrity_NoRoomText:
	.string "Oh, your BAG is full.\p"
	.string "Come back when you've made\n"
	.string "room and I'll give it to you.$"

Route28_House_Text_Celebrity_After:
	.string "It's tough being a top celebrity.\p"
	.string "Everywhere I go, people chase me.\p"
	.string "I just want to be left alone.$"

@ pcnpc BEGIN

Route28_House_EventScript_Fearow::
	lock
	faceplayer
	waitse
	playmoncry SPECIES_FEAROW, CRY_MODE_NORMAL
	msgbox Route28_House_Text_Fearow, MSGBOX_DEFAULT
	waitmoncry
	release
	end

Route28_House_Text_Fearow:
	.string "FEAROW: Feero!$"
@ pcnpc END
@ ---- v3-npc END ----

