Route106_MapScripts::
	.byte 0

Route106_EventScript_Item4::
	finditem ITEM_PROTEIN
	end

Route106_EventScript_TrainerTipsSign::
	msgbox Route106_Text_TrainerTips, MSGBOX_SIGN
	end

Route106_Text_TrainerTips:
	.string "TRAINER TIPS\p"
	.string "Advice on catching POKéMON with a\n"
	.string "ROD: Slow down, and press the A\l"
	.string "Button if you get a bite!\p"
	.string "You'll only need to press it once to\n"
	.string "know if it got away.$"

Route106_EventScript_Douglas::
	trainerbattle_single TRAINER_HR_DOUGLAS, Route106_Text_DouglasIntro, Route106_Text_DouglasDefeated
	msgbox Route106_Text_DouglasPostBattle, MSGBOX_AUTOCLOSE
	end

Route106_EventScript_Kyla::
	trainerbattle_single TRAINER_HR_KYLA, Route106_Text_KylaIntro, Route106_Text_KylaDefeated
	msgbox Route106_Text_KylaPostBattle, MSGBOX_AUTOCLOSE
	end

Route106_EventScript_Elliot::
	trainerbattle_single TRAINER_HR_ELLIOT_1, Route106_Text_ElliotIntro, Route106_Text_ElliotDefeated
	msgbox Route106_Text_ElliotPostBattle, MSGBOX_AUTOCLOSE
	end

Route106_EventScript_Ned::
	trainerbattle_single TRAINER_HR_NED, Route106_Text_NedIntro, Route106_Text_NedDefeated
	msgbox Route106_Text_NedPostBattle, MSGBOX_AUTOCLOSE
	end

Route106_EventScript_Tully::
	trainerbattle_single TRAINER_HR_TULLY, Route106_Text_TullyIntro, Route106_Text_TullyDefeated
	msgbox Route106_Text_TullyPostBattle, MSGBOX_AUTOCLOSE
	end

Route106_Text_DouglasIntro:
	.string "Hahahah! I'm a lousy runner, but in\n"
	.string "the water you can't catch me!$"

Route106_Text_DouglasDefeated:
	.string "I give up!$"

Route106_Text_DouglasPostBattle:
	.string "I wouldn't lose in a swim race...$"

Route106_Text_KylaIntro:
	.string "The sea is my backyard. I'm not\n"
	.string "going to take it easy because\l"
	.string "you're a kid!$"

Route106_Text_KylaDefeated:
	.string "Did you take it easy on me by any\n"
	.string "chance?$"

Route106_Text_KylaPostBattle:
	.string "Drifting along with the waves... I\n"
	.string "love it! Why don't you give it a\l"
	.string "try?$"

Route106_Text_ElliotIntro:
	.string "Which do you prefer, fishing in the\n"
	.string "sea or a stream?$"

Route106_Text_ElliotDefeated:
	.string "Like in deep-sea fishing, I lost\n"
	.string "spectacularly!$"

Route106_Text_ElliotPostBattle:
	.string "Fishing is the greatest whether it's\n"
	.string "in the sea or a stream.\l"
	.string "You agree with me, right?$"

Route106_Text_NedIntro:
	.string "What do people do if they need to\n"
	.string "go to a washroom?\p"
	.string "What if my ROD hooks a big one\n"
	.string "while I'm in the washroom? I just\l"
	.string "can't go...$"

Route106_Text_NedDefeated:
	.string "I lost because I'm trying to not go\n"
	.string "to the washroom...$"

Route106_Text_NedPostBattle:
	.string "Oh, no! I've got this feeling I'll\n"
	.string "hook a big one!$"

Route106_Text_TullyIntro:
	.string "The sea is full of mysteries...\n"
	.string "Will you be one of them?$"

Route106_Text_TullyDefeated:
	.string "Looks like you reeled me in...\n"
	.string "Hook, line, and sinker!$"

Route106_Text_TullyPostBattle:
	.string "Even the best fishermen lose a\n"
	.string "catch now and then. You’re a real\l"
	.string "challenge!$"
