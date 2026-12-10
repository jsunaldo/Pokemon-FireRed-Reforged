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

@ ---- v3-npc ambient NPCs (tools_hns/npc/specs) BEGIN ----
GoldenrodCity_DepartmentStoreBasement_EventScript_BlackBelt2::
	msgbox GoldenrodCity_DepartmentStoreBasement_Text_BlackBelt2, MSGBOX_NPC
	end

GoldenrodCity_DepartmentStoreBasement_Text_BlackBelt2:
	.string "I lose my passion for work if\n"
	.string "someone's watching.\p"
	.string "Come on, kid, scoot!$"

GoldenrodCity_DepartmentStoreBasement_EventScript_BlackBelt1::
	msgbox GoldenrodCity_DepartmentStoreBasement_Text_BlackBelt1, MSGBOX_NPC
	end

GoldenrodCity_DepartmentStoreBasement_Text_BlackBelt1:
	.string "Hey, kid! You're holding us up!\p"
	.string "Our policy is to work behind the\n"
	.string "scenes where no one can see us!$"

GoldenrodCity_DepartmentStoreBasement_EventScript_BlackBelt3::
	msgbox GoldenrodCity_DepartmentStoreBasement_Text_BlackBelt3, MSGBOX_NPC
	end

GoldenrodCity_DepartmentStoreBasement_Text_BlackBelt3:
	.string "Oohah! Oohah!\p"
	.string "The stuff on the ground's junk.\n"
	.string "Take it if you want it!$"

@ emptysweep BEGIN

GoldenrodCity_DepartmentStoreBasement_EventScript_Machop::
	lock
	faceplayer
	waitse
	playmoncry SPECIES_MACHOP, CRY_MODE_NORMAL
	msgbox GoldenrodCity_DepartmentStoreBasement_Text_Machop, MSGBOX_DEFAULT
	waitmoncry
	release
	end

GoldenrodCity_DepartmentStoreBasement_Text_Machop:
	.string "MACHOP: Gugooh!$"
@ emptysweep END
@ ---- v3-npc END ----

