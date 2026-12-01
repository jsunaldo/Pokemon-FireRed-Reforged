Route104_PrettyPetalFlowerShop_MapScripts::
	.byte 0

Route104_PrettyPetalFlowerShop_EventScript_ShopOwner::
	msgbox Route104_PrettyPetalFlowerShop_Text_ShopOwner, MSGBOX_NPC
	end

Route104_PrettyPetalFlowerShop_EventScript_WailmerPailGirl::
	msgbox Route104_PrettyPetalFlowerShop_Text_WailmerPailGirl, MSGBOX_NPC
	end

Route104_PrettyPetalFlowerShop_EventScript_RandomBerryGirl::
	lock
	faceplayer
	goto_if_set FLAG_HNPC_ROUTE104_PRETTYPETALFLOWERSHOP_RANDOMBERRYGIRL, Route104_PrettyPetalFlowerShop_EventScript_RandomBerryGirl_Done
	msgbox Route104_PrettyPetalFlowerShop_Text_RandomBerryGirlIntro, MSGBOX_DEFAULT
	checkitemspace ITEM_ORAN_BERRY, 1
	goto_if_eq VAR_RESULT, FALSE, Route104_PrettyPetalFlowerShop_EventScript_RandomBerryGirl_NoRoom
	giveitem ITEM_ORAN_BERRY, 1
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
	.string "I'm growing flowers and BERRIES\n"
	.string "here. Please take this ORAN BERRY.$"

Route104_PrettyPetalFlowerShop_Text_RandomBerryGirlDone:
	.string "My flowers are doing wonderfully.\n"
	.string "Thank you for stopping by!$"

Route104_PrettyPetalFlowerShop_Text_RandomBerryGirlNoRoom:
	.string "Oh, your BAG is full.\p"
	.string "Come back when you have room.$"
