Route110_TrickHouseEntrance_MapScripts::
	.byte 0

@ v3 Trick House (v3-trick-house): the door sign (5,1), read from (5,2) (the warp event on (5,2) never fires on a plain tile).
@ VAR_TRICK_HOUSE_LEVEL = puzzles completed.  Puzzle LEVEL+1 opens at Emerald Legacy's badge counts (Hoenn badges 3,4,5,6,7,8; the last one
@ needs the Hoenn League).  Emerald's hide-and-seek with the Trick Master is dropped: the prize is handed over in the End room.
Route110_TrickHouseEntrance_EventScript_Door::
	lockall
	goto_if_ge VAR_TRICK_HOUSE_LEVEL, 8, Route110_TrickHouseEntrance_EventScript_LeftOnJourney
	call Route110_TrickHouseEntrance_EventScript_CheckReady
	goto_if_eq VAR_RESULT, FALSE, Route110_TrickHouseEntrance_EventScript_NotReady
	msgbox Route110_TrickHouseEntrance_Text_GoInHoleBehindScroll, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, YES, Route110_TrickHouseEntrance_EventScript_EnterPuzzleRoom
	releaseall
	end

Route110_TrickHouseEntrance_EventScript_LeftOnJourney::
	msgbox Route110_TrickHouseEntrance_Text_LeavingOnJourneyNote, MSGBOX_DEFAULT
	releaseall
	end

Route110_TrickHouseEntrance_EventScript_NotReady::
	copyvar VAR_0x8004, VAR_0x8005
	buffernumberstring STR_VAR_1, VAR_0x8004
	goto_if_eq VAR_TRICK_HOUSE_LEVEL, 7, Route110_TrickHouseEntrance_EventScript_NotReadyLeague
	msgbox Route110_TrickHouseEntrance_Text_NotReadyBadges, MSGBOX_DEFAULT
	releaseall
	end

Route110_TrickHouseEntrance_EventScript_NotReadyLeague::
	msgbox Route110_TrickHouseEntrance_Text_NotReadyLeague, MSGBOX_DEFAULT
	releaseall
	end

@ VAR_RESULT = TRUE when the next puzzle may start; VAR_0x8005 = Hoenn badges it needs (for the note)
Route110_TrickHouseEntrance_EventScript_CheckReady::
	goto_if_eq VAR_TRICK_HOUSE_LEVEL, 7, Route110_TrickHouseEntrance_EventScript_CheckLeague
	switch VAR_TRICK_HOUSE_LEVEL
	case 0, Route110_TrickHouseEntrance_EventScript_Ready
	case 1, Route110_TrickHouseEntrance_EventScript_CheckBadges3
	case 2, Route110_TrickHouseEntrance_EventScript_CheckBadges4
	case 3, Route110_TrickHouseEntrance_EventScript_CheckBadges5
	case 4, Route110_TrickHouseEntrance_EventScript_CheckBadges6
	case 5, Route110_TrickHouseEntrance_EventScript_CheckBadges7
	case 6, Route110_TrickHouseEntrance_EventScript_CheckBadges8
	goto Route110_TrickHouseEntrance_EventScript_Ready

Route110_TrickHouseEntrance_EventScript_Ready::
	setvar VAR_RESULT, TRUE
	return

Route110_TrickHouseEntrance_EventScript_CheckLeague::
	goto_if_set FLAG_HOENN_LEAGUE_CLEARED, Route110_TrickHouseEntrance_EventScript_Ready
	setvar VAR_RESULT, FALSE
	return

Route110_TrickHouseEntrance_EventScript_CheckBadges3::
	setvar VAR_0x8005, 3
	specialvar VAR_RESULT, HoennBadgeCountSpecial
	goto_if_ge VAR_RESULT, 3, Route110_TrickHouseEntrance_EventScript_Ready
	setvar VAR_RESULT, FALSE
	return

Route110_TrickHouseEntrance_EventScript_CheckBadges4::
	setvar VAR_0x8005, 4
	specialvar VAR_RESULT, HoennBadgeCountSpecial
	goto_if_ge VAR_RESULT, 4, Route110_TrickHouseEntrance_EventScript_Ready
	setvar VAR_RESULT, FALSE
	return

Route110_TrickHouseEntrance_EventScript_CheckBadges5::
	setvar VAR_0x8005, 5
	specialvar VAR_RESULT, HoennBadgeCountSpecial
	goto_if_ge VAR_RESULT, 5, Route110_TrickHouseEntrance_EventScript_Ready
	setvar VAR_RESULT, FALSE
	return

Route110_TrickHouseEntrance_EventScript_CheckBadges6::
	setvar VAR_0x8005, 6
	specialvar VAR_RESULT, HoennBadgeCountSpecial
	goto_if_ge VAR_RESULT, 6, Route110_TrickHouseEntrance_EventScript_Ready
	setvar VAR_RESULT, FALSE
	return

Route110_TrickHouseEntrance_EventScript_CheckBadges7::
	setvar VAR_0x8005, 7
	specialvar VAR_RESULT, HoennBadgeCountSpecial
	goto_if_ge VAR_RESULT, 7, Route110_TrickHouseEntrance_EventScript_Ready
	setvar VAR_RESULT, FALSE
	return

Route110_TrickHouseEntrance_EventScript_CheckBadges8::
	setvar VAR_0x8005, 8
	specialvar VAR_RESULT, HoennBadgeCountSpecial
	goto_if_ge VAR_RESULT, 8, Route110_TrickHouseEntrance_EventScript_Ready
	setvar VAR_RESULT, FALSE
	return

Route110_TrickHouseEntrance_EventScript_EnterPuzzleRoom::
	closemessage
	playse SE_DOOR
	waitse
	goto_if_eq VAR_TRICK_HOUSE_LEVEL, 0, Route110_TrickHouseEntrance_EventScript_EnterPuzzleRoom1
	goto_if_eq VAR_TRICK_HOUSE_LEVEL, 1, Route110_TrickHouseEntrance_EventScript_EnterPuzzleRoom2
	goto_if_eq VAR_TRICK_HOUSE_LEVEL, 2, Route110_TrickHouseEntrance_EventScript_EnterPuzzleRoom3
	goto_if_eq VAR_TRICK_HOUSE_LEVEL, 3, Route110_TrickHouseEntrance_EventScript_EnterPuzzleRoom4
	goto_if_eq VAR_TRICK_HOUSE_LEVEL, 4, Route110_TrickHouseEntrance_EventScript_EnterPuzzleRoom5
	goto_if_eq VAR_TRICK_HOUSE_LEVEL, 5, Route110_TrickHouseEntrance_EventScript_EnterPuzzleRoom6
	goto_if_eq VAR_TRICK_HOUSE_LEVEL, 6, Route110_TrickHouseEntrance_EventScript_EnterPuzzleRoom7
	goto_if_eq VAR_TRICK_HOUSE_LEVEL, 7, Route110_TrickHouseEntrance_EventScript_EnterPuzzleRoom8
	releaseall
	end

Route110_TrickHouseEntrance_EventScript_EnterPuzzleRoom1::
	warp MAP_ROUTE110_TRICK_HOUSE_PUZZLE1, 0
	waitstate
	releaseall
	end

Route110_TrickHouseEntrance_EventScript_EnterPuzzleRoom2::
	warp MAP_ROUTE110_TRICK_HOUSE_PUZZLE2, 0
	waitstate
	releaseall
	end

Route110_TrickHouseEntrance_EventScript_EnterPuzzleRoom3::
	warp MAP_ROUTE110_TRICK_HOUSE_PUZZLE3, 0
	waitstate
	releaseall
	end

Route110_TrickHouseEntrance_EventScript_EnterPuzzleRoom4::
	warp MAP_ROUTE110_TRICK_HOUSE_PUZZLE4, 0
	waitstate
	releaseall
	end

Route110_TrickHouseEntrance_EventScript_EnterPuzzleRoom5::
	warp MAP_ROUTE110_TRICK_HOUSE_PUZZLE5, 0
	waitstate
	releaseall
	end

Route110_TrickHouseEntrance_EventScript_EnterPuzzleRoom6::
	warp MAP_ROUTE110_TRICK_HOUSE_PUZZLE6, 0
	waitstate
	releaseall
	end

Route110_TrickHouseEntrance_EventScript_EnterPuzzleRoom7::
	warp MAP_ROUTE110_TRICK_HOUSE_PUZZLE7, 0
	waitstate
	releaseall
	end

Route110_TrickHouseEntrance_EventScript_EnterPuzzleRoom8::
	warp MAP_ROUTE110_TRICK_HOUSE_PUZZLE8, 0
	waitstate
	releaseall
	end

Route110_TrickHouseEntrance_Text_GoInHoleBehindScroll:
	.string "There is a big hole behind the\n"
	.string "scroll!\p"
	.string "Want to go in?$"

Route110_TrickHouseEntrance_Text_LeavingOnJourneyNote:
	.string "There is a note affixed to the\n"
	.string "scroll...\p"
	.string "“I am leaving on a journey.\n"
	.string "Don't look for me. TRICK MASTER”$"

Route110_TrickHouseEntrance_Text_NotReadyBadges:
	.string "There is a note affixed to the\n"
	.string "scroll...\p"
	.string "“Mufufufu... I am still making the\n"
	.string "next trick. Come back with\l"
	.string "{STR_VAR_1} HOENN badges. TRICK\l"
	.string "MASTER”$"

Route110_TrickHouseEntrance_Text_NotReadyLeague:
	.string "There is a note affixed to the\n"
	.string "scroll...\p"
	.string "“Mufufufu... My final trick is not\n"
	.string "ready. Come back as the HOENN\l"
	.string "League's champion. TRICK MASTER”$"
