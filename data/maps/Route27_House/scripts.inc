Route27_House_MapScripts::
	.byte 0

@ ---- v3-npc ambient NPCs (tools_hns/npc/specs) BEGIN ----
Route27_House_EventScript_Woman::
	lock
	faceplayer
	goto_if_set FLAG_JNPC_ROUTE27_WOMAN, Route27_House_EventScript_Woman_Done
	msgbox Route27_House_Text_Woman_Intro, MSGBOX_DEFAULT
	checkitemspace ITEM_TM37_SANDSTORM, 1
	goto_if_eq VAR_RESULT, FALSE, Route27_House_EventScript_Woman_NoRoom
	giveitem ITEM_TM37_SANDSTORM, 1
	setflag FLAG_JNPC_ROUTE27_WOMAN
	release
	end

Route27_House_EventScript_Woman_NoRoom:
	msgbox Route27_House_Text_Woman_NoRoomText, MSGBOX_DEFAULT
	release
	end

Route27_House_EventScript_Woman_Done:
	msgbox Route27_House_Text_Woman_After, MSGBOX_DEFAULT
	release
	end

Route27_House_Text_Woman_Intro:
	.string "Ah, a trainer with POKéMON that\n"
	.string "trust you very much.\p"
	.string "It's nice to see a good trainer.\p"
	.string "Here. A gift for your journey.\p"
	.string "TM37 is SANDSTORM. It hurts\n"
	.string "both sides in battle, so it's\l"
	.string "for advanced trainers only.$"

Route27_House_Text_Woman_NoRoomText:
	.string "Oh, your BAG is full.\p"
	.string "Come back when you've made\n"
	.string "room and I'll give it to you.$"

Route27_House_Text_Woman_After:
	.string "Trust is the tie that binds\n"
	.string "POKéMON and trainers.\p"
	.string "Use that TM if you dare. Good\n"
	.string "luck!$"
@ ---- v3-npc END ----
