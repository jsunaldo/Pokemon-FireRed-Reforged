SootopolisCity_House1_MapScripts::
	.byte 0

SootopolisCity_House1_EventScript_BrickBreakBlackBelt::
	lock
	faceplayer
	goto_if_set FLAG_HNPC_SOOTOPOLISCITY_HOUSE1_BRICKBREAKBLACKBELT, SootopolisCity_House1_EventScript_BrickBreakBlackBelt_Done
	msgbox SootopolisCity_House1_Text_BrickBreakBlackBeltIntro, MSGBOX_DEFAULT
	checkitemspace ITEM_TM31_BRICK_BREAK, 1
	goto_if_eq VAR_RESULT, FALSE, SootopolisCity_House1_EventScript_BrickBreakBlackBelt_NoRoom
	giveitem ITEM_TM31_BRICK_BREAK, 1
	setflag FLAG_HNPC_SOOTOPOLISCITY_HOUSE1_BRICKBREAKBLACKBELT
	release
	end

SootopolisCity_House1_EventScript_BrickBreakBlackBelt_Done::
	msgbox SootopolisCity_House1_Text_BrickBreakBlackBeltDone, MSGBOX_DEFAULT
	release
	end

SootopolisCity_House1_EventScript_BrickBreakBlackBelt_NoRoom::
	msgbox SootopolisCity_House1_Text_BrickBreakBlackBeltNoRoom, MSGBOX_DEFAULT
	release
	end

SootopolisCity_House1_Text_BrickBreakBlackBeltIntro:
	.string "For thirty years I've remained in\n"
	.string "SOOTOPOLIS honing my skills.\p"
	.string "I developed a shattering TM.\n"
	.string "I bequeath it to you!$"

SootopolisCity_House1_Text_BrickBreakBlackBeltDone:
	.string "TM31 contains BRICK BREAK! It's a\n"
	.string "move so horrible that I can't\l"
	.string "describe it.$"

SootopolisCity_House1_Text_BrickBreakBlackBeltNoRoom:
	.string "Oh, your BAG is full.\p"
	.string "Come back when you have room.$"
