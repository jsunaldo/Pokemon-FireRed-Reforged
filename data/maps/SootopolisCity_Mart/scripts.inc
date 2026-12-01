SootopolisCity_Mart_MapScripts::
	.byte 0

SootopolisCity_Mart_EventScript_Clerk0::
	goto_if_questlog EventScript_ReleaseEnd
	lock
	faceplayer
	message Text_MayIHelpYou
	waitmessage
	pokemart SootopolisCity_Mart_Mart_Items0
	msgbox Text_PleaseComeAgain
	release
	end

	.align 2
SootopolisCity_Mart_Mart_Items0::
	.2byte ITEM_ULTRA_BALL
	.2byte ITEM_HYPER_POTION
	.2byte ITEM_MAX_POTION
	.2byte ITEM_FULL_HEAL
	.2byte ITEM_REVIVE
	.2byte ITEM_MAX_REPEL
	.2byte ITEM_TM47_STEEL_WING
	.2byte ITEM_TM28_DIG
	.2byte ITEM_TM46_THIEF
	.2byte ITEM_TM09_BULLET_SEED
	.2byte ITEM_MYSTIC_WATER
	.2byte ITEM_NONE
	release
	end

SootopolisCity_Mart_EventScript_FatMan::
	msgbox SootopolisCity_Mart_Text_FatMan, MSGBOX_NPC
	end

SootopolisCity_Mart_EventScript_Gentleman::
	msgbox SootopolisCity_Mart_Text_Gentleman, MSGBOX_NPC
	end

SootopolisCity_Mart_Text_FatMan:
	.string "PP UP is great!\p"
	.string "It raises the POWER POINTS, the PP,\n"
	.string "of a POKéMON move.$"

SootopolisCity_Mart_Text_Gentleman:
	.string "Do you know FULL RESTORE?\p"
	.string "Full restoration of HP!\n"
	.string "Eradication of all status problems!\p"
	.string "It's truly an item of your dreams!$"
