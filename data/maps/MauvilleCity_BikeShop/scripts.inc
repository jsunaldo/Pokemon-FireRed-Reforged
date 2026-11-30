MauvilleCity_BikeShop_MapScripts::
	.byte 0

MauvilleCity_BikeShop_EventScript_Rydel::
	msgbox Hoenn_Text_NpcStub, MSGBOX_NPC
	end

MauvilleCity_BikeShop_EventScript_Assistant::
	msgbox MauvilleCity_BikeShop_Text_HandbooksAreInBack, MSGBOX_NPC
	end

MauvilleCity_BikeShop_EventScript_SignStub0::
	msgbox Hoenn_Text_SignStub, MSGBOX_SIGN
	end

MauvilleCity_BikeShop_EventScript_SignStub1::
	msgbox Hoenn_Text_SignStub, MSGBOX_SIGN
	end

MauvilleCity_BikeShop_Text_HandbooksAreInBack:
	.string "I'm learning about BIKES while\n"
	.string "I work here.\p"
	.string "If you need advice on how to ride your\n"
	.string "BIKE, there're a couple handbooks in\l"
	.string "the back.$"
