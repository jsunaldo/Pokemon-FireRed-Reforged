MauvilleCity_BikeShop_MapScripts::
	.byte 0

MauvilleCity_BikeShop_EventScript_Rydel::
	msgbox MauvilleCity_BikeShop_Text_Rydel, MSGBOX_NPC
	end

MauvilleCity_BikeShop_EventScript_Assistant::
	msgbox MauvilleCity_BikeShop_Text_HandbooksAreInBack, MSGBOX_NPC
	end

MauvilleCity_BikeShop_EventScript_SignStub0::
	msgbox MauvilleCity_BikeShop_Text_SignStub0, MSGBOX_SIGN
	end

MauvilleCity_BikeShop_EventScript_SignStub1::
	msgbox MauvilleCity_BikeShop_Text_SignStub1, MSGBOX_SIGN
	end

MauvilleCity_BikeShop_Text_HandbooksAreInBack:
	.string "I'm learning about BIKES while\n"
	.string "I work here.\p"
	.string "If you need advice on how to ride your\n"
	.string "BIKE, there're a couple handbooks in\l"
	.string "the back.$"

MauvilleCity_BikeShop_Text_Rydel:
	.string "RYDEL: Well, well! The KANTO\n"
	.string "CHAMPION\p"
	.string "in my shop! What an honor!\p"
	.string "Speed or tricks, a RYDEL BIKE is the\p"
	.string "choice of CHAMPIONS!\p"
	.string "Go on, give it a try!\n"
	.string "And remember, it's not just a BIKE,\p"
	.string "it's a RYDEL!$"

MauvilleCity_BikeShop_Text_SignStub0:
	.string "It's a handbook on the MACH BIKE.\p"
	.string "A MACH BIKE is speedy, but it can't\p"
	.string "stop very quickly.\p"
	.string "Release the + Control Pad a little\p"
	.string "before a corner and slow down.$"

MauvilleCity_BikeShop_Text_SignStub1:
	.string "It's a handbook on the ACRO BIKE.\p"
	.string "Press the B Button while riding, and\p"
	.string "the front wheel lifts up.\p"
	.string "Keep it pressed, and the BIKE can\p"
	.string "hop on the spot.$"
