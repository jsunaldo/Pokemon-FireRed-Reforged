Route114_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, HoennJirachi_OnTransition_Route114
	.byte 0

Route114_EventScript_Item8::
	finditem ITEM_RARE_CANDY
	end

Route114_EventScript_Item9::
	finditem ITEM_PROTEIN
	end

Route114_EventScript_RoarGentleman::
	lock
	faceplayer
	goto_if_set FLAG_HNPC_ROUTE114_ROARGENTLEMAN, Route114_EventScript_RoarGentleman_Done
	msgbox Route114_Text_RoarGentlemanIntro, MSGBOX_DEFAULT
	checkitemspace ITEM_TM05_ROAR, 1
	goto_if_eq VAR_RESULT, FALSE, Route114_EventScript_RoarGentleman_NoRoom
	giveitem ITEM_TM05_ROAR, 1
	setflag FLAG_HNPC_ROUTE114_ROARGENTLEMAN
	release
	end

Route114_EventScript_RoarGentleman_Done::
	msgbox Route114_Text_RoarGentlemanDone, MSGBOX_DEFAULT
	release
	end

Route114_EventScript_RoarGentleman_NoRoom::
	msgbox Route114_Text_RoarGentlemanNoRoom, MSGBOX_DEFAULT
	release
	end

Route114_EventScript_Man::
	lock
	faceplayer
	goto_if_set FLAG_HNPC_ROUTE114_MAN, Route114_EventScript_Man_Done
	msgbox Route114_Text_ManIntro, MSGBOX_DEFAULT
	checkitemspace ITEM_PERSIM_BERRY, 1
	goto_if_eq VAR_RESULT, FALSE, Route114_EventScript_Man_NoRoom
	giveitem ITEM_PERSIM_BERRY, 1
	setflag FLAG_HNPC_ROUTE114_MAN
	release
	end

Route114_EventScript_Man_Done::
	msgbox Route114_Text_ManDone, MSGBOX_DEFAULT
	release
	end

Route114_EventScript_Man_NoRoom::
	msgbox Route114_Text_ManNoRoom, MSGBOX_DEFAULT
	release
	end

Route114_EventScript_Item25::
	finditem ITEM_ENERGY_POWDER
	end

Route114_EventScript_MeteorFallsSign::
	msgbox Route114_Text_MeteorFallsSign, MSGBOX_SIGN
	end

Route114_EventScript_FossilManiacsHouseSign::
	msgbox Route114_Text_FossilManiacsHouseSign, MSGBOX_SIGN
	end

Route114_EventScript_LanettesHouseSign::
	msgbox Route114_Text_LanettesHouse, MSGBOX_SIGN
	end

Route114_Text_MeteorFallsSign:
	.string "METEOR FALLS\n"
	.string "RUSTBORO CITY THROUGH HERE$"

Route114_Text_FossilManiacsHouseSign:
	.string "FOSSIL MANIAC'S HOUSE\n"
	.string "“Fossils gratefully accepted!”$"

Route114_Text_LanettesHouse:
	.string "LANETTE'S HOUSE$"

Route114_EventScript_Lenny::
	trainerbattle_single TRAINER_HR_LENNY, Route114_Text_LennyIntro, Route114_Text_LennyDefeat
	msgbox Route114_Text_LennyPostBattle, MSGBOX_AUTOCLOSE
	end

Route114_EventScript_Lucas::
	trainerbattle_single TRAINER_HR_LUCAS_1, Route114_Text_LucasIntro, Route114_Text_LucasDefeat
	msgbox Route114_Text_LucasPostBattle, MSGBOX_AUTOCLOSE
	end

Route114_EventScript_Shane::
	trainerbattle_single TRAINER_HR_SHANE, Route114_Text_ShaneIntro, Route114_Text_ShaneDefeat
	msgbox Route114_Text_ShanePostBattle, MSGBOX_AUTOCLOSE
	end

Route114_EventScript_Nancy::
	trainerbattle_single TRAINER_HR_NANCY, Route114_Text_NancyIntro, Route114_Text_NancyDefeat
	msgbox Route114_Text_NancyPostBattle, MSGBOX_AUTOCLOSE
	end

Route114_EventScript_Steve::
	trainerbattle_single TRAINER_HR_STEVE_1, Route114_Text_SteveIntro, Route114_Text_SteveDefeat
	msgbox Route114_Text_StevePostBattle, MSGBOX_AUTOCLOSE
	end

Route114_EventScript_Nolan::
	trainerbattle_single TRAINER_HR_NOLAN, Route114_Text_NolanIntro, Route114_Text_NolanDefeat
	msgbox Route114_Text_NolanPostBattle, MSGBOX_AUTOCLOSE
	end

Route114_EventScript_Claude::
	trainerbattle_single TRAINER_HR_CLAUDE, Route114_Text_ClaudeIntro, Route114_Text_ClaudeDefeat
	msgbox Route114_Text_ClaudePostBattle, MSGBOX_AUTOCLOSE
	end

Route114_EventScript_Bernie::
	trainerbattle_single TRAINER_HR_BERNIE_1, Route114_Text_BernieIntro, Route114_Text_BernieDefeat
	msgbox Route114_Text_BerniePostBattle, MSGBOX_AUTOCLOSE
	end

Route114_EventScript_Ivy::
	trainerbattle_double TRAINER_HR_TYRA_AND_IVY, Route114_Text_IvyIntro, Route114_Text_IvyDefeat, Route114_Text_IvyNotEnoughMons
	msgbox Route114_Text_IvyPostBattle, MSGBOX_AUTOCLOSE
	end

Route114_EventScript_Tyra::
	trainerbattle_double TRAINER_HR_TYRA_AND_IVY, Route114_Text_TyraIntro, Route114_Text_TyraDefeat, Route114_Text_TyraNotEnoughMons
	msgbox Route114_Text_TyraPostBattle, MSGBOX_AUTOCLOSE
	end

Route114_EventScript_Charlotte::
	trainerbattle_single TRAINER_HR_CHARLOTTE, Route114_Text_CharlotteIntro, Route114_Text_CharlotteDefeat
	msgbox Route114_Text_CharlottePostBattle, MSGBOX_AUTOCLOSE
	end

Route114_EventScript_Angelina::
	trainerbattle_single TRAINER_HR_ANGELINA, Route114_Text_AngelinaIntro, Route114_Text_AngelinaDefeat
	msgbox Route114_Text_AngelinaPostBattle, MSGBOX_AUTOCLOSE
	end

Route114_EventScript_Kai::
	trainerbattle_single TRAINER_HR_KAI, Route114_Text_KaiIntro, Route114_Text_KaiDefeat
	msgbox Route114_Text_KaiPostBattle, MSGBOX_AUTOCLOSE
	end

Route114_Text_LennyIntro:
	.string "Yodelayhihoo!\p"
	.string "... ...\p"
	.string "You're supposed to shout\n"
	.string "“yodelayhihoo” since it doesn't\l"
	.string "echo here!$"

Route114_Text_LennyDefeat:
	.string "Yodelayhihoo!$"

Route114_Text_LennyPostBattle:
	.string "When I was a wee tyke, I believed\n"
	.string "there was someone copying me and\l"
	.string "shouting back, “Yodelayhihoo.”$"

Route114_Text_LucasIntro:
	.string "If you're not prepared, you\n"
	.string "shouldn't be up in the mountains!$"

Route114_Text_LucasDefeat:
	.string "The mountains are unforgiving...$"

Route114_Text_LucasPostBattle:
	.string "In the winter, mountains turn deadly\n"
	.string "with blizzards and avalanches.$"

Route114_Text_ShaneIntro:
	.string "Camping's fun! You can fish, roast\n"
	.string "marshmallows, and tell spooky\l"
	.string "stories!\p"
	.string "But the best of all are the POKéMON\n"
	.string "battles!$"

Route114_Text_ShaneDefeat:
	.string "Way too strong!$"

Route114_Text_ShanePostBattle:
	.string "I think it's great that I can go\n"
	.string "camping with my POKéMON.$"

Route114_Text_NancyIntro:
	.string "I need to exercise after a meal.\n"
	.string "Let's have a match!$"

Route114_Text_NancyDefeat:
	.string "Oh, no!$"

Route114_Text_NancyPostBattle:
	.string "I just had a tasty meal.\n"
	.string "I'm getting drowsy...$"

Route114_Text_SteveIntro:
	.string "Ufufufufufu...\n"
	.string "Want to battle against my POKéMON?$"

Route114_Text_SteveDefeat:
	.string "M-My POKéMON...$"

Route114_Text_StevePostBattle:
	.string "A big body that's all lumpy and\n"
	.string "hard, enormous horns, and vicious\l"
	.string "fangs...\p"
	.string "Ufufufufu...\n"
	.string "I wish I had a POKéMON like that...$"

Route114_Text_NolanIntro:
	.string "I like to fish. But I also like to\n"
	.string "battle!\p"
	.string "If anyone challenges me, I'm there,\n"
	.string "even if I'm fishing.$"

Route114_Text_NolanDefeat:
	.string "I like to battle, but that doesn't\n"
	.string "mean I'm good at it...$"

Route114_Text_NolanPostBattle:
	.string "This time I'll do it!\p"
	.string "I always think that, so I can't walk\n"
	.string "away from fishing or POKéMON.$"

Route114_Text_ClaudeIntro:
	.string "If we were fishing, you wouldn't\n"
	.string "stand a chance against me. So,\l"
	.string "bring on your POKéMON!$"

Route114_Text_ClaudeDefeat:
	.string "If we were fishing, I would've\n"
	.string "won...$"

Route114_Text_ClaudePostBattle:
	.string "I think I'll try my luck at landing\n"
	.string "a big one at METEOR FALLS.\p"
	.string "There has to be something in there.\n"
	.string "I just know it.$"

Route114_Text_BernieIntro:
	.string "If you're lighting a campfire,\n"
	.string "make sure you have water handy.$"

Route114_Text_BernieDefeat:
	.string "Thanks for dousing my fire!$"

Route114_Text_BerniePostBattle:
	.string "You really do have to be careful\n"
	.string "with any sort of fire in a forest.\p"
	.string "Don't ever underestimate the power\n"
	.string "of fire.$"

Route114_Text_IvyIntro:
	.string "IVY: Who taught you about POKéMON?$"

Route114_Text_IvyDefeat:
	.string "IVY: What an amazing battle style!$"

Route114_Text_IvyPostBattle:
	.string "IVY: I started training POKéMON\n"
	.string "because TYRA, my student mentor,\l"
	.string "taught me!$"

Route114_Text_IvyNotEnoughMons:
	.string "IVY: Do you only have one POKéMON?\n"
	.string "I think it must feel lonesome.$"

Route114_Text_TyraIntro:
	.string "TYRA: Well, sure. I'm in the mood\n"
	.string "for it. I'll teach you a little\l"
	.string "about POKéMON.$"

Route114_Text_TyraDefeat:
	.string "TYRA: What an amazing battle style!$"

Route114_Text_TyraPostBattle:
	.string "TYRA: I was teaching my junior IVY\n"
	.string "about POKéMON.$"

Route114_Text_TyraNotEnoughMons:
	.string "TYRA: Giggle... If you want to\n"
	.string "battle with us, just one POKéMON\l"
	.string "isn't enough!$"

Route114_Text_CharlotteIntro:
	.string "Me!\n"
	.string "I'm not just a pretty face!$"

Route114_Text_CharlotteDefeat:
	.string "That wasn't cute in the least!$"

Route114_Text_CharlottePostBattle:
	.string "I don't want a POKéMON that's\n"
	.string "just cute.\p"
	.string "I adore cute ones that have a quirk\n"
	.string "or two!$"

Route114_Text_AngelinaIntro:
	.string "Have you made your POKéMON evolve\n"
	.string "very much?$"

Route114_Text_AngelinaDefeat:
	.string "Oh, I see.\n"
	.string "That's good to know.$"

Route114_Text_AngelinaPostBattle:
	.string "Some POKéMON change so much when\n"
	.string "they evolve, it's startling!$"

Route114_Text_KaiIntro:
	.string "I landed a big one!\n"
	.string "A huge one, I tell you!$"

Route114_Text_KaiDefeat:
	.string "What was that about?\n"
	.string "Did mine lose in size?$"

Route114_Text_KaiPostBattle:
	.string "Okay!\n"
	.string "I'll just fish me a bigger one!$"

Route114_Text_RoarGentlemanIntro:
	.string "All my POKéMON does is ROAR...\n"
	.string "No one dares to come near me...\p"
	.string "Sigh... If you would, please take\n"
	.string "this TM away...$"

Route114_Text_RoarGentlemanDone:
	.string "TM05 contains ROAR.\n"
	.string "A ROAR sends POKéMON scurrying.$"

Route114_Text_RoarGentlemanNoRoom:
	.string "Oh, your BAG is full.\p"
	.string "Come back when you have room.$"

Route114_Text_ManIntro:
	.string "I love sharing BERRIES with friends.\n"
	.string "Please take this PERSIM BERRY.$"

Route114_Text_ManDone:
	.string "Sharing BERRIES makes them taste\n"
	.string "even better.$"

Route114_Text_ManNoRoom:
	.string "Oh, your BAG is full.\p"
	.string "Come back when you have room.$"
