RustboroCity_Flat2_2F_MapScripts::
	.byte 0

RustboroCity_Flat2_2F_EventScript_OldMan::
	msgbox RustboroCity_Flat2_2F_Text_DevonWasTinyInOldDays, MSGBOX_NPC
	end

RustboroCity_Flat2_2F_EventScript_NinjaBoy::
	lock
	faceplayer
	goto_if_set FLAG_HNPC_RUSTBOROCITY_FLAT2_2F_NINJABOY, RustboroCity_Flat2_2F_EventScript_NinjaBoy_Done
	msgbox RustboroCity_Flat2_2F_Text_NinjaBoyIntro, MSGBOX_DEFAULT
	checkitemspace ITEM_PREMIER_BALL, 1
	goto_if_eq VAR_RESULT, FALSE, RustboroCity_Flat2_2F_EventScript_NinjaBoy_NoRoom
	giveitem ITEM_PREMIER_BALL, 1
	setflag FLAG_HNPC_RUSTBOROCITY_FLAT2_2F_NINJABOY
	release
	end

RustboroCity_Flat2_2F_EventScript_NinjaBoy_Done::
	msgbox RustboroCity_Flat2_2F_Text_NinjaBoyDone, MSGBOX_DEFAULT
	release
	end

RustboroCity_Flat2_2F_EventScript_NinjaBoy_NoRoom::
	msgbox RustboroCity_Flat2_2F_Text_NinjaBoyNoRoom, MSGBOX_DEFAULT
	release
	end

RustboroCity_Flat2_2F_Text_DevonWasTinyInOldDays:
	.string "Way back in the old days, DEVON was just\n"
	.string "a teeny, tiny company.$"

RustboroCity_Flat2_2F_Text_NinjaBoyIntro:
	.string "My daddy's working at the\n"
	.string "CORPORATION.\p"
	.string "My daddy made this! But I can't use\n"
	.string "it, so you can have it.$"

RustboroCity_Flat2_2F_Text_NinjaBoyDone:
	.string "My daddy made that PREMIER BALL!\n"
	.string "I hope you catch something great.$"

RustboroCity_Flat2_2F_Text_NinjaBoyNoRoom:
	.string "Oh, your BAG is full.\p"
	.string "Come back when you have room.$"
