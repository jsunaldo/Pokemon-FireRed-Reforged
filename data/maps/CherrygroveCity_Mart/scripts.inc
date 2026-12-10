CherrygroveCity_Mart_MapScripts::
	.byte 0

CherrygroveCity_Mart_EventScript_Clerk::
	goto_if_questlog EventScript_ReleaseEnd
	lock
	faceplayer
	message Text_MayIHelpYou
	waitmessage
	pokemart CherrygroveCity_Mart_Items
	msgbox Text_PleaseComeAgain
	release
	end

	.align 2
CherrygroveCity_Mart_Items::
	.2byte ITEM_POKE_BALL
	.2byte ITEM_POTION
	.2byte ITEM_ANTIDOTE
	.2byte ITEM_PARALYZE_HEAL
	.2byte ITEM_AWAKENING
	.2byte ITEM_NONE
	release
	end

@ ---- v3-npc ambient NPCs (tools_hns/npc/specs) BEGIN ----
@ pcnpc BEGIN

CherrygroveCity_Mart_EventScript_CooltrainerM::
	msgbox CherrygroveCity_Mart_Text_CooltrainerM, MSGBOX_NPC
	end

CherrygroveCity_Mart_Text_CooltrainerM:
	.string "POKé BALLS are in stock! Now I can\n"
	.string "catch POKéMON!$"

CherrygroveCity_Mart_EventScript_Youngster::
	msgbox CherrygroveCity_Mart_Text_Youngster, MSGBOX_NPC
	end

CherrygroveCity_Mart_Text_Youngster:
	.string "When I was walking in the grass, a\n"
	.string "bug POKéMON poisoned my POKéMON!\p"
	.string "I just kept going, but then my\n"
	.string "POKéMON fainted.\p"
	.string "You should keep an ANTIDOTE with\n"
	.string "you.$"
@ pcnpc END
@ ---- v3-npc END ----
