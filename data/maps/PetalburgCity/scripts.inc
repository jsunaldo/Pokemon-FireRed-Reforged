PetalburgCity_MapScripts::
	.byte 0

PetalburgCity_EventScript_Boy::
	msgbox PetalburgCity_Text_Boy, MSGBOX_NPC
	end

PetalburgCity_EventScript_Gentleman::
	msgbox PetalburgCity_Text_FullPartyExplanation, MSGBOX_NPC
	end

PetalburgCity_EventScript_Item5::
	finditem ITEM_WATER_STONE
	end

PetalburgCity_EventScript_Item6::
	finditem ITEM_ETHER
	end

PetalburgCity_EventScript_GymBoy::
	msgbox PetalburgCity_Text_AreYouRookieTrainer, MSGBOX_NPC
	end

PetalburgCity_EventScript_GymSign::
	msgbox PetalburgCity_Text_GymSign, MSGBOX_SIGN
	end

PetalburgCity_EventScript_CitySign::
	msgbox PetalburgCity_Text_CitySign, MSGBOX_SIGN
	end

PetalburgCity_EventScript_WallyHouseSign::
	msgbox PetalburgCity_Text_WallyHouseSign, MSGBOX_SIGN
	end

PetalburgCity_Text_FullPartyExplanation:
	.string "Let's say you have six POKéMON.\n"
	.string "If you catch another one…\p"
	.string "It is automatically sent to a STORAGE\n"
	.string "BOX over a PC connection.$"

PetalburgCity_Text_AreYouRookieTrainer:
	.string "Hiya! Are you a TRAINER?\p"
	.string "Then you probably check the GYM\n"
	.string "first whenever you reach a new\l"
	.string "town, right?\p"
	.string "NORMAN's GYM here is a tough one!$"

PetalburgCity_Text_GymSign:
	.string "PETALBURG CITY POKéMON GYM\n"
	.string "LEADER: NORMAN\l"
	.string "“A man in pursuit of power!”$"

PetalburgCity_Text_CitySign:
	.string "PETALBURG CITY\n"
	.string "“Where people mingle with nature.”$"

PetalburgCity_Text_WallyHouseSign:
	.string "WALLY'S HOUSE$"

PetalburgCity_Text_Boy:
	.string "My face is reflected in the water.\p"
	.string "It's a shining grin full of hope...\p"
	.string "Or it could be a look of somber\n"
	.string "silence struggling with fear...\p"
	.string "What do you see reflected in your\n"
	.string "face?$"
