OlivineCity_Cafe_MapScripts::
	.byte 0

OlivineCity_Cafe_EventScript_Clerk::
	goto_if_questlog EventScript_ReleaseEnd
	lock
	faceplayer
	message Text_MayIHelpYou
	waitmessage
	pokemart OlivineCity_Cafe_Items
	msgbox Text_PleaseComeAgain
	release
	end

	.align 2
OlivineCity_Cafe_Items::
	.2byte ITEM_LEFTOVERS
	.2byte ITEM_NONE
	release
	end

@ ---- v3-npc ambient NPCs (tools_hns/npc/specs) BEGIN ----
OlivineCity_Cafe_EventScript_SailorA::
	msgbox OlivineCity_Cafe_Text_SailorA, MSGBOX_NPC
	end

OlivineCity_Cafe_Text_SailorA:
	.string "On the sea, the only thing you\n"
	.string "can count on is your own self!\p"
	.string "I'm so proud of my buff bod!\n"
	.string "You should train like me!$"

OlivineCity_Cafe_EventScript_SailorB::
	msgbox OlivineCity_Cafe_Text_SailorB, MSGBOX_NPC
	end

OlivineCity_Cafe_Text_SailorB:
	.string "Whenever I roll into this town,\n"
	.string "I always visit the OLIVINE CAFE.\p"
	.string "Everything on the menu makes me\n"
	.string "feel stronger. I can't stop eating!$"

@ pcnpc BEGIN

OlivineCity_Cafe_EventScript_FishingGuru::
	msgbox OlivineCity_Cafe_Text_FishingGuru, MSGBOX_NPC
	end

OlivineCity_Cafe_Text_FishingGuru:
	.string "OLIVINE CAFE's menu is chock full of\n"
	.string "hearty fare for beefy SAILORS!$"
@ pcnpc END
@ ---- v3-npc END ----

