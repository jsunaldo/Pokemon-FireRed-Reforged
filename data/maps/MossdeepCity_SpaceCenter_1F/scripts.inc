MossdeepCity_SpaceCenter_1F_MapScripts::
	.byte 0

MossdeepCity_SpaceCenter_1F_EventScript_RocketLaunchCounter::
	msgbox Hoenn_Text_NpcStub, MSGBOX_NPC
	end

MossdeepCity_SpaceCenter_1F_EventScript_Scientist::
	msgbox Hoenn_Text_NpcStub, MSGBOX_NPC
	end

MossdeepCity_SpaceCenter_1F_EventScript_SunStoneMan::
	msgbox Hoenn_Text_NpcStub, MSGBOX_NPC
	end

MossdeepCity_SpaceCenter_1F_EventScript_OldMan::
	msgbox Hoenn_Text_NpcStub, MSGBOX_NPC
	end

MossdeepCity_SpaceCenter_1F_EventScript_Woman::
	msgbox Hoenn_Text_NpcStub, MSGBOX_NPC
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
