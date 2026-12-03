Route104_PrettyPetalFlowerShop_MapScripts::
	.byte 0

Route104_PrettyPetalFlowerShop_EventScript_ShopOwner::
	msgbox Route104_PrettyPetalFlowerShop_Text_ShopOwner, MSGBOX_NPC
	end

Route104_PrettyPetalFlowerShop_EventScript_WailmerPailGirl::
	lock
	faceplayer
	goto_if_set FLAG_HBERRY_FLOWERSHOP_PAIL_GIRL, Route104_PrettyPetalFlowerShop_EventScript_WailmerPailGirl_Done
	msgbox Route104_PrettyPetalFlowerShop_Text_YouCanHaveThis_En, MSGBOX_DEFAULT
	@ Emerald gave the WAILMER PAIL here; with no growing BERRY plants in v3 she gives a SITRUS BERRY instead.
	checkitemspace ITEM_SITRUS_BERRY, 1
	goto_if_eq VAR_RESULT, FALSE, Route104_PrettyPetalFlowerShop_EventScript_RandomBerryGirl_NoRoom
	giveitem ITEM_SITRUS_BERRY, 1
	setflag FLAG_HBERRY_FLOWERSHOP_PAIL_GIRL
	release
	end

Route104_PrettyPetalFlowerShop_EventScript_WailmerPailGirl_Done::
	msgbox Route104_PrettyPetalFlowerShop_Text_WailmerPailGirl, MSGBOX_DEFAULT
	release
	end

Route104_PrettyPetalFlowerShop_EventScript_RandomBerryGirl::
	lock
	faceplayer
	goto_if_set FLAG_HNPC_ROUTE104_PRETTYPETALFLOWERSHOP_RANDOMBERRYGIRL, Route104_PrettyPetalFlowerShop_EventScript_RandomBerryGirl_Done
	msgbox Route104_PrettyPetalFlowerShop_Text_RandomBerryGirlIntro, MSGBOX_DEFAULT
	@ Emerald: daily random berry from CHERI..PERSIM; no daily clock here, so one visit only.
	checkitemspace ITEM_CHERI_BERRY, 1
	goto_if_eq VAR_RESULT, FALSE, Route104_PrettyPetalFlowerShop_EventScript_RandomBerryGirl_NoRoom
	random 8
	addvar VAR_RESULT, ITEM_CHERI_BERRY
	copyvar VAR_0x8008, VAR_RESULT
	giveitem VAR_0x8008
	setflag FLAG_HNPC_ROUTE104_PRETTYPETALFLOWERSHOP_RANDOMBERRYGIRL
	release
	end

Route104_PrettyPetalFlowerShop_EventScript_RandomBerryGirl_Done::
	msgbox Route104_PrettyPetalFlowerShop_Text_RandomBerryGirlDone, MSGBOX_DEFAULT
	release
	end

Route104_PrettyPetalFlowerShop_EventScript_RandomBerryGirl_NoRoom::
	msgbox Route104_PrettyPetalFlowerShop_Text_RandomBerryGirlNoRoom, MSGBOX_DEFAULT
	release
	end

Route104_PrettyPetalFlowerShop_Text_ShopOwner:
	.string "Welcome to the PRETTY PETAL FLOWER\n"
	.string "SHOP.\p"
	.string "BERRIES grow from soft soil, and\n"
	.string "POKéMON can hold them.\p"
	.string "Flowers bring happiness to people.\n"
	.string "Please enjoy a look around.$"

Route104_PrettyPetalFlowerShop_Text_WailmerPailGirl:
	.string "I water the flowers every morning.\p"
	.string "A little care makes them bloom.$"

Route104_PrettyPetalFlowerShop_Text_RandomBerryGirlIntro:
	.string "I'm trying to be like my big\n"
	.string "sisters. I'm growing flowers, too!\p"
	.string "Here you go!\n"
	.string "It's for you!$"

Route104_PrettyPetalFlowerShop_Text_YouCanHaveThis_En:
	.string "Hello!\p"
	.string "The more attention you give to\n"
	.string "flowers, the more beautifully they\l"
	.string "bloom.\p"
	.string "You'll like tending flowers. I'm\n"
	.string "sure of it. You can have this.$"

Route104_PrettyPetalFlowerShop_Text_RandomBerryGirlDone:
	.string "My flowers are doing wonderfully.\n"
	.string "Thank you for stopping by!$"

Route104_PrettyPetalFlowerShop_Text_RandomBerryGirlNoRoom:
	.string "Oh, your BAG is full.\p"
	.string "Come back when you have room.$"
