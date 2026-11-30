GoldenrodCity_DepartmentStore_5F_MapScripts::
	map_script MAP_SCRIPT_ON_FRAME_TABLE, GoldenrodCity_DepartmentStore_5F_OnFrame
	.byte 0

GoldenrodCity_DepartmentStore_5F_OnFrame::
	map_script_2 VAR_JOHTO_ELEVATOR, 1, GoldenrodDeptElevator_EventScript_StepOut
	.2byte 0

GoldenrodCity_DepartmentStore_5F_EventScript_Elevator::
	setvar VAR_0x8004, 1
	setvar VAR_0x8005, 8
	goto GoldenrodDeptElevator_EventScript_Ride
	end

GoldenrodCity_DepartmentStore_5F_EventScript_Clerk::
	goto_if_questlog EventScript_ReleaseEnd
	lock
	faceplayer
	message Text_MayIHelpYou
	waitmessage
	pokemart GoldenrodCity_DepartmentStore_5F_Items
	msgbox Text_PleaseComeAgain
	release
	end

	.align 2
GoldenrodCity_DepartmentStore_5F_Items::
	.2byte ITEM_TM34
	.2byte ITEM_TM35
	.2byte ITEM_TM13
	.2byte ITEM_TM31
	.2byte ITEM_TM39
	.2byte ITEM_NONE
	release
	end

@ ---- v3-npc ambient NPCs (tools_hns/npc/specs) BEGIN ----
GoldenrodCity_DepartmentStore_5F_EventScript_PokefanM::
	msgbox GoldenrodCity_DepartmentStore_5F_Text_PokefanM, MSGBOX_NPC
	end

GoldenrodCity_DepartmentStore_5F_Text_PokefanM:
	.string "You can't rename a POKéMON you get\n"
	.string "in a trade.\p"
	.string "The name is a reflection of the\n"
	.string "original trainer's feelings for it.$"
@ ---- v3-npc END ----
