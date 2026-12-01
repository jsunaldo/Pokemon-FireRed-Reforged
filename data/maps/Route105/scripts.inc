Route105_MapScripts::
	map_script MAP_SCRIPT_ON_LOAD, Route105_OnLoad_HLeg
	.byte 0

Route105_EventScript_Item4::
	finditem ITEM_IRON
	end

Route105_EventScript_Luis::
	trainerbattle_single TRAINER_HR_LUIS, Route105_Text_LuisIntro, Route105_Text_LuisDefeated
	msgbox Route105_Text_LuisPostBattle, MSGBOX_AUTOCLOSE
	end

Route105_EventScript_Dominik::
	trainerbattle_single TRAINER_HR_DOMINIK, Route105_Text_DominikIntro, Route105_Text_DominikDefeated
	msgbox Route105_Text_DominikPostBattle, MSGBOX_AUTOCLOSE
	end

Route105_EventScript_Beverly::
	trainerbattle_single TRAINER_HR_BEVERLY, Route105_Text_BeverlyIntro, Route105_Text_BeverlyDefeated
	msgbox Route105_Text_PostBattle, MSGBOX_AUTOCLOSE
	end

Route105_EventScript_Imani::
	trainerbattle_single TRAINER_HR_IMANI, Route105_Text_ImaniIntro, Route105_Text_ImaniDefeated
	msgbox Route105_Text_ImaniPostBattle, MSGBOX_AUTOCLOSE
	end

Route105_EventScript_Foster::
	trainerbattle_single TRAINER_HR_FOSTER, Route105_Text_FosterIntro, Route105_Text_FosterDefeated
	msgbox Route105_Text_FosterPostBattle, MSGBOX_AUTOCLOSE
	end

Route105_EventScript_Josue::
	trainerbattle_single TRAINER_HR_JOSUE, Route105_Text_JosueIntro, Route105_Text_JosueDefeated
	msgbox Route105_Text_JosuePostBattle, MSGBOX_AUTOCLOSE
	end

Route105_EventScript_Andres::
	trainerbattle_single TRAINER_HR_ANDRES_1, Route105_Text_AndresIntro, Route105_Text_AndresDefeated
	msgbox Route105_Text_AndresPostBattle, MSGBOX_AUTOCLOSE
	end

Route105_Text_LuisIntro:
	.string "Whew! I was worried that a kid was\n"
	.string "drowning when I saw you.\p"
	.string "You seem to be okay, so what do you\n"
	.string "say to a battle?$"

Route105_Text_LuisDefeated:
	.string "Glub... Glub...$"

Route105_Text_LuisPostBattle:
	.string "If you are drowning, the signal is to\n"
	.string "wave one arm toward the beach.$"

Route105_Text_DominikIntro:
	.string "Swimming the deep blue sea...\n"
	.string "It feels the greatest!$"

Route105_Text_DominikDefeated:
	.string "I lost...\n"
	.string "Now I'm feeling blue...$"

Route105_Text_DominikPostBattle:
	.string "Why is the sea blue?\p"
	.string "I learned about that at the MUSEUM\n"
	.string "in SLATEPORT, but I forgot.$"

Route105_Text_BeverlyIntro:
	.string "My body feels lighter in the water.\n"
	.string "It's as if I've gotten slimmer!$"

Route105_Text_BeverlyDefeated:
	.string "I'm floating...$"

Route105_Text_PostBattle:
	.string "Your body weight is reduced to just\n"
	.string "one tenth in the water.\p"
	.string "That would make me... Whoops! I'm\n"
	.string "not telling you my weight!$"

Route105_Text_ImaniIntro:
	.string "The blue, blue sky...\n"
	.string "The vast sea...\l"
	.string "It's so peaceful...$"

Route105_Text_ImaniDefeated:
	.string "I lost while I was lounging!$"

Route105_Text_ImaniPostBattle:
	.string "I want to be told I'm relaxing to\n"
	.string "be with. Giggle.$"

Route105_Text_FosterIntro:
	.string "There's supposed to be a mystical\n"
	.string "rock around here.\l"
	.string "Do you know anything about it?$"

Route105_Text_FosterDefeated:
	.string "I was thinking too much about that\n"
	.string "rock, while my POKéMON remained\l"
	.string "weak...$"

Route105_Text_FosterPostBattle:
	.string "I can spend hours and hours staring\n"
	.string "at a nice rock without growing bored.$"

Route105_Text_JosueIntro:
	.string "I'm exhausted from swimming.\n"
	.string "I'm just not used to it.\p"
	.string "I need a battle for a change of\n"
	.string "pace!$"

Route105_Text_JosueDefeated:
	.string "I lost because I battled at sea.$"

Route105_Text_JosuePostBattle:
	.string "Yeah, for me, the sky is a much\n"
	.string "better match than the sea.$"

Route105_Text_AndresIntro:
	.string "I'm convinced that the sea keeps\n"
	.string "secrets from us.$"

Route105_Text_AndresDefeated:
	.string "Yes...\n"
	.string "I am no good at battling...$"

Route105_Text_AndresPostBattle:
	.string "I'm sure there are many secrets to\n"
	.string "be discovered in the world's seas.\p"
	.string "I mean to find them all!$"

Route105_OnLoad_HLeg::
	call_if_unset FLAG_HLEG_DOORS_OPENED, Route105_EventScript_HLegCloseRegiEntrance
	end

Route105_EventScript_HLegCloseRegiEntrance::
	setmetatile 9, 19, METATILE_Hoenn_General_RockWall_RockBase, TRUE
	setmetatile 9, 20, METATILE_Hoenn_General_RockWall_SandBase, TRUE
	return
