FortreeCity_DecorationShop_MapScripts::
	.byte 0

FortreeCity_DecorationShop_EventScript_PokefanM::
	msgbox FortreeCity_DecorationShop_Text_MerchandiseSentToPC, MSGBOX_NPC
	end

FortreeCity_DecorationShop_EventScript_Girl::
	msgbox FortreeCity_DecorationShop_Text_BuyingDeskForDolls, MSGBOX_NPC
	end

FortreeCity_DecorationShop_EventScript_ClerkDesks::
	msgbox FortreeCity_DecorationShop_Text_ClerkDesks, MSGBOX_NPC
	end

FortreeCity_DecorationShop_EventScript_ClerkChairs::
	msgbox FortreeCity_DecorationShop_Text_ClerkChairs, MSGBOX_NPC
	end

FortreeCity_DecorationShop_Text_MerchandiseSentToPC:
	.string "Merchandise you buy here is sent to\n"
	.string "your own PC.\p"
	.string "That's fantastic! I wish they could\n"
	.string "also deliver me home like that.$"

FortreeCity_DecorationShop_Text_BuyingDeskForDolls:
	.string "I'm buying a pretty desk and I'm\n"
	.string "putting my cute DOLLS on it.\p"
	.string "If I don't, they'll get dirty or\n"
	.string "poked with splinters.$"

FortreeCity_DecorationShop_Text_ClerkDesks:
	.string "Sorry, we're between shipments.\p"
	.string "The shelves are being restocked.$"

FortreeCity_DecorationShop_Text_ClerkChairs:
	.string "This shop is closed for the time\n"
	.string "being.\p"
	.string "Please look around the treehouses!$"
