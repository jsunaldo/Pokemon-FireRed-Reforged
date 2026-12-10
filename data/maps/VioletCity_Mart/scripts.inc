VioletCity_Mart_MapScripts::
	.byte 0

VioletCity_Mart_EventScript_Clerk::
	goto_if_questlog EventScript_ReleaseEnd
	lock
	faceplayer
	message Text_MayIHelpYou
	waitmessage
	pokemart VioletCity_Mart_Items
	msgbox Text_PleaseComeAgain
	release
	end

	.align 2
VioletCity_Mart_Items::
	.2byte ITEM_POKE_BALL
	.2byte ITEM_POTION
	.2byte ITEM_REPEL
	.2byte ITEM_ESCAPE_ROPE
	.2byte ITEM_ANTIDOTE
	.2byte ITEM_PARALYZE_HEAL
	.2byte ITEM_AWAKENING
	.2byte ITEM_ORANGE_MAIL
	.2byte ITEM_NONE
	release
	end

@ ---- v3-npc ambient NPCs (tools_hns/npc/specs) BEGIN ----
@ pcnpc BEGIN

VioletCity_Mart_EventScript_Granny::
	msgbox VioletCity_Mart_Text_Granny, MSGBOX_NPC
	end

VioletCity_Mart_Text_Granny:
	.string "When you first catch a POKéMON, it\n"
	.string "may be weak. But it will eventually\l"
	.string "grow to be strong.\p"
	.string "It's important to treat POKéMON with\n"
	.string "love.$"

VioletCity_Mart_EventScript_CooltrainerM::
	msgbox VioletCity_Mart_Text_CooltrainerM, MSGBOX_NPC
	end

VioletCity_Mart_Text_CooltrainerM:
	.string "POKéMON can hold items like POTION\n"
	.string "and ANTIDOTE.\p"
	.string "But they don't appear to know how to\n"
	.string "use manmade items.$"
@ pcnpc END
@ ---- v3-npc END ----
