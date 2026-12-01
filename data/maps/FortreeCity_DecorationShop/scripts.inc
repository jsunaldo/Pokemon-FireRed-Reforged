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
	.string "We used to sell desks, rugs and\n"
	.string "little dolls to decorate hideouts\l"
	.string "with.\p"
	.string "The craze has faded. Now it's mostly\n"
	.string "collectors.$"

FortreeCity_DecorationShop_Text_ClerkChairs:
	.string "Chairs, cushions and mats, all\n"
	.string "handmade in FORTREE.\p"
	.string "Hideout building used to be the\n"
	.string "rage. Now I just sit on the stock.$"
