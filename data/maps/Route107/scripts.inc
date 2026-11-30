Route107_MapScripts::
	.byte 0

Route107_EventScript_Darrin::
	trainerbattle_single TRAINER_HR_DARRIN, Route107_Text_DarrinIntro, Route107_Text_DarrinDefeated
	msgbox Route107_Text_DarrinPostBattle, MSGBOX_AUTOCLOSE
	end

Route107_EventScript_Tony::
	trainerbattle_single TRAINER_HR_TONY_1, Route107_Text_TonyIntro, Route107_Text_TonyDefeated
	msgbox Route107_Text_TonyPostBattle, MSGBOX_AUTOCLOSE
	end

Route107_EventScript_Denise::
	trainerbattle_single TRAINER_HR_DENISE, Route107_Text_DeniseIntro, Route107_Text_DeniseDefeated
	msgbox Route107_Text_DenisePostBattle, MSGBOX_AUTOCLOSE
	end

Route107_EventScript_Beth::
	trainerbattle_single TRAINER_HR_BETH, Route107_Text_BethIntro, Route107_Text_BethDefeated
	msgbox Route107_Text_BethPostBattle, MSGBOX_AUTOCLOSE
	end

Route107_EventScript_Lisa::
	trainerbattle_double TRAINER_HR_LISA_AND_RAY, Route107_Text_LisaIntro, Route107_Text_LisaDefeated, Route107_Text_LisaNotEnoughPokemon
	msgbox Route107_Text_LisaPostBattle, MSGBOX_AUTOCLOSE
	end

Route107_EventScript_Ray::
	trainerbattle_double TRAINER_HR_LISA_AND_RAY, Route107_Text_RayIntro, Route107_Text_RayDefeated, Route107_Text_RayNotEnoughPokemon
	msgbox Route107_Text_RayPostBattle, MSGBOX_AUTOCLOSE
	end

Route107_EventScript_Camron::
	trainerbattle_single TRAINER_HR_CAMRON, Route107_Text_CamronIntro, Route107_Text_CamronDefeated
	msgbox Route107_Text_CamronPostBattle, MSGBOX_AUTOCLOSE
	end

Route107_Text_DarrinIntro:
	.string "Yawn...\p"
	.string "I must have drifted off to sleep while\n"
	.string "I was drifting in the waves.$"

Route107_Text_DarrinDefeated:
	.string "Ahaha, I lost...\n"
	.string "I'll take a snooze, I think...$"

Route107_Text_DarrinPostBattle:
	.string "Floating and being rocked by\n"
	.string "the waves--it's like sleeping in\l"
	.string "a plush, comfy bed.$"

Route107_Text_TonyIntro:
	.string "The sea is like my backyard.\n"
	.string "Let's battle!$"

Route107_Text_TonyDefeated:
	.string "I lost on my home field...\n"
	.string "I'm in shock!$"

Route107_Text_TonyPostBattle:
	.string "I swim the seas with a heart full of\n"
	.string "dreams...\p"
	.string "It's a song!\n"
	.string "Anyways, I'm swimming some more.$"

Route107_Text_DeniseIntro:
	.string "Do you know a little town called\n"
	.string "DEWFORD?$"

Route107_Text_DeniseDefeated:
	.string "I hate this!$"

Route107_Text_DenisePostBattle:
	.string "A weird saying is getting really\n"
	.string "trendy at DEWFORD HALL.$"

Route107_Text_BethIntro:
	.string "Did you want to battle me?\n"
	.string "Sure, I'll go with you!$"

Route107_Text_BethDefeated:
	.string "I wasn't good enough for you.$"

Route107_Text_BethPostBattle:
	.string "I think you're going to keep getting\n"
	.string "better. I'll go for it, too!$"

Route107_Text_LisaIntro:
	.string "LISA: We challenge you as a sister\n"
	.string "and brother!$"

Route107_Text_LisaDefeated:
	.string "LISA: Awesome.\n"
	.string "You're in a different class of tough.$"

Route107_Text_LisaPostBattle:
	.string "LISA: Do you have any friends who\n"
	.string "would go to the beach with you?$"

Route107_Text_LisaNotEnoughPokemon:
	.string "LISA: If you want to battle with us,\n"
	.string "bring more POKéMON.$"

Route107_Text_RayIntro:
	.string "RAY: We always battle POKéMON,\n"
	.string "me and my sister.\p"
	.string "I always lose, but we can beat you\n"
	.string "2-on-2!$"

Route107_Text_RayDefeated:
	.string "RAY: Wowee, you're at a higher level\n"
	.string "than us!$"

Route107_Text_RayPostBattle:
	.string "RAY: My sister gave me my POKéMON.\n"
	.string "I raised it, and now it's my important\l"
	.string "partner!$"

Route107_Text_RayNotEnoughPokemon:
	.string "RAY: If you want to battle us,\n"
	.string "go bring some more POKéMON!$"

Route107_Text_CamronIntro:
	.string "I'm in the middle of a triathlon,\n"
	.string "but I'm nowhere near tired!$"

Route107_Text_CamronDefeated:
	.string "That exhausted me...$"

Route107_Text_CamronPostBattle:
	.string "I still have swimming and running left\n"
	.string "to do after this.\p"
	.string "Am I going to be okay?$"
