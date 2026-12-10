GoldenrodCity_DepartmentStore_1F_MapScripts::
	map_script MAP_SCRIPT_ON_FRAME_TABLE, GoldenrodCity_DepartmentStore_1F_OnFrame
	.byte 0

GoldenrodCity_DepartmentStore_1F_OnFrame::
	map_script_2 VAR_JOHTO_ELEVATOR, 1, GoldenrodDeptElevator_EventScript_StepOut
	.2byte 0

GoldenrodCity_DepartmentStore_1F_EventScript_Elevator::
	setvar VAR_0x8004, 5
	setvar VAR_0x8005, 4
	goto GoldenrodDeptElevator_EventScript_Ride
	end

@ ---- v3-npc ambient NPCs (tools_hns/npc/specs) BEGIN ----
GoldenrodCity_DepartmentStore_1F_EventScript_PokefanF::
	msgbox GoldenrodCity_DepartmentStore_1F_Text_PokefanF, MSGBOX_NPC
	end

GoldenrodCity_DepartmentStore_1F_Text_PokefanF:
	.string "I'm raring to shop again today!$"

GoldenrodCity_DepartmentStore_1F_EventScript_BugCatcher::
	msgbox GoldenrodCity_DepartmentStore_1F_Text_BugCatcher, MSGBOX_NPC
	end

GoldenrodCity_DepartmentStore_1F_Text_BugCatcher:
	.string "My dad is good at bargain hunting.\p"
	.string "He always buys stuff at lower\n"
	.string "prices.$"

GoldenrodCity_DepartmentStore_1F_EventScript_Gentleman::
	msgbox GoldenrodCity_DepartmentStore_1F_Text_Gentleman, MSGBOX_NPC
	end

GoldenrodCity_DepartmentStore_1F_Text_Gentleman:
	.string "The DEPT.STORE has a decent\n"
	.string "selection.\p"
	.string "But some items are only available\n"
	.string "as GAME CORNER prizes.$"
@ ---- v3-npc END ----

@ Floor directory sign (Crystal GoldenrodDeptStore1F), restored 2026-12-10
GoldenrodCity_DepartmentStore_1F_EventScript_Directory::
	msgbox GoldenrodCity_DepartmentStore_1F_Text_Directory, MSGBOX_SIGN
	end

GoldenrodCity_DepartmentStore_1F_Text_Directory:
	.string "1F SERVICE COUNTER\p2F TRAINER'S MARKET\p3F BATTLE COLLECTION\p4F MEDICINE BOX\p5F TM CORNER\p6F TRANQUIL SQUARE\pROOFTOP LOOKOUT$"
