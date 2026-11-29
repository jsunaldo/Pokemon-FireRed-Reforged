GoldenrodCity_DepartmentStoreBasement_MapScripts::
	map_script MAP_SCRIPT_ON_FRAME_TABLE, GoldenrodCity_DepartmentStoreBasement_OnFrame
	.byte 0

GoldenrodCity_DepartmentStoreBasement_OnFrame::
	map_script_2 VAR_JOHTO_ELEVATOR, 1, GoldenrodDeptElevator_EventScript_StepOut
	.2byte 0

GoldenrodCity_DepartmentStoreBasement_EventScript_Elevator::
	setvar VAR_0x8004, 6
	setvar VAR_0x8005, 3
	goto GoldenrodDeptElevator_EventScript_Ride
	end

