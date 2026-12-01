VerdanturfTown_FriendshipRatersHouse_MapScripts::
	.byte 0

VerdanturfTown_FriendshipRatersHouse_EventScript_FriendshipRater::
	msgbox VerdanturfTown_FriendshipRatersHouse_Text_FriendshipRater, MSGBOX_NPC
	end

VerdanturfTown_FriendshipRatersHouse_EventScript_Pikachu::
	msgbox VerdanturfTown_FriendshipRatersHouse_Text_Pikachu, MSGBOX_NPC
	end

VerdanturfTown_FriendshipRatersHouse_Text_FriendshipRater:
	.string "I can tell how a POKéMON feels just\n"
	.string "by looking at it.\p"
	.string "Yours trusts you completely,\n"
	.string "CHAMPION.$"

VerdanturfTown_FriendshipRatersHouse_Text_Pikachu:
	.string "PIKACHU: Pika pika!$"
