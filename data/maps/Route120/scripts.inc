Route120_MapScripts::
	map_script MAP_SCRIPT_ON_LOAD, Route120_OnLoad_HLeg
	map_script MAP_SCRIPT_ON_RESUME, HR1_KecleonOnResume
	map_script MAP_SCRIPT_ON_TRANSITION, HR1_Route120_OnTransition
	.byte 0

Route120_EventScript_Item15::
	finditem ITEM_NUGGET
	end

Route120_EventScript_Item21::
	finditem ITEM_FULL_HEAL
	end

Route120_EventScript_BerryBeauty::
	lock
	faceplayer
	goto_if_set FLAG_HNPC_ROUTE120_BERRYBEAUTY, Route120_EventScript_BerryBeauty_Done
	msgbox Route120_Text_BerryBeautyIntro, MSGBOX_DEFAULT
	checkitemspace ITEM_WIKI_BERRY, 1
	goto_if_eq VAR_RESULT, FALSE, Route120_EventScript_BerryBeauty_NoRoom
	giveitem ITEM_WIKI_BERRY, 1
	setflag FLAG_HNPC_ROUTE120_BERRYBEAUTY
	release
	end

Route120_EventScript_BerryBeauty_Done::
	msgbox Route120_Text_BerryBeautyDone, MSGBOX_DEFAULT
	release
	end

Route120_EventScript_BerryBeauty_NoRoom::
	msgbox Route120_Text_BerryBeautyNoRoom, MSGBOX_DEFAULT
	release
	end

Route120_EventScript_Item27::
	finditem ITEM_NEST_BALL
	end

Route120_EventScript_Item28::
	finditem ITEM_HYPER_POTION
	end

Route120_EventScript_Item43::
	finditem ITEM_REVIVE
	end

Route120_EventScript_RouteSignFortree::
	msgbox Route120_Text_RouteSignFortree, MSGBOX_SIGN
	end

Route120_EventScript_RouteSign121::
	msgbox Route120_Text_RouteSign121, MSGBOX_SIGN
	end

Route120_Text_RouteSignFortree:
	.string "ROUTE 120\n"
	.string "{LEFT_ARROW} FORTREE CITY$"

Route120_Text_RouteSign121:
	.string "{RIGHT_ARROW} ROUTE 121\n"
	.string "{LEFT_ARROW} ROUTE 120$"

Route120_EventScript_Colin::
	trainerbattle_single TRAINER_HR_COLIN, Route120_Text_ColinIntro, Route120_Text_ColinDefeat
	msgbox Route120_Text_ColinPostBattle, MSGBOX_AUTOCLOSE
	end

Route120_EventScript_Robert::
	trainerbattle_single TRAINER_HR_ROBERT_1, Route120_Text_RobertIntro, Route120_Text_RobertDefeat
	msgbox Route120_Text_RobertPostBattle, MSGBOX_AUTOCLOSE
	end

Route120_EventScript_Lorenzo::
	trainerbattle_single TRAINER_HR_LORENZO, Route120_Text_LorenzoIntro, Route120_Text_LorenzoDefeat
	msgbox Route120_Text_LorenzoPostBattle, MSGBOX_AUTOCLOSE
	end

Route120_EventScript_Jenna::
	trainerbattle_single TRAINER_HR_JENNA, Route120_Text_JennaIntro, Route120_Text_JennaDefeat
	msgbox Route120_Text_JennaPostBattle, MSGBOX_AUTOCLOSE
	end

Route120_EventScript_Jeffrey::
	trainerbattle_single TRAINER_HR_JEFFREY_1, Route120_Text_JeffreyIntro, Route120_Text_JeffreyDefeat
	msgbox Route120_Text_JeffreyPostBattle, MSGBOX_AUTOCLOSE
	end

Route120_EventScript_Jennifer::
	trainerbattle_single TRAINER_HR_JENNIFER, Route120_Text_JenniferIntro, Route120_Text_JenniferDefeat
	msgbox Route120_Text_JenniferPostBattle, MSGBOX_AUTOCLOSE
	end

Route120_EventScript_Chip::
	trainerbattle_single TRAINER_HR_CHIP, Route120_Text_ChipIntro, Route120_Text_ChipDefeat
	msgbox Route120_Text_ChipPostBattle, MSGBOX_AUTOCLOSE
	end

Route120_EventScript_Clarissa::
	trainerbattle_single TRAINER_HR_CLARISSA, Route120_Text_ClarissaIntro, Route120_Text_ClarissaDefeat
	msgbox Route120_Text_ClarissaPostBattle, MSGBOX_AUTOCLOSE
	end

Route120_EventScript_Angelica::
	trainerbattle_single TRAINER_HR_ANGELICA, Route120_Text_AngelicaIntro, Route120_Text_AngelicaDefeat
	msgbox Route120_Text_AngelicaPostBattle, MSGBOX_AUTOCLOSE
	end

Route120_EventScript_Keigo::
	trainerbattle_single TRAINER_HR_KEIGO, Route120_Text_KeigoIntro, Route120_Text_KeigoDefeat
	msgbox Route120_Text_KeigoPostBattle, MSGBOX_AUTOCLOSE
	end

Route120_EventScript_Riley::
	trainerbattle_single TRAINER_HR_RILEY, Route120_Text_RileyIntro, Route120_Text_RileyDefeat
	msgbox Route120_Text_RileyPostBattle, MSGBOX_AUTOCLOSE
	end

Route120_EventScript_Callie::
	trainerbattle_single TRAINER_HR_CALLIE, Route120_Text_CallieIntro, Route120_Text_CallieDefeat
	msgbox Route120_Text_CalliePostBattle, MSGBOX_AUTOCLOSE
	end

Route120_EventScript_Leonel::
	trainerbattle_single TRAINER_HR_LEONEL, Route120_Text_LeonelIntro, Route120_Text_LeonelDefeat
	msgbox Route120_Text_LeonelPostBattle, MSGBOX_AUTOCLOSE
	end

Route120_Text_ColinIntro:
	.string "Do you have any moves that can\n"
	.string "strike a flying POKéMON?$"

Route120_Text_ColinDefeat:
	.string "You soared above me!$"

Route120_Text_ColinPostBattle:
	.string "A FLY WHISTLE is so convenient,\n"
	.string "don't you think?\p"
	.string "While a POKéMON is flying, almost\n"
	.string "no moves can strike it.$"

Route120_Text_RobertIntro:
	.string "My POKéMON is strong!\n"
	.string "How about yours?$"

Route120_Text_RobertDefeat:
	.string "Your POKéMON were stronger...$"

Route120_Text_RobertPostBattle:
	.string "A POKéMON that grows steadily is one\n"
	.string "you can count on.$"

Route120_Text_LorenzoIntro:
	.string "I'll check your POKéMON and see if\n"
	.string "they're fit for the outdoors.$"

Route120_Text_LorenzoDefeat:
	.string "With POKéMON that strong, you're in\n"
	.string "no danger of needing rescue!$"

Route120_Text_LorenzoPostBattle:
	.string "To travel wherever your heart\n"
	.string "desires with POKéMON... That's the\l"
	.string "joy of being a TRAINER.$"

Route120_Text_JennaIntro:
	.string "How's your physical fitness?\n"
	.string "If you're not fit, you could have a\l"
	.string "rough time in critical situations.$"

Route120_Text_JennaDefeat:
	.string "I'm totally fit, but...$"

Route120_Text_JennaPostBattle:
	.string "Fitness training is in my routine.\n"
	.string "I always run with my POKéMON.$"

Route120_Text_JeffreyIntro:
	.string "... ... ... ... ... ...\n"
	.string "... ... ... ... ... ...\l"
	.string "Want to battle?$"

Route120_Text_JeffreyDefeat:
	.string "Lost it...$"

Route120_Text_JeffreyPostBattle:
	.string "... ... ... ... ... ...\n"
	.string "... ... ... ... ... ...\l"
	.string "I'll try harder...$"

Route120_Text_JenniferIntro:
	.string "POKéMON have many special abilities.\n"
	.string "If you want to become a first-class\l"
	.string "TRAINER, learn about them.$"

Route120_Text_JenniferDefeat:
	.string "You're obviously thinking.$"

Route120_Text_JenniferPostBattle:
	.string "The special abilities of POKéMON\n"
	.string "will make battle styles change.$"

Route120_Text_ChipIntro:
	.string "Who might you be?\p"
	.string "Are you perhaps searching for\n"
	.string "ancient ruins that are rumored to\l"
	.string "possibly exist according to legend?$"

Route120_Text_ChipDefeat:
	.string "What a disgraceful setback...$"

Route120_Text_ChipPostBattle:
	.string "That giant rock... I would like to\n"
	.string "believe it may indeed contain ancient\l"
	.string "ruins. But I see no entrance.$"

Route120_Text_ClarissaIntro:
	.string "Why am I carrying this parasol?\p"
	.string "I'll tell you if you can win\n"
	.string "against me.$"

Route120_Text_ClarissaDefeat:
	.string "A parasol can't ward off POKéMON\n"
	.string "attacks...$"

Route120_Text_ClarissaPostBattle:
	.string "I don't think strong sunlight is good\n"
	.string "for my POKéMON.\l"
	.string "So I shield them with my parasol.$"

Route120_Text_AngelicaIntro:
	.string "Me, POKéMON, and my parasol...\p"
	.string "If any one of them is missing,\n"
	.string "the picture of beauty will be ruined.$"

Route120_Text_AngelicaDefeat:
	.string "You've completely ruined my\n"
	.string "beauty...$"

Route120_Text_AngelicaPostBattle:
	.string "A parasol wouldn't suit you at all.\p"
	.string "Why, something like this would only\n"
	.string "get in your way.$"

Route120_Text_KeigoIntro:
	.string "I will adopt the movements of\n"
	.string "POKéMON and create new ninja\l"
	.string "techniques.$"

Route120_Text_KeigoDefeat:
	.string "The creation of new ninja techniques\n"
	.string "is but a distant dream...$"

Route120_Text_KeigoPostBattle:
	.string "Perhaps I ought to apprentice under\n"
	.string "a ninja sensei.$"

Route120_Text_RileyIntro:
	.string "We ninja conceal ourselves under our\n"
	.string "camouflage cloaks.\l"
	.string "I bet you didn't know where I was!$"

Route120_Text_RileyDefeat:
	.string "I lost!\n"
	.string "I should camouflage my shame!$"

Route120_Text_RileyPostBattle:
	.string "Our camouflage cloaks are all\n"
	.string "handmade.$"

Route120_Text_CallieIntro:
	.string "If you don't pay attention,\n"
	.string "you could get hurt!$"

Route120_Text_CallieDefeat:
	.string "Ouch!\n"
	.string "I was the one to get hurt.$"

Route120_Text_CalliePostBattle:
	.string "I wonder... Should I evolve my\n"
	.string "POKéMON? They're cute the way\l"
	.string "they are, though.$"

Route120_Text_LeonelIntro:
	.string "Your party POKéMON...\n"
	.string "Do you have different types?$"

Route120_Text_LeonelDefeat:
	.string "I've seen your policy in action!$"

Route120_Text_LeonelPostBattle:
	.string "I think it's awesome you're so\n"
	.string "strong battling with your favorite\l"
	.string "POKéMON.$"

Route120_Text_BerryBeautyIntro:
	.string "BERRIES are an expression of love,\n"
	.string "aren't they? Please take this WIKI\l"
	.string "BERRY.$"

Route120_Text_BerryBeautyDone:
	.string "A BERRY like that is rare. Raise it\n"
	.string "with care.$"

Route120_Text_BerryBeautyNoRoom:
	.string "Oh, your BAG is full.\p"
	.string "Come back when you have room.$"

Route120_OnLoad_HLeg::
	call_if_unset FLAG_HLEG_DOORS_OPENED, Route120_EventScript_HLegCloseRegiEntrance
	call HR1_Route120_OnLoad
	end

Route120_EventScript_HLegCloseRegiEntrance::
	setmetatile 7, 54, METATILE_Hoenn_General_RockWall_RockBase, TRUE
	setmetatile 7, 55, METATILE_Hoenn_General_RockWall_SandBase, TRUE
	return
