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
	.string "As promised, we've come to\n"
	.string "access your satellites!$"

MossdeepCity_SpaceCenter_1F_Text_Grunt3Defeat:
	.string "Ran out of power...$"

MossdeepCity_SpaceCenter_1F_Text_Grunt3PostBattle:
	.string "Don't think you're on a roll just\n"
	.string "because you've beaten me!$"

MossdeepCity_SpaceCenter_1F_Text_Grunt1Intro:
	.string "We gave you fair warning!\n"
	.string "There's nothing sneaky about us!$"

MossdeepCity_SpaceCenter_1F_Text_Grunt1Defeat:
	.string "Grrr...\n"
	.string "We should've used sneaky treachery...$"

MossdeepCity_SpaceCenter_1F_Text_Grunt1PostBattle:
	.string "Okay, I get it already! The next time,\n"
	.string "we'll come unannounced.$"

MossdeepCity_SpaceCenter_1F_Text_Grunt4Intro:
	.string "The SPACE CENTER's satellites...\n"
	.string "that's what we're after.\p"
	.string "We'll use them, no matter what!$"

MossdeepCity_SpaceCenter_1F_Text_Grunt4Defeat:
	.string "Please, let us use them?\n"
	.string "Even just for a moment!$"

MossdeepCity_SpaceCenter_1F_Text_Grunt4PostBattle:
	.string "What are we going to do with\n"
	.string "the satellite systems?\p"
	.string "How would I know?\n"
	.string "Ask our leader upstairs!$"

MossdeepCity_SpaceCenter_1F_Text_Grunt2Intro:
	.string "Our leader said no one, but no one,\n"
	.string "gets past me!$"

MossdeepCity_SpaceCenter_1F_Text_Grunt2Defeat:
	.string "Ack! Ack! Aaack!$"
