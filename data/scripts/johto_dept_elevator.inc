GoldenrodDeptElevator_EventScript_Ride::
	lockall
	applymovement OBJ_EVENT_ID_PLAYER, GoldenrodDeptElevator_Movement_WalkIn
	waitmovement 0
	special DrawElevatorCurrentFloorWindow
	message GoldenrodDeptElevator_Text_WhichFloor
	waitmessage
	switch VAR_0x8004
	case 0, GoldenrodDeptElevator_EventScript_Cursor0
	case 1, GoldenrodDeptElevator_EventScript_Cursor1
	case 2, GoldenrodDeptElevator_EventScript_Cursor2
	case 3, GoldenrodDeptElevator_EventScript_Cursor3
	case 4, GoldenrodDeptElevator_EventScript_Cursor4
	case 5, GoldenrodDeptElevator_EventScript_Cursor5
	case 6, GoldenrodDeptElevator_EventScript_Cursor6
	end

GoldenrodDeptElevator_EventScript_Cursor0::
	multichoicedefault 0, 0, MULTICHOICE_GOLDENROD_ELEVATOR, 0, FALSE
	goto GoldenrodDeptElevator_EventScript_Choose
	end

GoldenrodDeptElevator_EventScript_Cursor1::
	multichoicedefault 0, 0, MULTICHOICE_GOLDENROD_ELEVATOR, 1, FALSE
	goto GoldenrodDeptElevator_EventScript_Choose
	end

GoldenrodDeptElevator_EventScript_Cursor2::
	multichoicedefault 0, 0, MULTICHOICE_GOLDENROD_ELEVATOR, 2, FALSE
	goto GoldenrodDeptElevator_EventScript_Choose
	end

GoldenrodDeptElevator_EventScript_Cursor3::
	multichoicedefault 0, 0, MULTICHOICE_GOLDENROD_ELEVATOR, 3, FALSE
	goto GoldenrodDeptElevator_EventScript_Choose
	end

GoldenrodDeptElevator_EventScript_Cursor4::
	multichoicedefault 0, 0, MULTICHOICE_GOLDENROD_ELEVATOR, 4, FALSE
	goto GoldenrodDeptElevator_EventScript_Choose
	end

GoldenrodDeptElevator_EventScript_Cursor5::
	multichoicedefault 0, 0, MULTICHOICE_GOLDENROD_ELEVATOR, 5, FALSE
	goto GoldenrodDeptElevator_EventScript_Choose
	end

GoldenrodDeptElevator_EventScript_Cursor6::
	multichoicedefault 0, 0, MULTICHOICE_GOLDENROD_ELEVATOR, 6, FALSE
	goto GoldenrodDeptElevator_EventScript_Choose
	end

GoldenrodDeptElevator_EventScript_Choose::
	switch VAR_RESULT
	case 0, GoldenrodDeptElevator_EventScript_To0
	case 1, GoldenrodDeptElevator_EventScript_To1
	case 2, GoldenrodDeptElevator_EventScript_To2
	case 3, GoldenrodDeptElevator_EventScript_To3
	case 4, GoldenrodDeptElevator_EventScript_To4
	case 5, GoldenrodDeptElevator_EventScript_To5
	case 6, GoldenrodDeptElevator_EventScript_To6
	case 7, GoldenrodDeptElevator_EventScript_Cancel
	case SCR_MENU_CANCEL, GoldenrodDeptElevator_EventScript_Cancel
	goto GoldenrodDeptElevator_EventScript_Cancel
	end

GoldenrodDeptElevator_EventScript_To0::
	copyvar VAR_0x8006, VAR_0x8005
	special CloseElevatorCurrentFloorWindow
	closemessage
	playse SE_ELEVATOR
	fadescreen FADE_TO_BLACK
	waitse
	setvar VAR_JOHTO_ELEVATOR, 1
	warp MAP_GOLDENROD_CITY_DEPARTMENT_STORE_6F, 255, 9, 3
	waitstate
	end

GoldenrodDeptElevator_EventScript_To1::
	copyvar VAR_0x8006, VAR_0x8005
	special CloseElevatorCurrentFloorWindow
	closemessage
	playse SE_ELEVATOR
	fadescreen FADE_TO_BLACK
	waitse
	setvar VAR_JOHTO_ELEVATOR, 1
	warp MAP_GOLDENROD_CITY_DEPARTMENT_STORE_5F, 255, 9, 3
	waitstate
	end

GoldenrodDeptElevator_EventScript_To2::
	copyvar VAR_0x8006, VAR_0x8005
	special CloseElevatorCurrentFloorWindow
	closemessage
	playse SE_ELEVATOR
	fadescreen FADE_TO_BLACK
	waitse
	setvar VAR_JOHTO_ELEVATOR, 1
	warp MAP_GOLDENROD_CITY_DEPARTMENT_STORE_4F, 255, 9, 3
	waitstate
	end

GoldenrodDeptElevator_EventScript_To3::
	copyvar VAR_0x8006, VAR_0x8005
	special CloseElevatorCurrentFloorWindow
	closemessage
	playse SE_ELEVATOR
	fadescreen FADE_TO_BLACK
	waitse
	setvar VAR_JOHTO_ELEVATOR, 1
	warp MAP_GOLDENROD_CITY_DEPARTMENT_STORE_3F, 255, 9, 3
	waitstate
	end

GoldenrodDeptElevator_EventScript_To4::
	copyvar VAR_0x8006, VAR_0x8005
	special CloseElevatorCurrentFloorWindow
	closemessage
	playse SE_ELEVATOR
	fadescreen FADE_TO_BLACK
	waitse
	setvar VAR_JOHTO_ELEVATOR, 1
	warp MAP_GOLDENROD_CITY_DEPARTMENT_STORE_2F, 255, 9, 3
	waitstate
	end

GoldenrodDeptElevator_EventScript_To5::
	copyvar VAR_0x8006, VAR_0x8005
	special CloseElevatorCurrentFloorWindow
	closemessage
	playse SE_ELEVATOR
	fadescreen FADE_TO_BLACK
	waitse
	setvar VAR_JOHTO_ELEVATOR, 1
	warp MAP_GOLDENROD_CITY_DEPARTMENT_STORE_1F, 255, 9, 3
	waitstate
	end

GoldenrodDeptElevator_EventScript_To6::
	copyvar VAR_0x8006, VAR_0x8005
	special CloseElevatorCurrentFloorWindow
	closemessage
	playse SE_ELEVATOR
	fadescreen FADE_TO_BLACK
	waitse
	setvar VAR_JOHTO_ELEVATOR, 1
	warp MAP_GOLDENROD_CITY_DEPARTMENT_STORE_BASEMENT, 255, 10, 5
	waitstate
	end

GoldenrodDeptElevator_EventScript_Cancel::
	special CloseElevatorCurrentFloorWindow
	closemessage
	applymovement OBJ_EVENT_ID_PLAYER, GoldenrodDeptElevator_Movement_WalkOut
	waitmovement 0
	releaseall
	end

GoldenrodDeptElevator_EventScript_StepOut::
	lockall
	applymovement OBJ_EVENT_ID_PLAYER, GoldenrodDeptElevator_Movement_WalkOut3
	waitmovement 0
	setvar VAR_JOHTO_ELEVATOR, 0
	releaseall
	end

	.align 2
GoldenrodDeptElevator_Movement_WalkIn:
	walk_up
	walk_up
	step_end

GoldenrodDeptElevator_Movement_WalkOut:
	walk_down
	walk_down
	step_end

GoldenrodDeptElevator_Movement_WalkOut3:
	walk_down
	walk_down
	walk_down
	step_end

GoldenrodDeptElevator_Text_WhichFloor:
	.string "Which floor?$"

JohtoCore_Text_NoRoomForTM:
	.string "Your BAG is full.\n"
	.string "Make room, then talk to me again\l"
	.string "and I'll give you the TM.$"
