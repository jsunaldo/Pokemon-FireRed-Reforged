GoldenrodCity_DepartmentStore_3F_MapScripts::
	map_script MAP_SCRIPT_ON_FRAME_TABLE, GoldenrodCity_DepartmentStore_3F_OnFrame
	.byte 0

GoldenrodCity_DepartmentStore_3F_OnFrame::
	map_script_2 VAR_JOHTO_ELEVATOR, 1, GoldenrodDeptElevator_EventScript_StepOut
	.2byte 0

GoldenrodCity_DepartmentStore_3F_EventScript_Elevator::
	setvar VAR_0x8004, 3
	setvar VAR_0x8005, 6
	goto GoldenrodDeptElevator_EventScript_Ride
	end

GoldenrodCity_DepartmentStore_3F_EventScript_Clerk::
	goto_if_questlog EventScript_ReleaseEnd
	lock
	faceplayer
	message Text_MayIHelpYou
	waitmessage
	pokemart GoldenrodCity_DepartmentStore_3F_Items
	msgbox Text_PleaseComeAgain
	release
	end

	.align 2
GoldenrodCity_DepartmentStore_3F_Items::
	.2byte ITEM_X_SPEED
	.2byte ITEM_X_SPECIAL
	.2byte ITEM_X_DEFEND
	.2byte ITEM_X_ATTACK
	.2byte ITEM_DIRE_HIT
	.2byte ITEM_GUARD_SPEC
	.2byte ITEM_X_ACCURACY
	.2byte ITEM_NONE
	release
	end

@ ---- v3-npc ambient NPCs (tools_hns/npc/specs) BEGIN ----
GoldenrodCity_DepartmentStore_3F_EventScript_Nerd::
	msgbox GoldenrodCity_DepartmentStore_3F_Text_Nerd, MSGBOX_NPC
	end

GoldenrodCity_DepartmentStore_3F_Text_Nerd:
	.string "I, I, I'm really impatient!\p"
	.string "I use X SPEED in battle to speed up\n"
	.string "my POKéMON.$"

GoldenrodCity_DepartmentStore_3F_EventScript_Rocker::
	msgbox GoldenrodCity_DepartmentStore_3F_Text_Rocker, MSGBOX_NPC
	end

GoldenrodCity_DepartmentStore_3F_Text_Rocker:
	.string "Hey! When you battle, do you use\n"
	.string "X SPECIAL?\p"
	.string "It's awesome. It really jacks up\n"
	.string "SPECIAL ATTACK!$"
@ ---- v3-npc END ----

@ Floor directory sign (Crystal GoldenrodDeptStore3F), restored 2026-12-10
GoldenrodCity_DepartmentStore_3F_EventScript_Directory::
	msgbox GoldenrodCity_DepartmentStore_3F_Text_Directory, MSGBOX_SIGN
	end

GoldenrodCity_DepartmentStore_3F_Text_Directory:
	.string "For Victory Seekers\p3F BATTLE COLLECTION$"
