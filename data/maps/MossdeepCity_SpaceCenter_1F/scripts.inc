MossdeepCity_SpaceCenter_1F_MapScripts::
	.byte 0

MossdeepCity_SpaceCenter_1F_EventScript_RocketLaunchCounter::
	msgbox MossdeepCity_SpaceCenter_1F_Text_RocketLaunchCounter, MSGBOX_NPC
	end

MossdeepCity_SpaceCenter_1F_EventScript_Scientist::
	msgbox MossdeepCity_SpaceCenter_1F_Text_Scientist, MSGBOX_NPC
	end

MossdeepCity_SpaceCenter_1F_EventScript_SunStoneMan::
	lock
	faceplayer
	goto_if_set FLAG_HNPC_MOSSDEEPCITY_SPACECENTER_1F_SUNSTONEMAN, MossdeepCity_SpaceCenter_1F_EventScript_SunStoneMan_Done
	msgbox MossdeepCity_SpaceCenter_1F_Text_SunStoneManIntro, MSGBOX_DEFAULT
	checkitemspace ITEM_SUN_STONE, 1
	goto_if_eq VAR_RESULT, FALSE, MossdeepCity_SpaceCenter_1F_EventScript_SunStoneMan_NoRoom
	giveitem ITEM_SUN_STONE, 1
	setflag FLAG_HNPC_MOSSDEEPCITY_SPACECENTER_1F_SUNSTONEMAN
	release
	end

MossdeepCity_SpaceCenter_1F_EventScript_SunStoneMan_Done::
	msgbox MossdeepCity_SpaceCenter_1F_Text_SunStoneManDone, MSGBOX_DEFAULT
	release
	end

MossdeepCity_SpaceCenter_1F_EventScript_SunStoneMan_NoRoom::
	msgbox MossdeepCity_SpaceCenter_1F_Text_SunStoneManNoRoom, MSGBOX_DEFAULT
	release
	end

MossdeepCity_SpaceCenter_1F_EventScript_OldMan::
	msgbox MossdeepCity_SpaceCenter_1F_Text_OldMan, MSGBOX_NPC
	end

MossdeepCity_SpaceCenter_1F_EventScript_Woman::
	msgbox MossdeepCity_SpaceCenter_1F_Text_Woman, MSGBOX_NPC
	end

MossdeepCity_SpaceCenter_1F_EventScript_Grunt3::
	trainerbattle_single TRAINER_HR_GRUNT_SPACE_CENTER_3, MossdeepCity_SpaceCenter_1F_Text_Grunt3Intro, MossdeepCity_SpaceCenter_1F_Text_Grunt3Defeat
	msgbox MossdeepCity_SpaceCenter_1F_Text_Grunt3PostBattle, MSGBOX_AUTOCLOSE
	end

MossdeepCity_SpaceCenter_1F_EventScript_Grunt1::
	trainerbattle_single TRAINER_HR_GRUNT_SPACE_CENTER_1, MossdeepCity_SpaceCenter_1F_Text_Grunt1Intro, MossdeepCity_SpaceCenter_1F_Text_Grunt1Defeat
	msgbox MossdeepCity_SpaceCenter_1F_Text_Grunt1PostBattle, MSGBOX_AUTOCLOSE
	end

MossdeepCity_SpaceCenter_1F_EventScript_Grunt4::
	trainerbattle_single TRAINER_HR_GRUNT_SPACE_CENTER_4, MossdeepCity_SpaceCenter_1F_Text_Grunt4Intro, MossdeepCity_SpaceCenter_1F_Text_Grunt4Defeat
	msgbox MossdeepCity_SpaceCenter_1F_Text_Grunt4PostBattle, MSGBOX_AUTOCLOSE
	end

MossdeepCity_SpaceCenter_1F_EventScript_Grunt2::
	trainerbattle_single TRAINER_HR_GRUNT_SPACE_CENTER_2, MossdeepCity_SpaceCenter_1F_Text_Grunt2Intro, MossdeepCity_SpaceCenter_1F_Text_Grunt2Defeat
	msgbox MossdeepCity_SpaceCenter_1F_Text_Grunt2Intro, MSGBOX_AUTOCLOSE
	end

MossdeepCity_SpaceCenter_1F_Text_Grunt3Intro:
	.string "I used to wear the MAGMA colors.\n"
	.string "Now I mind the satellites here.\p"
	.string "Care for a battle?$"

MossdeepCity_SpaceCenter_1F_Text_Grunt3Defeat:
	.string "Ran out of power...$"

MossdeepCity_SpaceCenter_1F_Text_Grunt3PostBattle:
	.string "MAXIE told us to make amends.\n"
	.string "This SPACE CENTER gave me a job.$"

MossdeepCity_SpaceCenter_1F_Text_Grunt1Intro:
	.string "TEAM MAGMA is history. These days\n"
	.string "I keep this SPACE CENTER safe!$"

MossdeepCity_SpaceCenter_1F_Text_Grunt1Defeat:
	.string "Grrr. Not good enough yet.$"

MossdeepCity_SpaceCenter_1F_Text_Grunt1PostBattle:
	.string "Guard duty beats grunt work.\n"
	.string "I won't complain.$"

MossdeepCity_SpaceCenter_1F_Text_Grunt4Intro:
	.string "I used to chase these satellites\n"
	.string "for TEAM MAGMA.\p"
	.string "Now I'm paid to protect them!$"

MossdeepCity_SpaceCenter_1F_Text_Grunt4Defeat:
	.string "Okay, okay. I'm still learning.$"

MossdeepCity_SpaceCenter_1F_Text_Grunt4PostBattle:
	.string "COURTNEY upstairs keeps our old\n"
	.string "crew together. Go say hello.$"

MossdeepCity_SpaceCenter_1F_Text_Grunt2Intro:
	.string "The boss upstairs trusts me with\n"
	.string "this door. I'll keep it safe!$"

MossdeepCity_SpaceCenter_1F_Text_Grunt2Defeat:
	.string "Ack! Ack! Aaack!$"

MossdeepCity_SpaceCenter_1F_Text_RocketLaunchCounter:
	.string "Welcome to the MOSSDEEP SPACE\n"
	.string "CENTER!\p"
	.string "Our rocket launches have gone safely\n"
	.string "ever since the trouble ended.\p"
	.string "The next launch is being prepared!$"

MossdeepCity_SpaceCenter_1F_Text_Scientist:
	.string "A rocket launch demands perfection.\n"
	.string "Not even a 1% margin of error is\l"
	.string "allowed.\p"
	.string "Even if it's 99% okay, the whole\n"
	.string "thing is useless if 1% happens to be\l"
	.string "no good.\p"
	.string "Despite that, we never stop trying.\n"
	.string "Why? It's a dream that never ends.$"

MossdeepCity_SpaceCenter_1F_Text_SunStoneManIntro:
	.string "I was taking a stroll down the beach\n"
	.string "when I found this.\p"
	.string "It's not anything I need, so you can\n"
	.string "have it.$"

MossdeepCity_SpaceCenter_1F_Text_SunStoneManDone:
	.string "I took a stroll on the beach again\n"
	.string "today.\l"
	.string "It's lovely now that TEAM MAGMA is\l"
	.string "gone.$"

MossdeepCity_SpaceCenter_1F_Text_SunStoneManNoRoom:
	.string "Oh, your BAG is full.\p"
	.string "Come back when you have room.$"

MossdeepCity_SpaceCenter_1F_Text_OldMan:
	.string "A giant chunk of metal bursts\n"
	.string "through the skies and flies into\l"
	.string "space...\p"
	.string "It boggles my mind!$"

MossdeepCity_SpaceCenter_1F_Text_Woman:
	.string "Some people claim that POKéMON came\n"
	.string "from space. Could it be true?$"
