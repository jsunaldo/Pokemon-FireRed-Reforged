Route119_WeatherInstitute_2F_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, HR1_WeatherInstitute_OnTransition
	.byte 0

Route119_WeatherInstitute_2F_EventScript_WeatherScientist::
	msgbox Route119_WeatherInstitute_2F_Text_WeatherScientist, MSGBOX_NPC
	end

Route119_WeatherInstitute_2F_EventScript_Grunt2::
	trainerbattle_single TRAINER_HR_GRUNT_WEATHER_INST_2, Route119_WeatherInstitute_2F_Text_Grunt2Intro, Route119_WeatherInstitute_2F_Text_Grunt2Defeat
	msgbox Route119_WeatherInstitute_2F_Text_Grunt2PostBattle, MSGBOX_AUTOCLOSE
	end

Route119_WeatherInstitute_2F_EventScript_Grunt3::
	trainerbattle_single TRAINER_HR_GRUNT_WEATHER_INST_3, Route119_WeatherInstitute_2F_Text_Grunt3Intro, Route119_WeatherInstitute_2F_Text_Grunt3Defeat
	msgbox Route119_WeatherInstitute_2F_Text_Grunt3PostBattle, MSGBOX_AUTOCLOSE
	end

Route119_WeatherInstitute_2F_EventScript_Shelly::
	trainerbattle_single TRAINER_HR_SHELLY_WEATHER_INSTITUTE, Route119_WeatherInstitute_2F_Text_ShellyIntro, Route119_WeatherInstitute_2F_Text_ShellyDefeat
	msgbox Route119_WeatherInstitute_2F_Text_ShellyPostBattle, MSGBOX_AUTOCLOSE
	end

Route119_WeatherInstitute_2F_EventScript_Grunt5::
	trainerbattle_single TRAINER_HR_GRUNT_WEATHER_INST_5, Route119_WeatherInstitute_2F_Text_Grunt5Intro, Route119_WeatherInstitute_2F_Text_Grunt5Defeat
	msgbox Route119_WeatherInstitute_2F_Text_Grunt5PostBattle, MSGBOX_AUTOCLOSE
	end

Route119_WeatherInstitute_2F_Text_Grunt2Intro:
	.string "The INSTITUTE made POKéMON tied to\n"
	.string "the weather. I once wanted them\l"
	.string "for TEAM AQUA. Not anymore.$"

Route119_WeatherInstitute_2F_Text_Grunt2Defeat:
	.string "My old plan is long over.$"

Route119_WeatherInstitute_2F_Text_Grunt2PostBattle:
	.string "We wanted to control the weather.\n"
	.string "Now I just study it. Please\l"
	.string "forget I ever said that.$"

Route119_WeatherInstitute_2F_Text_Grunt3Intro:
	.string "We were TEAM AQUA, turning up\n"
	.string "wherever something rare was found.\p"
	.string "Not any more!$"

Route119_WeatherInstitute_2F_Text_Grunt3Defeat:
	.string "You got me!$"

Route119_WeatherInstitute_2F_Text_Grunt3PostBattle:
	.string "ARCHIE called it off, and I'm\n"
	.string "still figuring out what's next.$"

Route119_WeatherInstitute_2F_Text_ShellyIntro:
	.string "Ahahahaha!\p"
	.string "TEAM AQUA is finished, but I still\n"
	.string "love a good fight.\p"
	.string "You're so cute, you're disgusting!\n"
	.string "Let's go, kiddy!$"

Route119_WeatherInstitute_2F_Text_ShellyDefeat:
	.string "Ahahahaha!\n"
	.string "You're disgustingly strong!$"

Route119_WeatherInstitute_2F_Text_ShellyPostBattle:
	.string "TEAM AQUA is gone, TEAM MAGMA is\n"
	.string "gone, and now you've beaten me.\p"
	.string "Honestly, I feel lighter.$"

Route119_WeatherInstitute_2F_Text_Grunt5Intro:
	.string "Here for the weather POKéMON?\n"
	.string "We tried to take it once.\p"
	.string "That was wrong. Let's battle!$"

Route119_WeatherInstitute_2F_Text_Grunt5Defeat:
	.string "Oh, will you look at my POKéMON?$"

Route119_WeatherInstitute_2F_Text_Grunt5PostBattle:
	.string "What we really wanted was never\n"
	.string "in here. I know that now.$"

Route119_WeatherInstitute_2F_Text_WeatherScientist:
	.string "Thanks to you, we're safe!\p"
	.string "We study how weather changes the\n"
	.string "world around us.$"
