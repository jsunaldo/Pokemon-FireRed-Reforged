GoldenrodCity_DepartmentStore_4F_MapScripts::
	map_script MAP_SCRIPT_ON_FRAME_TABLE, GoldenrodCity_DepartmentStore_4F_OnFrame
	.byte 0

GoldenrodCity_DepartmentStore_4F_OnFrame::
	map_script_2 VAR_JOHTO_ELEVATOR, 1, GoldenrodDeptElevator_EventScript_StepOut
	.2byte 0

GoldenrodCity_DepartmentStore_4F_EventScript_Elevator::
	setvar VAR_0x8004, 2
	setvar VAR_0x8005, 7
	goto GoldenrodDeptElevator_EventScript_Ride
	end

GoldenrodCity_DepartmentStore_4F_EventScript_Clerk::
	goto_if_questlog EventScript_ReleaseEnd
	lock
	faceplayer
	message Text_MayIHelpYou
	waitmessage
	pokemart GoldenrodCity_DepartmentStore_4F_Items
	msgbox Text_PleaseComeAgain
	release
	end

	.align 2
GoldenrodCity_DepartmentStore_4F_Items::
	.2byte ITEM_PROTEIN
	.2byte ITEM_IRON
	.2byte ITEM_CARBOS
	.2byte ITEM_CALCIUM
	.2byte ITEM_HP_UP
	.2byte ITEM_NONE
	release
	end

@ ---- v3-npc ambient NPCs (tools_hns/npc/specs) BEGIN ----
GoldenrodCity_DepartmentStore_4F_EventScript_BugCatcher::
	msgbox GoldenrodCity_DepartmentStore_4F_Text_BugCatcher, MSGBOX_NPC
	end

GoldenrodCity_DepartmentStore_4F_Text_BugCatcher:
	.string "IRON adds to your POKéMON's\n"
	.string "DEFENSE.$"

GoldenrodCity_DepartmentStore_4F_EventScript_Cooltrainer::
	msgbox GoldenrodCity_DepartmentStore_4F_Text_Cooltrainer, MSGBOX_NPC
	end

GoldenrodCity_DepartmentStore_4F_Text_Cooltrainer:
	.string "Hey. I love strong POKéMON.\p"
	.string "I feed them PROTEIN to crank up\n"
	.string "their ATTACK.$"
@ ---- v3-npc END ----

@ ---- sceneA: restored Goldenrod Dept Store 4F sign ----
GoldenrodCity_DepartmentStore_4F_EventScript_Sign::
	msgbox GoldenrodCity_DepartmentStore_4F_Text_Sign, MSGBOX_SIGN
	end

GoldenrodCity_DepartmentStore_4F_Text_Sign:
	.string "Let Us Pump Up Your POKéMON!\p"
	.string "4F MEDICINE BOX$"
