BlackthornCity_Mart_MapScripts::
	.byte 0

BlackthornMart_EventScript_BlackBelt::
	msgbox BlackthornMart_Text_BlackBelt, MSGBOX_NPC
	end

BlackthornMart_EventScript_CoolTrainerM::
	msgbox BlackthornMart_Text_CooltrainerM, MSGBOX_NPC
	end

BlackthornMart_Text_BlackBelt:
	.string "MAX REPEL keeps weak POKéMON away\n"
	.string "from you.\p"
	.string "It's the longest lasting of the\n"
	.string "REPEL sprays.$"

BlackthornMart_Text_CooltrainerM:
	.string "You can't buy MAX REVIVE, but it\n"
	.string "fully restores a fainted POKéMON.\p"
	.string "Beware--it won't restore PP, the\n"
	.string "POWER POINTS needed for moves.$"

BlackthornCity_Mart_EventScript_Clerk::
	goto_if_questlog EventScript_ReleaseEnd
	lock
	faceplayer
	message Text_MayIHelpYou
	waitmessage
	pokemart BlackthornCity_Mart_Items
	msgbox Text_PleaseComeAgain
	release
	end

	.align 2
BlackthornCity_Mart_Items::
	.2byte ITEM_ULTRA_BALL
	.2byte ITEM_HYPER_POTION
	.2byte ITEM_MAX_REPEL
	.2byte ITEM_FULL_HEAL
	.2byte ITEM_TM36
	.2byte ITEM_TM47
	.2byte ITEM_TM46
	.2byte ITEM_TM04
	.2byte ITEM_TM18
	.2byte ITEM_TM11
	.2byte ITEM_NONE
	release
	end
