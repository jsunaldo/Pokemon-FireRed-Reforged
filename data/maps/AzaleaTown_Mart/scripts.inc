AzaleaTown_Mart_MapScripts::
	.byte 0

AzaleaTown_Mart_EventScript_Clerk::
	goto_if_questlog EventScript_ReleaseEnd
	lock
	faceplayer
	message Text_MayIHelpYou
	waitmessage
	pokemart AzaleaTown_Mart_Items
	msgbox Text_PleaseComeAgain
	release
	end

	.align 2
AzaleaTown_Mart_Items::
	.2byte ITEM_POKE_BALL
	.2byte ITEM_POTION
	.2byte ITEM_SUPER_POTION
	.2byte ITEM_SUPER_REPEL
	.2byte ITEM_ESCAPE_ROPE
	.2byte ITEM_ANTIDOTE
	.2byte ITEM_PARALYZE_HEAL
	.2byte ITEM_AWAKENING
	.2byte ITEM_CHARCOAL
	.2byte ITEM_NONE
	release
	end

@ ---- v3-npc ambient NPCs (tools_hns/npc/specs) BEGIN ----
@ pcnpc BEGIN

AzaleaTown_Mart_EventScript_CooltrainerM::
	msgbox AzaleaTown_Mart_Text_CooltrainerM, MSGBOX_NPC
	end

AzaleaTown_Mart_Text_CooltrainerM:
	.string "There's no GREAT BALL here, so POKé\n"
	.string "BALLS will have to do.\p"
	.string "But KURT makes special BALLS by\n"
	.string "hand. His house is right here in\l"
	.string "town.$"

AzaleaTown_Mart_EventScript_BugCatcher::
	msgbox AzaleaTown_Mart_Text_BugCatcher, MSGBOX_NPC
	end

AzaleaTown_Mart_Text_BugCatcher:
	.string "A GREAT BALL is better for catching\n"
	.string "POKéMON than a POKé BALL.\p"
	.string "But KURT's special BALLS can be even\n"
	.string "better, depending on the POKéMON.$"
@ pcnpc END
@ ---- v3-npc END ----
