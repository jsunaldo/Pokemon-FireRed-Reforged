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

@ ---- v3-npc ambient NPCs (tools_hns/npc/specs) BEGIN ----
GoldenrodCity_DepartmentStore_6F_EventScript_Nerd::
	msgbox GoldenrodCity_DepartmentStore_6F_Text_Nerd, MSGBOX_NPC
	end

GoldenrodCity_DepartmentStore_6F_Text_Nerd:
	.string "If you're tired, try the vending\n"
	.string "machine's drinks.\p"
	.string "Your POKéMON will love them too.$"
@ ---- v3-npc END ----

@ ---- sceneA: restored Goldenrod Dept Store 6F NPC + sign ----
GoldenrodCity_DepartmentStore_6F_EventScript_Lass::
	msgbox GoldenrodCity_DepartmentStore_6F_Text_Lass, MSGBOX_NPC
	end

GoldenrodCity_DepartmentStore_6F_Text_Lass:
	.string "Do you listen to LUCKY CHANNEL?\p"
	.string "They say if you want to win,\n"
	.string "you should trade POKéMON with\l"
	.string "as many people as possible to\l"
	.string "get different ID numbers.$"

GoldenrodCity_DepartmentStore_6F_EventScript_Sign::
	msgbox GoldenrodCity_DepartmentStore_6F_Text_Sign, MSGBOX_SIGN
	end

GoldenrodCity_DepartmentStore_6F_Text_Sign:
	.string "Take a Break from Shopping!\p"
	.string "6F TRANQUIL SQUARE$"
