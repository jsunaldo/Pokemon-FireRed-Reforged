Route110_TrickHousePuzzle1_MapScripts::
	.byte 0

Route110_TrickHousePuzzle1_EventScript_Item12::
	finditem ITEM_ORANGE_MAIL
	end

Route110_TrickHousePuzzle1_EventScript_SignStub0::
	msgbox Route110_TrickHousePuzzle1_Text_SignStub0, MSGBOX_SIGN
	end

Route110_TrickHousePuzzle1_EventScript_Sally::
	trainerbattle_single TRAINER_HR_SALLY, Route110_TrickHousePuzzle1_Text_SallyIntro, Route110_TrickHousePuzzle1_Text_SallyDefeat
	msgbox Route110_TrickHousePuzzle1_Text_SallyPostBattle, MSGBOX_AUTOCLOSE
	end

Route110_TrickHousePuzzle1_EventScript_Eddie::
	trainerbattle_single TRAINER_HR_EDDIE, Route110_TrickHousePuzzle1_Text_EddieIntro, Route110_TrickHousePuzzle1_Text_EddieDefeat
	msgbox Route110_TrickHousePuzzle1_Text_EddiePostBattle, MSGBOX_AUTOCLOSE
	end

Route110_TrickHousePuzzle1_EventScript_Robin::
	trainerbattle_single TRAINER_HR_ROBIN, Route110_TrickHousePuzzle1_Text_RobinIntro, Route110_TrickHousePuzzle1_Text_RobinDefeat
	msgbox Route110_TrickHousePuzzle1_Text_RobinPostBattle, MSGBOX_AUTOCLOSE
	end

Route110_TrickHousePuzzle1_Text_SallyIntro:
	.string "I'll hack and slash my way to\n"
	.string "victory with the MACHETE we just\l"
	.string "got!$"

Route110_TrickHousePuzzle1_Text_SallyDefeat:
	.string "Why are you so serious?$"

Route110_TrickHousePuzzle1_Text_SallyPostBattle:
	.string "I never get tired of hacking\n"
	.string "and slashing!$"

Route110_TrickHousePuzzle1_Text_EddieIntro:
	.string "I wandered into this weird house\n"
	.string "by accident...$"

Route110_TrickHousePuzzle1_Text_EddieDefeat:
	.string "And now I've lost...$"

Route110_TrickHousePuzzle1_Text_EddiePostBattle:
	.string "I lost my way, I lost a battle, and I'm\n"
	.string "now even more lost... I can't get out...$"

Route110_TrickHousePuzzle1_Text_RobinIntro:
	.string "Just who is the TRICK MASTER?$"

Route110_TrickHousePuzzle1_Text_RobinDefeat:
	.string "I lost while I was lost in thought!$"

Route110_TrickHousePuzzle1_Text_RobinPostBattle:
	.string "You're strong!\n"
	.string "Just who are you?$"

Route110_TrickHousePuzzle1_Text_SignStub0:
	.string "A scroll hangs on the wall.\p"
	.string "The writing is too faded to read.$"
