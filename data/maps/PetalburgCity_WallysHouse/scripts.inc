PetalburgCity_WallysHouse_MapScripts::
	.byte 0

PetalburgCity_WallysHouse_EventScript_WallysDad::
	msgbox PetalburgCity_WallysHouse_Text_WallysDad, MSGBOX_NPC
	end

PetalburgCity_WallysHouse_EventScript_WallysMom::
	msgbox PetalburgCity_WallysHouse_Text_WallysMom, MSGBOX_NPC
	end

PetalburgCity_WallysHouse_Text_WallysDad:
	.string "You're {PLAYER}, aren't you?\n"
	.string "Thank you for playing with WALLY\l"
	.string "long ago.\p"
	.string "He was frail as a baby, but he's\n"
	.string "grown strong and healthy since.\p"
	.string "He's out there with his POKéMON now,\n"
	.string "and I couldn't be prouder.$"

PetalburgCity_WallysHouse_Text_WallysMom:
	.string "WALLY was really happy when he told\n"
	.string "us that he caught a POKéMON.\p"
	.string "It's been ages since I've seen him\n"
	.string "smile like that.$"
