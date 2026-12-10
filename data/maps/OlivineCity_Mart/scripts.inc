OlivineCity_Mart_MapScripts::
	.byte 0

OlivineCity_Mart_EventScript_Clerk::
	goto_if_questlog EventScript_ReleaseEnd
	lock
	faceplayer
	message Text_MayIHelpYou
	waitmessage
	pokemart OlivineCity_Mart_Items
	msgbox Text_PleaseComeAgain
	release
	end

	.align 2
OlivineCity_Mart_Items::
	.2byte ITEM_GREAT_BALL
	.2byte ITEM_SUPER_POTION
	.2byte ITEM_HYPER_POTION
	.2byte ITEM_FULL_HEAL
	.2byte ITEM_ANTIDOTE
	.2byte ITEM_PARALYZE_HEAL
	.2byte ITEM_AWAKENING
	.2byte ITEM_ICE_HEAL
	.2byte ITEM_SUPER_REPEL
	.2byte ITEM_ORANGE_MAIL
	.2byte ITEM_NONE
	release
	end

@ ---- v3-npc ambient NPCs (tools_hns/npc/specs) BEGIN ----
@ pcnpc BEGIN

OlivineCity_Mart_EventScript_CooltrainerF::
	msgbox OlivineCity_Mart_Text_CooltrainerF, MSGBOX_NPC
	end

OlivineCity_Mart_Text_CooltrainerF:
	.string "Do you carry a RAFT?\p"
	.string "There's plenty of water to cross\n"
	.string "around here.$"

OlivineCity_Mart_EventScript_Lass::
	msgbox OlivineCity_Mart_Text_Lass, MSGBOX_NPC
	end

OlivineCity_Mart_Text_Lass:
	.string "My BUTTERFREE came from my boyfriend\n"
	.string "overseas.\p"
	.string "It carried some MAIL from him.\p"
	.string "Want to know what it says?\p"
	.string "Let's see... Nope! It's a secret!$"
@ pcnpc END
@ ---- v3-npc END ----
