Route106_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Hoenn_OnTransition_HideTrainerStubs
	.byte 0

Route106_EventScript_Item4::
	finditem ITEM_PROTEIN
	end

Route106_EventScript_TrainerTipsSign::
	msgbox Route106_Text_TrainerTips, MSGBOX_SIGN
	end

Route106_Text_TrainerTips:
	.string "TRAINER TIPS\p"
	.string "Advice on catching POKéMON with a ROD:\n"
	.string "Slow down, and press the A Button if\l"
	.string "you get a bite!\p"
	.string "You'll only need to press it once to\n"
	.string "know if it got away.$"
