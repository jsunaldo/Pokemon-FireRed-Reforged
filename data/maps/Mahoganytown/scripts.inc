Mahoganytown_MapScripts::
	.byte 0

@ ---- v3-npc ambient NPCs (tools_hns/npc/specs) BEGIN ----
MahoganyTown_EventScript_Gramps::
	lock
	faceplayer
	goto_if_ge VAR_ROCKET_ARC, ROCKET_ARC_MAHOGANY_DONE, MahoganyTown_EventScript_Gramps_Post
	msgbox MahoganyTown_Text_GrampsClearedRocketHideout_Pre, MSGBOX_DEFAULT
	release
	end

MahoganyTown_EventScript_Gramps_Post::
	msgbox MahoganyTown_Text_GrampsClearedRocketHideout, MSGBOX_DEFAULT
	release
	end

MahoganyTown_Text_GrampsClearedRocketHideout:
	.string "MAGIKARP have returned to LAKE\n"
	.string "OF RAGE.\p"
	.string "That should be good news for the\n"
	.string "anglers there.$"

MahoganyTown_Text_GrampsClearedRocketHideout_Pre:
	.string "LAKE OF RAGE is up north of here.\n"
	.string "It's famous for its MAGIKARP.$"

MahoganyTown_EventScript_Lass::
	msgbox MahoganyTown_Text_Lass, MSGBOX_NPC
	end

MahoganyTown_Text_Lass:
	.string "Visit Grandma's shop. She sells\n"
	.string "stuff that nobody else has.$"
@ ---- v3-npc END ----

MahoganyTown_EventScript_Sign::
	lock
	msgbox MahoganyTown_Text_Sign, MSGBOX_SIGN
	closemessage
	release
	end

MahoganyTown_Text_Sign:
    .string "MAHOGANY TOWN\p"
    .string "Welcome to the Home of the Ninja$"

MahoganyTown_EventScript_CandybarSign::
	lock
	msgbox MahoganyTown_Text_RagecandybarSign, MSGBOX_SIGN
	closemessage
	release
	end

MahoganyTown_Text_RagecandybarSign:
    .string "While visiting MAHOGANY TOWN, try\n"
    .string "a RAGECANDYBAR!$"

MahoganyTown_EventScript_GymSign::
	lock
	msgbox MahoganyTown_Text_GymSign, MSGBOX_SIGN
	closemessage
	release
	end

MahoganyTown_Text_GymSign:
    .string "MAHOGANY TOWN\n"
    .string "POKéMON GYM\l"
    .string "LEADER: PRYCE\p"
    .string "The Teacher of Winter's Harshness$"
