LavaridgeTown_HerbShop_MapScripts::
	.byte 0

LavaridgeTown_HerbShop_EventScript_Clerk::
	goto_if_questlog EventScript_ReleaseEnd
	lock
	faceplayer
	message LavaridgeTown_HerbShop_Text_ClerkWelcome
	waitmessage
	pokemart LavaridgeTown_HerbShop_Pokemart_Items
	msgbox Text_PleaseComeAgain
	release
	end
	.align 2
LavaridgeTown_HerbShop_Pokemart_Items::
	.2byte ITEM_ENERGY_POWDER
	.2byte ITEM_ENERGY_ROOT
	.2byte ITEM_HEAL_POWDER
	.2byte ITEM_REVIVAL_HERB
	.2byte ITEM_NONE
	release
	end
LavaridgeTown_HerbShop_Text_ClerkWelcome:
	.string "Welcome to the HERB SHOP, home of\n"
	.string "effective and inexpensive medicine!$"

LavaridgeTown_HerbShop_EventScript_OldMan::
	lock
	faceplayer
	goto_if_set FLAG_HNPC_LAVARIDGETOWN_HERBSHOP_OLDMAN, LavaridgeTown_HerbShop_EventScript_OldMan_Done
	msgbox LavaridgeTown_HerbShop_Text_OldManIntro, MSGBOX_DEFAULT
	checkitemspace ITEM_CHARCOAL, 1
	goto_if_eq VAR_RESULT, FALSE, LavaridgeTown_HerbShop_EventScript_OldMan_NoRoom
	giveitem ITEM_CHARCOAL, 1
	setflag FLAG_HNPC_LAVARIDGETOWN_HERBSHOP_OLDMAN
	release
	end

LavaridgeTown_HerbShop_EventScript_OldMan_Done::
	msgbox LavaridgeTown_HerbShop_Text_OldManDone, MSGBOX_DEFAULT
	release
	end

LavaridgeTown_HerbShop_EventScript_OldMan_NoRoom::
	msgbox LavaridgeTown_HerbShop_Text_OldManNoRoom, MSGBOX_DEFAULT
	release
	end

LavaridgeTown_HerbShop_EventScript_ExpertM::
	msgbox LavaridgeTown_HerbShop_Text_HerbalMedicineWorksButMonWillDislike, MSGBOX_NPC
	end

LavaridgeTown_HerbShop_Text_HerbalMedicineWorksButMonWillDislike:
	.string "Herbal medicine works impressively\n"
	.string "well. But your POKéMON will dislike\l"
	.string "you for it. It must be horribly\l"
	.string "bitter!$"

LavaridgeTown_HerbShop_Text_OldManIntro:
	.string "You've come to look at herbal\n"
	.string "medicine in LAVARIDGE?\p"
	.string "That's rather commendable.\p"
	.string "I like you! Take this!$"

LavaridgeTown_HerbShop_Text_OldManDone:
	.string "That CHARCOAL I gave you, it's used\n"
	.string "for making herbal medicine.\p"
	.string "It also does wonders when held by\n"
	.string "a POKéMON.\p"
	.string "It intensifies the power of FIRE-\n"
	.string "type moves.$"

LavaridgeTown_HerbShop_Text_OldManNoRoom:
	.string "Oh, your BAG is full.\p"
	.string "Come back when you have room.$"
