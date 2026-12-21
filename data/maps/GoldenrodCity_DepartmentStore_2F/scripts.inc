GoldenrodCity_DepartmentStore_2F_MapScripts::
	map_script MAP_SCRIPT_ON_FRAME_TABLE, GoldenrodCity_DepartmentStore_2F_OnFrame
	.byte 0

GoldenrodCity_DepartmentStore_2F_OnFrame::
	map_script_2 VAR_JOHTO_ELEVATOR, 1, GoldenrodDeptElevator_EventScript_StepOut
	.2byte 0

GoldenrodCity_DepartmentStore_2F_EventScript_Elevator::
	setvar VAR_0x8004, 4
	setvar VAR_0x8005, 5
	goto GoldenrodDeptElevator_EventScript_Ride
	end

GoldenrodCity_DepartmentStore_2F_EventScript_Clerk::
	goto_if_questlog EventScript_ReleaseEnd
	lock
	faceplayer
	message Text_MayIHelpYou
	waitmessage
	pokemart GoldenrodCity_DepartmentStore_2F_Items
	msgbox Text_PleaseComeAgain
	release
	end

	.align 2
GoldenrodCity_DepartmentStore_2F_Items::
	.2byte ITEM_POTION
	.2byte ITEM_SUPER_POTION
	.2byte ITEM_ANTIDOTE
	.2byte ITEM_PARALYZE_HEAL
	.2byte ITEM_AWAKENING
	.2byte ITEM_BURN_HEAL
	.2byte ITEM_ICE_HEAL
	.2byte ITEM_POKE_BALL
	.2byte ITEM_GREAT_BALL
	.2byte ITEM_ESCAPE_ROPE
	.2byte ITEM_REPEL
	.2byte ITEM_SUPER_REPEL
	.2byte ITEM_REVIVE
	.2byte ITEM_FULL_HEAL
	.2byte ITEM_POKE_DOLL
	.2byte ITEM_ORANGE_MAIL
	.2byte ITEM_NONE
	release
	end

@ ---- v3-npc ambient NPCs (tools_hns/npc/specs) BEGIN ----
GoldenrodCity_DepartmentStore_2F_EventScript_Gent::
	msgbox GoldenrodCity_DepartmentStore_2F_Text_Gent, MSGBOX_NPC
	end

GoldenrodCity_DepartmentStore_2F_Text_Gent:
	.string "This DEPT.STORE makes me realize\n"
	.string "that GOLDENROD is a big city.\p"
	.string "The selection here is unmatched\n"
	.string "anywhere else.$"

GoldenrodCity_DepartmentStore_2F_EventScript_CooltrainerF::
	msgbox GoldenrodCity_DepartmentStore_2F_Text_CooltrainerF, MSGBOX_NPC
	end

GoldenrodCity_DepartmentStore_2F_Text_CooltrainerF:
	.string "I've been saving coins at the GAME\n"
	.string "CORNER for a PORYGON.\p"
	.string "It's going to be my new partner.$"
@ ---- v3-npc END ----

@ ---- sceneA: restored Goldenrod Dept Store 2F NPC + sign ----
GoldenrodCity_DepartmentStore_2F_EventScript_Youngster::
	msgbox GoldenrodCity_DepartmentStore_2F_Text_Youngster, MSGBOX_NPC
	end

GoldenrodCity_DepartmentStore_2F_Text_Youngster:
	.string "I can never decide what to buy.\p"
	.string "So I walk around every floor\n"
	.string "until closing time.$"

GoldenrodCity_DepartmentStore_2F_EventScript_Sign::
	msgbox GoldenrodCity_DepartmentStore_2F_Text_Sign, MSGBOX_SIGN
	end

GoldenrodCity_DepartmentStore_2F_Text_Sign:
	.string "Your Travel Companion\p"
	.string "2F TRAINER'S MARKET$"
