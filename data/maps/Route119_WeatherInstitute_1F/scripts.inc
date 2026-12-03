Route119_WeatherInstitute_1F_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, HR1_WeatherInstitute_OnTransition
	.byte 0

Route119_WeatherInstitute_1F_EventScript_LittleBoy::
	msgbox Route119_WeatherInstitute_1F_Text_LittleBoy, MSGBOX_NPC
	end

Route119_WeatherInstitute_1F_EventScript_SignStub0::
	msgbox Route119_WeatherInstitute_1F_Text_SignStub0, MSGBOX_SIGN
	end

Route119_WeatherInstitute_1F_EventScript_SignStub1::
	msgbox Route119_WeatherInstitute_1F_Text_SignStub1, MSGBOX_SIGN
	end

Route119_WeatherInstitute_1F_EventScript_SignStub2::
	msgbox Route119_WeatherInstitute_1F_Text_SignStub2, MSGBOX_SIGN
	end

Route119_WeatherInstitute_1F_EventScript_SignStub3::
	msgbox Route119_WeatherInstitute_1F_Text_SignStub3, MSGBOX_SIGN
	end

Route119_WeatherInstitute_1F_EventScript_Grunt1::
	trainerbattle_single TRAINER_HR_GRUNT_WEATHER_INST_1, Route119_WeatherInstitute_1F_Text_Grunt1Intro, Route119_WeatherInstitute_1F_Text_Grunt1Defeat
	msgbox Route119_WeatherInstitute_1F_Text_Grunt1PostBattle, MSGBOX_AUTOCLOSE
	end

Route119_WeatherInstitute_1F_EventScript_Grunt4::
	trainerbattle_single TRAINER_HR_GRUNT_WEATHER_INST_4, Route119_WeatherInstitute_1F_Text_Grunt4Intro, Route119_WeatherInstitute_1F_Text_Grunt4Defeat
	msgbox Route119_WeatherInstitute_1F_Text_Grunt4PostBattle, MSGBOX_AUTOCLOSE
	end

Route119_WeatherInstitute_1F_Text_Grunt1Intro:
	.string "I used to be TEAM AQUA. Now the\n"
	.string "INSTITUTE gives me honest work.\p"
	.string "Want to see what I learned?$"

Route119_WeatherInstitute_1F_Text_Grunt1Defeat:
	.string "Blast it. Beaten by a CHAMPION.$"

Route119_WeatherInstitute_1F_Text_Grunt1PostBattle:
	.string "Our old BOSS is retired. I'm just\n"
	.string "trying to earn a decent living.$"

Route119_WeatherInstitute_1F_Text_Grunt4Intro:
	.string "Huh? A visitor?\n"
	.string "I'm on a break from lab duty.\p"
	.string "Fancy a battle?$"

Route119_WeatherInstitute_1F_Text_Grunt4Defeat:
	.string "Huh?\n"
	.string "I lost?!$"

Route119_WeatherInstitute_1F_Text_Grunt4PostBattle:
	.string "Oh, no. I'll catch an earful for\n"
	.string "losing to a visitor.\p"
	.string "I should just take a nap in the bed.$"

Route119_WeatherInstitute_1F_Text_LittleBoy:
	.string "Wow, you're really strong!\p"
	.string "I wish I could be a POKéMON TRAINER\n"
	.string "like you!$"

Route119_WeatherInstitute_1F_Text_SignStub0:
	.string "A bed is tucked in the corner.\p"
	.string "It looks very comfortable.$"

Route119_WeatherInstitute_1F_Text_SignStub1:
	.string "A neatly made bed.\p"
	.string "The sheets smell fresh.$"

Route119_WeatherInstitute_1F_Text_SignStub2:
	.string "A bed for the researchers.\p"
	.string "Someone left a pillow dented.$"

Route119_WeatherInstitute_1F_Text_SignStub3:
	.string "A bed with a blanket folded on top.\p"
	.string "It's quiet here.$"
