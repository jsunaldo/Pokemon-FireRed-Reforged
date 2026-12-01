MossdeepCity_MapScripts::
	.byte 0

MossdeepCity_EventScript_Sailor::
	msgbox MossdeepCity_Text_Sailor, MSGBOX_NPC
	end

MossdeepCity_EventScript_ExpertM::
	msgbox MossdeepCity_Text_LifeNeedsSeaToLive, MSGBOX_NPC
	end

MossdeepCity_EventScript_PokefanF::
	msgbox MossdeepCity_Text_PokefanF, MSGBOX_NPC
	end

MossdeepCity_EventScript_NinjaBoy::
	msgbox MossdeepCity_Text_WailmerWatching, MSGBOX_NPC
	end

MossdeepCity_EventScript_Girl::
	msgbox MossdeepCity_Text_NiceIfWorldCoveredByFlowers, MSGBOX_NPC
	end

MossdeepCity_EventScript_Item5::
	finditem ITEM_NET_BALL
	end

MossdeepCity_EventScript_Man::
	msgbox MossdeepCity_Text_Man, MSGBOX_NPC
	end

MossdeepCity_EventScript_Woman::
	msgbox MossdeepCity_Text_Woman, MSGBOX_NPC
	end

MossdeepCity_EventScript_KingsRockBoy::
	lock
	faceplayer
	goto_if_set FLAG_HNPC_MOSSDEEPCITY_KINGSROCKBOY, MossdeepCity_EventScript_KingsRockBoy_Done
	msgbox MossdeepCity_Text_KingsRockBoyIntro, MSGBOX_DEFAULT
	checkitemspace ITEM_KINGS_ROCK, 1
	goto_if_eq VAR_RESULT, FALSE, MossdeepCity_EventScript_KingsRockBoy_NoRoom
	giveitem ITEM_KINGS_ROCK, 1
	setflag FLAG_HNPC_MOSSDEEPCITY_KINGSROCKBOY
	release
	end

MossdeepCity_EventScript_KingsRockBoy_Done::
	msgbox MossdeepCity_Text_KingsRockBoyDone, MSGBOX_DEFAULT
	release
	end

MossdeepCity_EventScript_KingsRockBoy_NoRoom::
	msgbox MossdeepCity_Text_KingsRockBoyNoRoom, MSGBOX_DEFAULT
	release
	end

MossdeepCity_EventScript_NpcStub14::
	lock
	faceplayer
	goto_if_set FLAG_HNPC_MOSSDEEPCITY_NPCSTUB14, MossdeepCity_EventScript_NpcStub14_Taught
	msgbox MossdeepCity_Text_NpcStub14Intro, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, MossdeepCity_EventScript_NpcStub14_Declined
	call EventScript_CanOnlyBeLearnedOnce
	goto_if_eq VAR_RESULT, NO, MossdeepCity_EventScript_NpcStub14_Declined
	msgbox MossdeepCity_Text_NpcStub14Which
	setvar VAR_0x8005, MOVETUTOR_MEGA_PUNCH
	call EventScript_ChooseMoveTutorMon
	goto_if_eq VAR_RESULT, FALSE, MossdeepCity_EventScript_NpcStub14_Declined
	setflag FLAG_HNPC_MOSSDEEPCITY_NPCSTUB14
	goto MossdeepCity_EventScript_NpcStub14_Taught
	end

MossdeepCity_EventScript_NpcStub14_Declined::
	msgbox MossdeepCity_Text_NpcStub14Declined
	release
	end

MossdeepCity_EventScript_NpcStub14_Taught::
	msgbox MossdeepCity_Text_NpcStub14Taught
	release
	end

MossdeepCity_EventScript_BlackBelt::
	msgbox MossdeepCity_Text_SootopolisNewGymLeader, MSGBOX_NPC
	end

MossdeepCity_EventScript_CitySign::
	msgbox MossdeepCity_Text_CitySign, MSGBOX_SIGN
	end

MossdeepCity_EventScript_GymSign::
	msgbox MossdeepCity_Text_GymSign, MSGBOX_SIGN
	end

MossdeepCity_EventScript_SpaceCenterSign::
	msgbox MossdeepCity_Text_SpaceCenterSign, MSGBOX_SIGN
	end

MossdeepCity_EventScript_WhiteRock::
	msgbox MossdeepCity_Text_ItsAWhiteRock, MSGBOX_SIGN
	end

MossdeepCity_Text_LifeNeedsSeaToLive:
	.string "All life needs the sea to live, even\n"
	.string "though it makes its home on the\l"
	.string "land.\p"
	.string "Life, having run its course, becomes\n"
	.string "soil and returns to the land.\p"
	.string "And the sea is always connected to\n"
	.string "the land.\p"
	.string "Yes, like the very shoreline here.$"

MossdeepCity_Text_WailmerWatching:
	.string "Around MOSSDEEP, you can see wild\n"
	.string "WAILMER.\p"
	.string "It's called, uh…\n"
	.string "What was it now…\p"
	.string "WAI, WAI, WAI…\p"
	.string "WAILMER watching!$"

MossdeepCity_Text_NiceIfWorldCoveredByFlowers:
	.string "Wouldn't it be nice?\p"
	.string "If the whole world was covered in\n"
	.string "plants and flowers like this island?$"

MossdeepCity_Text_SootopolisNewGymLeader:
	.string "Ahh, it feels great letting the\n"
	.string "waves wash over my feet.\p"
	.string "Speaking of waves, you know that\n"
	.string "island city SOOTOPOLIS?\p"
	.string "The GYM there is quite strong. I\n"
	.string "hear WALLACE was mentored by a\l"
	.string "trainer named JUAN.$"

MossdeepCity_Text_CitySign:
	.string "MOSSDEEP CITY\n"
	.string "“Our slogan: Cherish POKéMON!”$"

MossdeepCity_Text_GymSign:
	.string "MOSSDEEP CITY POKéMON GYM\n"
	.string "LEADERS: LIZA & TATE\p"
	.string "“The mystic combination!”$"

MossdeepCity_Text_SpaceCenterSign:
	.string "MOSSDEEP SPACE CENTER\n"
	.string "“The closest place to space.”$"

MossdeepCity_Text_ItsAWhiteRock:
	.string "It's a white rock.$"

MossdeepCity_Text_Sailor:
	.string "I heard from a SAILOR buddy that\n"
	.string "TEAM AQUA once set up shop in\l"
	.string "LILYCOVE.\p"
	.string "Someone came along and wiped the\n"
	.string "floor\l"
	.string "with them, they say!\p"
	.string "TEAM MAGMA is gone from MOSSDEEP\n"
	.string "too.\l"
	.string "The SPACE CENTER is back to normal.$"

MossdeepCity_Text_PokefanF:
	.string "The island's SPACE CENTER launches\n"
	.string "huge rockets.\p"
	.string "Folks used to be in an uproar over a\n"
	.string "letter they received. All quiet now.$"

MossdeepCity_Text_Man:
	.string "A voyage on a ship is fine.\p"
	.string "But crossing the sea on a RAFT...\p"
	.string "Now that's an exhilarating trip!\n"
	.string "Wouldn't you agree, CHAMPION?$"

MossdeepCity_Text_Woman:
	.string "This rock has a special meaning to\n"
	.string "the people at the SPACE CENTER.\p"
	.string "They put it here as their wish for\n"
	.string "their rockets to fly safely.\p"
	.string "When you make a wish, what do you\n"
	.string "use? Do you wish upon a star?\p"
	.string "I use a wish tag to make it happen.\n"
	.string "That's what I do.$"

MossdeepCity_Text_KingsRockBoyIntro:
	.string "I got this from STEVEN, but I don't\n"
	.string "know what it's good for.\p"
	.string "I think it's called KING'S ROCK.\n"
	.string "You can have it.$"

MossdeepCity_Text_KingsRockBoyDone:
	.string "STEVEN gave me that rock, so I'd\n"
	.string "keep\l"
	.string "it quiet. Hope it's useful!$"

MossdeepCity_Text_KingsRockBoyNoRoom:
	.string "Oh, your BAG is full.\p"
	.string "Come back when you have room.$"

MossdeepCity_Text_NpcStub14Intro:
	.string "Hup! Hup! I train with my fists\n"
	.string "every day.\p"
	.string "I can teach one POKéMON MEGA PUNCH.\p"
	.string "It takes strong shoulders and a\n"
	.string "stronger heart.\p"
	.string "Want a lesson?$"

MossdeepCity_Text_NpcStub14Which:
	.string "Which POKéMON will take the lesson?$"

MossdeepCity_Text_NpcStub14Declined:
	.string "No lesson, no gain! Come back when\n"
	.string "you're ready to hit hard.$"

MossdeepCity_Text_NpcStub14Taught:
	.string "MEGA PUNCH is simple.\p"
	.string "Put your whole body behind it and\n"
	.string "don't flinch!$"
