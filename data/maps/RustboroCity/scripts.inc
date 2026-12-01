RustboroCity_MapScripts::
	.byte 0

RustboroCity_EventScript_Woman::
	msgbox RustboroCity_Text_GymLeaderIsntEasyWithFire, MSGBOX_NPC
	end

RustboroCity_EventScript_FatMan::
	msgbox RustboroCity_Text_FatMan, MSGBOX_NPC
	end

RustboroCity_EventScript_NinjaBoy::
	msgbox RustboroCity_Text_CatchRarePokemonIfIGoToSchool, MSGBOX_SIGN
	end

RustboroCity_EventScript_Twin::
	msgbox RustboroCity_Text_WowYouHavePokemon, MSGBOX_NPC
	end

RustboroCity_EventScript_Boy2::
	msgbox RustboroCity_Text_Boy2, MSGBOX_NPC
	end

RustboroCity_EventScript_Man1::
	msgbox RustboroCity_Text_Man1, MSGBOX_NPC
	end

RustboroCity_EventScript_LittleBoy::
	msgbox RustboroCity_Text_LittleBoy, MSGBOX_NPC
	end

RustboroCity_EventScript_LittleGirl::
	msgbox RustboroCity_Text_LittleGirl, MSGBOX_NPC
	end

RustboroCity_EventScript_DevonEmployee2::
	msgbox RustboroCity_Text_YoureNewAroundHere, MSGBOX_DEFAULT
	end

RustboroCity_EventScript_Item11::
	finditem ITEM_X_DEFEND
	end

RustboroCity_EventScript_Man2::
	msgbox RustboroCity_Text_TradePokemonGrowFast, MSGBOX_DEFAULT
	end

RustboroCity_EventScript_Boy1::
	msgbox RustboroCity_Text_YouCanHave2On2Battle, MSGBOX_NPC
	end

RustboroCity_EventScript_GymSign::
	msgbox RustboroCity_Text_GymSign, MSGBOX_SIGN
	end

RustboroCity_EventScript_TrainersSchoolSign::
	msgbox RustboroCity_Text_TrainersSchoolSign, MSGBOX_SIGN
	end

RustboroCity_EventScript_CitySign::
	msgbox RustboroCity_Text_CitySign, MSGBOX_SIGN
	end

RustboroCity_EventScript_DevonCorpSign::
	msgbox RustboroCity_Text_DevonCorpSign, MSGBOX_SIGN
	end

RustboroCity_EventScript_TunnelSign::
	msgbox RustboroCity_Text_TunnelNearingCompletion, MSGBOX_SIGN
	end

RustboroCity_EventScript_CuttersHouseSign::
	msgbox RustboroCity_Text_CuttersHouse, MSGBOX_SIGN
	end

RustboroCity_Text_GymLeaderIsntEasyWithFire:
	.string "I challenged the GYM LEADER, but…\p"
	.string "It's not going to be easy winning\n"
	.string "with my FIRE-type POKéMON…\p"
	.string "FIRE-type POKéMON don't match up\n"
	.string "well against ROCK-type POKéMON…$"

RustboroCity_Text_CatchRarePokemonIfIGoToSchool:
	.string "POKéMON TRAINER'S SCHOOL!\p"
	.string "If I go to this school, will I be\n"
	.string "able to catch rare POKéMON easily?$"

RustboroCity_Text_WowYouHavePokemon:
	.string "Wow, you have POKéMON with you,\n"
	.string "too.\p"
	.string "When I get bigger, I'm going to go\n"
	.string "places with POKéMON, too.$"

RustboroCity_Text_YoureNewAroundHere:
	.string "Oh? Who might you be? You're a\n"
	.string "new face around these parts.\p"
	.string "Have you just transferred into the\n"
	.string "POKéMON TRAINER'S SCHOOL?$"

RustboroCity_Text_TradePokemonGrowFast:
	.string "A POKéMON you get in a trade from\n"
	.string "someone grows fast.\p"
	.string "But if you don't have certain GYM\n"
	.string "BADGES, it may not obey you…$"

RustboroCity_Text_YouCanHave2On2Battle:
	.string "Did you know this?\p"
	.string "You can have a 2-on-2 battle even\n"
	.string "if you're not with another TRAINER.\p"
	.string "If you catch the eyes of two\n"
	.string "TRAINERS when you have two or more\l"
	.string "POKéMON, they'll both challenge\l"
	.string "you.\p"
	.string "Don't you think it'd be cool if you\n"
	.string "could beat two TRAINERS by\l"
	.string "yourself?$"

RustboroCity_Text_GymSign:
	.string "RUSTBORO CITY POKéMON GYM\n"
	.string "LEADER: ROXANNE\p"
	.string "“The ROCK-loving honors student!”$"

RustboroCity_Text_TrainersSchoolSign:
	.string "POKéMON TRAINER'S SCHOOL\p"
	.string "“We'll teach you anything about\n"
	.string "POKéMON!”$"

RustboroCity_Text_CitySign:
	.string "RUSTBORO CITY\p"
	.string "“The city probing the integration of\n"
	.string "nature and science.”$"

RustboroCity_Text_DevonCorpSign:
	.string "DEVON CORPORATION\p"
	.string "“For all your living needs, we make\n"
	.string "it all.”$"

RustboroCity_Text_TunnelNearingCompletion:
	.string "“Timesaving tunnel nearing\n"
	.string "completion!”\p"
	.string "…Is what it says on the sign, but\n"
	.string "there's also a big “X” splashed\l"
	.string "across it in red paint…$"

RustboroCity_Text_CuttersHouse:
	.string "CUTTER'S HOUSE$"

RustboroCity_Text_FatMan:
	.string "The DEVON CORPORATION...\n"
	.string "We all just shorten it to DEVON.\p"
	.string "That company makes all sorts of\n"
	.string "convenient products.$"

RustboroCity_Text_Boy2:
	.string "The old sailor MR. BRINEY lives in\n"
	.string "a cottage by the sea.\p"
	.string "He goes for walks in the tunnel\n"
	.string "every so often.$"

RustboroCity_Text_Man1:
	.string "The GYM LEADER here, ROXANNE, uses\n"
	.string "ROCK-type POKéMON.\p"
	.string "Even a seasoned TRAINER like you\n"
	.string "should respect her.\p"
	.string "A strong BADGE is worth the effort.$"

RustboroCity_Text_LittleBoy:
	.string "If a POKéMON gains experience in\n"
	.string "battles, it can sometimes change in\l"
	.string "the way it looks.$"

RustboroCity_Text_LittleGirl:
	.string "A POKéMON changes shape?\n"
	.string "If one did that, I would be shocked!$"
