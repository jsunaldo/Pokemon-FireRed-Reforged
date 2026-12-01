VerdanturfTown_FriendshipRatersHouse_MapScripts::
	.byte 0

VerdanturfTown_FriendshipRatersHouse_EventScript_FriendshipRater::
	lock
	faceplayer
	msgbox VerdanturfTown_FriendshipRatersHouse_Text_FriendshipRaterIntro
	specialvar VAR_RESULT, GetLeadMonFriendship
	switch VAR_RESULT
	case 0, VerdanturfTown_FriendshipRatersHouse_EventScript_FriendshipRater_F0
	case 1, VerdanturfTown_FriendshipRatersHouse_EventScript_FriendshipRater_F1
	case 2, VerdanturfTown_FriendshipRatersHouse_EventScript_FriendshipRater_F2
	case 3, VerdanturfTown_FriendshipRatersHouse_EventScript_FriendshipRater_F3
	case 4, VerdanturfTown_FriendshipRatersHouse_EventScript_FriendshipRater_F4
	case 5, VerdanturfTown_FriendshipRatersHouse_EventScript_FriendshipRater_F5
	case 6, VerdanturfTown_FriendshipRatersHouse_EventScript_FriendshipRater_F6
	end

VerdanturfTown_FriendshipRatersHouse_EventScript_FriendshipRater_F0::
	msgbox VerdanturfTown_FriendshipRatersHouse_Text_FriendshipRaterF0
	release
	end

VerdanturfTown_FriendshipRatersHouse_EventScript_FriendshipRater_F1::
	msgbox VerdanturfTown_FriendshipRatersHouse_Text_FriendshipRaterF1
	release
	end

VerdanturfTown_FriendshipRatersHouse_EventScript_FriendshipRater_F2::
	msgbox VerdanturfTown_FriendshipRatersHouse_Text_FriendshipRaterF2
	release
	end

VerdanturfTown_FriendshipRatersHouse_EventScript_FriendshipRater_F3::
	msgbox VerdanturfTown_FriendshipRatersHouse_Text_FriendshipRaterF3
	release
	end

VerdanturfTown_FriendshipRatersHouse_EventScript_FriendshipRater_F4::
	msgbox VerdanturfTown_FriendshipRatersHouse_Text_FriendshipRaterF4
	release
	end

VerdanturfTown_FriendshipRatersHouse_EventScript_FriendshipRater_F5::
	msgbox VerdanturfTown_FriendshipRatersHouse_Text_FriendshipRaterF5
	release
	end

VerdanturfTown_FriendshipRatersHouse_EventScript_FriendshipRater_F6::
	msgbox VerdanturfTown_FriendshipRatersHouse_Text_FriendshipRaterF6
	release
	end

VerdanturfTown_FriendshipRatersHouse_EventScript_Pikachu::
	msgbox VerdanturfTown_FriendshipRatersHouse_Text_Pikachu, MSGBOX_NPC
	end


VerdanturfTown_FriendshipRatersHouse_Text_Pikachu:
	.string "PIKACHU: Pika pika!$"

VerdanturfTown_FriendshipRatersHouse_Text_FriendshipRaterIntro:
	.string "I can tell how a POKéMON feels just\n"
	.string "by looking at it.\p"
	.string "Let me see your first one.$"

VerdanturfTown_FriendshipRatersHouse_Text_FriendshipRaterF0:
	.string "Your POKéMON dislikes you, I think.\p"
	.string "It glares at you. What happened?$"

VerdanturfTown_FriendshipRatersHouse_Text_FriendshipRaterF1:
	.string "It doesn't seem to like you much\n"
	.string "yet.\p"
	.string "Spend more time together.$"

VerdanturfTown_FriendshipRatersHouse_Text_FriendshipRaterF2:
	.string "It isn't used to you yet.\p"
	.string "It's neither fond nor wary.$"

VerdanturfTown_FriendshipRatersHouse_Text_FriendshipRaterF3:
	.string "It's warming up to you.\p"
	.string "You're doing something right.$"

VerdanturfTown_FriendshipRatersHouse_Text_FriendshipRaterF4:
	.string "It's quite friendly with you.\p"
	.string "It trusts you in battle.$"

VerdanturfTown_FriendshipRatersHouse_Text_FriendshipRaterF5:
	.string "It looks very happy!\p"
	.string "I'm a little jealous.$"

VerdanturfTown_FriendshipRatersHouse_Text_FriendshipRaterF6:
	.string "It couldn't love you more!\p"
	.string "You two are inseparable.$"
