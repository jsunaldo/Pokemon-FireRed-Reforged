IlexForest_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Legends_IlexForest_OnTransition
	.byte 0

IlexForest_EventScript_BugcatcherWayne::
	trainerbattle_single TRAINER_JR_WAYNE, IlexForest_Text_BugCatcherWayneSeen, IlexForest_Text_BugCatcherWayneBeaten
	msgbox IlexForest_Text_BugCatcherWayneAfter, MSGBOX_AUTOCLOSE
	end

IlexForest_Text_BugCatcherWayneSeen:
	.string "Don't sneak up on me like that!\p"
	.string "You frightened a POKéMON away!$"

IlexForest_Text_BugCatcherWayneBeaten:
	.string "I hadn't seen that POKéMON before...$"

IlexForest_Text_BugCatcherWayneAfter:
	.string "A POKéMON I've never seen before\n"
	.string "darted out of the trees here.\p"
	.string "I ought to search the other\n"
	.string "forests too.$"

IlexForest_EventScript_Sign::
	lock
	msgbox IlexForest_Text_Signpost MSGBOX_SIGN
	closemessage
	release
	end

IlexForest_Text_Signpost:
	.string "ILEX FOREST is so overgrown with\n"
	.string "trees that you can't see the sky.\p"
	.string "Please watch out for items that may\n"
	.string "have been dropped.$"
