Route26_House2_MapScripts::
	.byte 0

@ ---- v3-npc ambient NPCs (tools_hns/npc/specs) BEGIN ----
@ r26 gift BEGIN
Route26_House2_EventScript_Resident::
	lock
	faceplayer
	goto_if_set FLAG_GOT_TM26_ROUTE26, Route26_House2_EventScript_ResidentDone
	msgbox Route26_House2_Text_Resident, MSGBOX_DEFAULT
	checkitemspace ITEM_TM26_EARTHQUAKE, 1
	goto_if_eq VAR_RESULT, FALSE, Route26_House2_EventScript_ResidentNoRoom
	giveitem ITEM_TM26_EARTHQUAKE, 1
	setflag FLAG_GOT_TM26_ROUTE26
	msgbox Route26_House2_Text_ResidentAfterGift, MSGBOX_DEFAULT
	release
	end

Route26_House2_EventScript_ResidentNoRoom::
	msgbox Route26_House2_Text_ResidentNoRoom, MSGBOX_DEFAULT
	release
	end

Route26_House2_EventScript_ResidentDone::
	msgbox Route26_House2_Text_ResidentDone, MSGBOX_DEFAULT
	release
	end

Route26_House2_Text_Resident:
	.string "Trainers heading for VICTORY ROAD\n"
	.string "stop in here to rest.\p"
	.string "Please, take your time and put your\n"
	.string "feet up.\p"
	.string "You look like you've come a long\n"
	.string "way. Here, take this.\p"
	.string "A trainer left it with me, and I\n"
	.string "would rather it go to someone\l"
	.string "who is still on the road.$"

Route26_House2_Text_ResidentAfterGift:
	.string "That is EARTHQUAKE.\p"
	.string "It shakes the ground under\n"
	.string "everything that stands on it.\p"
	.string "Don't use it where your friends are\n"
	.string "standing, dear.$"

Route26_House2_Text_ResidentNoRoom:
	.string "Oh, your PACK is full.\p"
	.string "Make some room and come back.\n"
	.string "I'll keep it safe for you.$"

Route26_House2_Text_ResidentDone:
	.string "Rest well, dear. VICTORY ROAD is\n"
	.string "no stroll.\p"
	.string "Come back and put your feet up\n"
	.string "whenever you like.$"
@ r26 gift END
@ ---- v3-npc END ----

Route26_House2_EventScript_Book::
	msgbox Route26_House2_Text_Book, MSGBOX_SIGN
	end

Route26_House2_Text_Book:
	.string "It's a notebook of tips for helping\n"
	.string "TRAINERS who pass through.$"
