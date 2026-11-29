GoldenrodCity_DepartmentStore_6F_MapScripts::
	map_script MAP_SCRIPT_ON_FRAME_TABLE, GoldenrodCity_DepartmentStore_6F_OnFrame
	.byte 0

GoldenrodCity_DepartmentStore_6F_OnFrame::
	map_script_2 VAR_JOHTO_ELEVATOR, 1, GoldenrodDeptElevator_EventScript_StepOut
	.2byte 0

GoldenrodCity_DepartmentStore_6F_EventScript_Elevator::
	setvar VAR_0x8004, 0
	setvar VAR_0x8005, 9
	goto GoldenrodDeptElevator_EventScript_Ride
	end

