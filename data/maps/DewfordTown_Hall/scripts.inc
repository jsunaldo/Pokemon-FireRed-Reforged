DewfordTown_Hall_MapScripts::
	.byte 0

DewfordTown_Hall_EventScript_Girl::
	msgbox DewfordTown_Hall_Text_Girl, MSGBOX_NPC
	end

DewfordTown_Hall_EventScript_Woman::
	msgbox DewfordTown_Hall_Text_Woman, MSGBOX_NPC
	end

DewfordTown_Hall_EventScript_Man::
	msgbox DewfordTown_Hall_Text_Man, MSGBOX_NPC
	end

DewfordTown_Hall_EventScript_ExpertM::
	msgbox DewfordTown_Hall_Text_ExpertM, MSGBOX_NPC
	end

DewfordTown_Hall_EventScript_Twin::
	msgbox DewfordTown_Hall_Text_Twin, MSGBOX_NPC
	end

DewfordTown_Hall_EventScript_LittleBoy::
	msgbox DewfordTown_Hall_Text_LittleBoy, MSGBOX_NPC
	end

DewfordTown_Hall_EventScript_SchoolKidM::
	msgbox DewfordTown_Hall_Text_SchoolKidM, MSGBOX_NPC
	end

DewfordTown_Hall_EventScript_PsychicM::
	msgbox DewfordTown_Hall_Text_PsychicM, MSGBOX_NPC
	end

DewfordTown_Hall_EventScript_SignStub0::
	msgbox DewfordTown_Hall_Text_SignStub0, MSGBOX_SIGN
	end

DewfordTown_Hall_EventScript_SignStub1::
	msgbox DewfordTown_Hall_Text_SignStub1, MSGBOX_SIGN
	end

DewfordTown_Hall_Text_Girl:
	.string "Everyone on DEWFORD ends up in this\n"
	.string "HALL sooner or later.\p"
	.string "The best gossip comes in with the\n"
	.string "ferry.$"

DewfordTown_Hall_Text_Woman:
	.string "I'm teaching my POKéMON to stay as\n"
	.string "calm as the tide.\p"
	.string "So far it only stays calm when I'm\n"
	.string "holding a snack.$"

DewfordTown_Hall_Text_Man:
	.string "I had a phrase everybody on the\n"
	.string "island said back to me.\p"
	.string "These days I only say “nice day,”\n"
	.string "and it still works.$"

DewfordTown_Hall_Text_ExpertM:
	.string "The ferry brings visitors from far\n"
	.string "away now.\p"
	.string "They all ask where to find the cave.\n"
	.string "I tell them to mind the tide.$"

DewfordTown_Hall_Text_Twin:
	.string "Is the mainland as big as they say?\p"
	.string "I want to ride the ferry all the way\n"
	.string "to the end of the sea!$"

DewfordTown_Hall_Text_LittleBoy:
	.string "I collect shells from the beach.\p"
	.string "I have a whole box!\p"
	.string "You can look, but no touching!$"

DewfordTown_Hall_Text_SchoolKidM:
	.string "These paintings are all of the sea.\p"
	.string "I like the stormy one best. It makes\n"
	.string "the HALL feel cozy.$"

DewfordTown_Hall_Text_PsychicM:
	.string "I sense a strong aura around you.\p"
	.string "You've fought many tough battles,\n"
	.string "far from here.$"

DewfordTown_Hall_Text_SignStub0:
	.string "It's neatly jammed with books about\n"
	.string "seafaring and island life.$"

DewfordTown_Hall_Text_SignStub1:
	.string "A painting of a stormy sea hangs\n"
	.string "here.\p"
	.string "The frame is worn from the salty\n"
	.string "air.$"

DewfordTown_Hall_EventScript_SludgeBombMan::
	lock
	faceplayer
	goto_if_set FLAG_HR2_GOT_TM_SLUDGE_BOMB, DewfordTown_Hall_EventScript_ReceivedSludgeBomb
	msgbox DewfordTown_Hall_Text_GiveYouSludgeBomb, MSGBOX_DEFAULT
	giveitem ITEM_TM36_SLUDGE_BOMB
	goto_if_eq VAR_RESULT, FALSE, EventScript_BagIsFull
	setflag FLAG_HR2_GOT_TM_SLUDGE_BOMB
	release
	end

DewfordTown_Hall_Text_GiveYouSludgeBomb:
	.string "For me, SLUDGE BOMB is at the peak\n"
	.string "of popularity. It's the one.\p"
	.string "Hunh? You're telling me that you don't\n"
	.string "know about SLUDGE BOMB?\p"
	.string "That's outright pitiful.\n"
	.string "I'll give you one.$"

DewfordTown_Hall_EventScript_ReceivedSludgeBomb::
	msgbox DewfordTown_Hall_Text_LoveSludgeBombButTrendInToo, MSGBOX_DEFAULT
	release
	end

DewfordTown_Hall_Text_LoveSludgeBombButTrendInToo:
	.string "I love SLUDGE BOMB.$"
