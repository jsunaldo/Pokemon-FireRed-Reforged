Route110_TrickHouseEntrance_MapScripts::
	.byte 0

@ v3-hoenn-reach: the door sign (5,1), read from (5,2). The warp event on (5,2) never fires (plain tile, FR's IsWarpMetatileBehavior),
@ and Emerald's door script (Trick Master / puzzle level logic) was dropped, so the puzzle room was unreachable. One puzzle (Puzzle 1).
Route110_TrickHouseEntrance_EventScript_SignStub0::
	lockall
	msgbox Route110_TrickHouseEntrance_Text_EnterPuzzleRoom, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, YES, Route110_TrickHouseEntrance_EventScript_EnterPuzzleRoom
	releaseall
	end

Route110_TrickHouseEntrance_EventScript_EnterPuzzleRoom::
	closemessage
	playse SE_DOOR
	waitse
	warp MAP_ROUTE110_TRICK_HOUSE_PUZZLE1, 0
	waitstate
	releaseall
	end

Route110_TrickHouseEntrance_Text_EnterPuzzleRoom:
	.string "Do you want to enter the puzzle\n"
	.string "room?$"

