EcruteakCity_House2_MapScripts::
	.byte 0

@ ---- v3-npc ambient NPCs (tools_hns/npc/specs) BEGIN ----
EcruteakCity_House2_EventScript_Scholar::
	msgbox EcruteakCity_House2_Text_Scholar, MSGBOX_NPC
	end

EcruteakCity_House2_Text_Scholar:
	.string "ECRUTEAK is a very old city.\n"
	.string "Many generations passed down\l"
	.string "their history in books like these.$"

@ pcnpc BEGIN

EcruteakCity_House2_EventScript_ItemfinderGuy::
	lock
	faceplayer
	checkitem ITEM_ITEMFINDER, 1
	goto_if_eq VAR_RESULT, TRUE, EcruteakCity_House2_EventScript_ItemfinderGuy_Have
	msgbox EcruteakCity_House2_Text_ItemfinderGuy_Ask, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, EcruteakCity_House2_EventScript_ItemfinderGuy_No
	checkitemspace ITEM_ITEMFINDER, 1
	goto_if_eq VAR_RESULT, FALSE, EcruteakCity_House2_EventScript_ItemfinderGuy_NoRoom
	msgbox EcruteakCity_House2_Text_ItemfinderGuy_Yes, MSGBOX_DEFAULT
	giveitem ITEM_ITEMFINDER, 1
	msgbox EcruteakCity_House2_Text_ItemfinderGuy_Gave, MSGBOX_DEFAULT
	release
	end

EcruteakCity_House2_EventScript_ItemfinderGuy_Have:
	msgbox EcruteakCity_House2_Text_ItemfinderGuy, MSGBOX_DEFAULT
	release
	end

EcruteakCity_House2_EventScript_ItemfinderGuy_No:
	msgbox EcruteakCity_House2_Text_ItemfinderGuy_Refused, MSGBOX_DEFAULT
	release
	end

EcruteakCity_House2_EventScript_ItemfinderGuy_NoRoom:
	msgbox EcruteakCity_House2_Text_ItemfinderGuy_NoRoomText, MSGBOX_DEFAULT
	release
	end

EcruteakCity_House2_Text_ItemfinderGuy:
	.string "There are many items lying about\n"
	.string "that aren't obvious.\p"
	.string "Use the ITEMFINDER to check if there\n"
	.string "is an item on the ground near you.\p"
	.string "It doesn't show the exact spot, so\n"
	.string "you'll have to look yourself.$"

EcruteakCity_House2_Text_ItemfinderGuy_Ask:
	.string "Ah. You're on an adventure with your\n"
	.string "POKéMON?\p"
	.string "Well, what's an adventure without\n"
	.string "treasure hunting?\p"
	.string "Am I right, or am I right?$"

EcruteakCity_House2_Text_ItemfinderGuy_Yes:
	.string "Good! You understand the true spirit\n"
	.string "of adventure.\p"
	.string "I like that! Take this with you.$"

EcruteakCity_House2_Text_ItemfinderGuy_Gave:
	.string "There are many items lying about\n"
	.string "that aren't obvious.\p"
	.string "Use the ITEMFINDER to check if there\n"
	.string "is an item on the ground near you.\p"
	.string "It doesn't show the exact spot, so\n"
	.string "you'll have to look yourself.$"

EcruteakCity_House2_Text_ItemfinderGuy_Refused:
	.string "To each his own.$"

EcruteakCity_House2_Text_ItemfinderGuy_NoRoomText:
	.string "Your BAG is full.\p"
	.string "Make some room and come see me\n"
	.string "again.$"
@ pcnpc END
@ ---- v3-npc END ----

EcruteakCity_House2_EventScript_Book::
	lockall
	msgbox EcruteakCity_House2_Text_Book, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, EcruteakCity_House2_EventScript_BookEnd
	msgbox EcruteakCity_House2_Text_BookTowers, MSGBOX_DEFAULT

EcruteakCity_House2_EventScript_BookEnd::
	releaseall
	end

EcruteakCity_House2_Text_Book:
	.string "HISTORY OF ECRUTEAK\p"
	.string "Want to read it?$"

EcruteakCity_House2_Text_BookTowers:
	.string "In ECRUTEAK, there were two towers.\p"
	.string "Each tower was the roost of\n"
	.string "powerful flying POKéMON.\p"
	.string "But one of the towers burned to\n"
	.string "the ground.$"
