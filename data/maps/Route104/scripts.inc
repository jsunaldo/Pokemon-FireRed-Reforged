Route104_MapScripts::
	.byte 0

Route104_EventScript_BugCatcher::
	msgbox Route104_Text_WhatsItLikeAtBottomOfSea, MSGBOX_SIGN
	end

Route104_EventScript_Girl1::
	msgbox Route104_Text_BrineyLivesInSeasideCottage, MSGBOX_NPC
	end

Route104_EventScript_Boy1::
	msgbox Route104_Text_ThrowBallAtWeakenedPokemon, MSGBOX_NPC
	end

Route104_EventScript_Woman::
	msgbox Route104_Text_OnlyThrowBallAtWildPokemon, MSGBOX_NPC
	end

Route104_EventScript_Girl2::
	msgbox Route104_Text_ImNotATrainer, MSGBOX_NPC
	end

Route104_EventScript_ExpertF::
	lock
	faceplayer
	goto_if_set FLAG_HNPC_ROUTE104_EXPERTF, Route104_EventScript_ExpertF_Done
	msgbox Route104_Text_ExpertFIntro, MSGBOX_DEFAULT
	checkitemspace ITEM_CHESTO_BERRY, 1
	goto_if_eq VAR_RESULT, FALSE, Route104_EventScript_ExpertF_NoRoom
	giveitem ITEM_CHESTO_BERRY, 1
	setflag FLAG_HNPC_ROUTE104_EXPERTF
	release
	end

Route104_EventScript_ExpertF_Done::
	msgbox Route104_Text_ExpertFDone, MSGBOX_DEFAULT
	release
	end

Route104_EventScript_ExpertF_NoRoom::
	msgbox Route104_Text_ExpertFNoRoom, MSGBOX_DEFAULT
	release
	end

Route104_EventScript_Item20::
	finditem ITEM_PP_UP
	end

Route104_EventScript_Item26::
	finditem ITEM_POKE_BALL
	end

Route104_EventScript_Item28::
	finditem ITEM_X_ACCURACY
	end

Route104_EventScript_Item30::
	finditem ITEM_POTION
	end

Route104_EventScript_Boy2::
	lock
	faceplayer
	goto_if_set FLAG_HNPC_ROUTE104_BOY2, Route104_EventScript_Boy2_Done
	msgbox Route104_Text_Boy2Intro, MSGBOX_DEFAULT
	checkitemspace ITEM_TM09_BULLET_SEED, 1
	goto_if_eq VAR_RESULT, FALSE, Route104_EventScript_Boy2_NoRoom
	giveitem ITEM_TM09_BULLET_SEED, 1
	setflag FLAG_HNPC_ROUTE104_BOY2
	release
	end

Route104_EventScript_Boy2_Done::
	msgbox Route104_Text_Boy2Done, MSGBOX_DEFAULT
	release
	end

Route104_EventScript_Boy2_NoRoom::
	msgbox Route104_Text_Boy2NoRoom, MSGBOX_DEFAULT
	release
	end

Route104_EventScript_BrineysCottageSign::
	msgbox Route104_Text_MrBrineysCottage, MSGBOX_SIGN
	end

Route104_EventScript_RouteSignPetalburg::
	msgbox Route104_Text_RouteSignPetalburg, MSGBOX_SIGN
	end

Route104_EventScript_RouteSignRustboro::
	msgbox Route104_Text_RouteSignRustboro, MSGBOX_SIGN
	end

Route104_EventScript_FlowerShopSign::
	msgbox Route104_Text_PrettyPetalFlowShop, MSGBOX_SIGN
	end

Route104_EventScript_TrainerTipsDoubleBattles::
	msgbox Route104_Text_TrainerTipsDoubleBattles, MSGBOX_SIGN
	end

Route104_Text_WhatsItLikeAtBottomOfSea:
	.string "The sea, huh?\p"
	.string "I wonder what it's like at the\n"
	.string "bottom of the sea?$"

Route104_Text_BrineyLivesInSeasideCottage:
	.string "That seaside cottage is where\n"
	.string "MR. BRINEY lives.\p"
	.string "He was once a mighty sailor who\n"
	.string "never feared the sea, however\l"
	.string "stormy.$"

Route104_Text_ThrowBallAtWeakenedPokemon:
	.string "If you're going to throw a POKé\n"
	.string "BALL, weaken the wild POKéMON\l"
	.string "first.\p"
	.string "It will be easier to catch if it's\n"
	.string "been poisoned, burned, or lulled to\l"
	.string "sleep.$"

Route104_Text_OnlyThrowBallAtWildPokemon:
	.string "You're a thief if you try to steal\n"
	.string "someone else's POKéMON.\p"
	.string "You should throw POKé BALLS only at\n"
	.string "wild POKéMON.$"

Route104_Text_ImNotATrainer:
	.string "Oh, no, I'm not a TRAINER.\p"
	.string "But that's right, if TRAINERS lock\n"
	.string "eyes, it's a challenge to battle.\p"
	.string "If you don't want to battle, stay\n"
	.string "out of their sight.$"

Route104_Text_MrBrineysCottage:
	.string "MR. BRINEY'S COTTAGE$"

Route104_Text_RouteSignPetalburg:
	.string "ROUTE 1O4\n"
	.string "{RIGHT_ARROW} PETALBURG CITY$"

Route104_Text_RouteSignRustboro:
	.string "ROUTE 1O4\n"
	.string "{UP_ARROW} RUSTBORO CITY$"

Route104_Text_PrettyPetalFlowShop:
	.string "PRETTY PETAL FLOWER SHOP$"

Route104_Text_TrainerTipsDoubleBattles:
	.string "TRAINER TIPS\p"
	.string "In a DOUBLE BATTLE, some attacks\n"
	.string "can hit both opponents at a time.\p"
	.string "These multi-target attacks have their\n"
	.string "damaged reduced by half.\p"
	.string "Be careful, though! If a move hits\n"
	.string "all three other POKéMON, it deals\l"
	.string "full damage.$"

Route104_EventScript_Haley::
	trainerbattle_single TRAINER_HR_HALEY_1, Route104_Text_HaleyIntro, Route104_Text_HaleyDefeat
	msgbox Route104_Text_HaleyPostBattle, MSGBOX_AUTOCLOSE
	end

Route104_EventScript_Ivan::
	trainerbattle_single TRAINER_HR_IVAN, Route104_Text_IvanIntro, Route104_Text_IvanDefeat
	msgbox Route104_Text_IvanPostBattle, MSGBOX_AUTOCLOSE
	end

Route104_EventScript_Gina::
	trainerbattle_double TRAINER_HR_GINA_AND_MIA_1, Route104_Text_GinaIntro, Route104_Text_GinaDefeat, Route104_Text_GinaNotEnoughMons
	msgbox Route104_Text_GinaPostBattle, MSGBOX_AUTOCLOSE
	end

Route104_EventScript_Mia::
	trainerbattle_double TRAINER_HR_GINA_AND_MIA_1, Route104_Text_MiaIntro, Route104_Text_MiaDefeat, Route104_Text_MiaNotEnoughMons
	msgbox Route104_Text_MiaPostBattle, MSGBOX_AUTOCLOSE
	end

Route104_EventScript_Winston::
	trainerbattle_single TRAINER_HR_WINSTON_1, Route104_Text_WinstonIntro, Route104_Text_WinstonDefeat
	msgbox Route104_Text_WinstonPostBattle, MSGBOX_AUTOCLOSE
	end

Route104_EventScript_Cindy::
	trainerbattle_single TRAINER_HR_CINDY_1, Route104_Text_CindyIntro, Route104_Text_CindyDefeat
	msgbox Route104_Text_CindyPostBattle, MSGBOX_AUTOCLOSE
	end

Route104_EventScript_Billy::
	trainerbattle_single TRAINER_HR_BILLY, Route104_Text_BillyIntro, Route104_Text_BillyDefeat
	msgbox Route104_Text_BillyPostBattle, MSGBOX_AUTOCLOSE
	end

Route104_EventScript_Darian::
	trainerbattle_single TRAINER_HR_DARIAN, Route104_Text_DarianIntro, Route104_Text_DarianDefeat
	msgbox Route104_Text_DarianPostBattle, MSGBOX_AUTOCLOSE
	end

Route104_Text_HaleyIntro:
	.string "Should I...\n"
	.string "Or shouldn't I?\p"
	.string "Okay, sure, I will battle!$"

Route104_Text_HaleyDefeat:
	.string "I shouldn't have battled...$"

Route104_Text_HaleyPostBattle:
	.string "If you're faced with a decision and\n"
	.string "you let someone else choose for you,\l"
	.string "you will regret it, however things\l"
	.string "turn out.$"

Route104_Text_IvanIntro:
	.string "Why keep it a secret?\n"
	.string "I'm the WATER POKéMON expert!\p"
	.string "Huh?\n"
	.string "You don't know me?$"

Route104_Text_IvanDefeat:
	.string "I thought I wasn't too bad, if I\n"
	.string "may say so, but I guess not...\l"
	.string "Bleah...$"

Route104_Text_IvanPostBattle:
	.string "I got too into fishing. I forgot I\n"
	.string "had to raise my POKéMON...$"

Route104_Text_GinaIntro:
	.string "GINA: Okay, let's battle with our\n"
	.string "POKéMON!$"

Route104_Text_GinaDefeat:
	.string "GINA: Losing upsets me!$"

Route104_Text_GinaPostBattle:
	.string "GINA: You are strong!\n"
	.string "We have to train lots more!$"

Route104_Text_GinaNotEnoughMons:
	.string "GINA: Oh? Only one POKéMON?\n"
	.string "Then, we don't battle with you.\p"
	.string "If there's only one POKéMON, it will\n"
	.string "be lonesome. That's not nice.$"

Route104_Text_MiaIntro:
	.string "MIA: We are twins, so we battle\n"
	.string "POKéMON together.$"

Route104_Text_MiaDefeat:
	.string "MIA: We battled together, but we\n"
	.string "both lost...$"

Route104_Text_MiaPostBattle:
	.string "MIA: We will train our POKéMON more\n"
	.string "and be strong like you.$"

Route104_Text_MiaNotEnoughMons:
	.string "MIA: You want to battle with us?\p"
	.string "It's a big no-no if you don't have\n"
	.string "two POKéMON with you. We're too\l"
	.string "strong for you!$"

Route104_Text_WinstonIntro:
	.string "Oh, sure, I'll accept your\n"
	.string "challenge. I have a lot of money.$"

Route104_Text_WinstonDefeat:
	.string "Why couldn't I win?$"

Route104_Text_WinstonPostBattle:
	.string "There are some things money can't\n"
	.string "buy. That's POKéMON...$"

Route104_Text_CindyIntro:
	.string "We must have been fated to meet.\n"
	.string "May I ask you for a battle?$"

Route104_Text_CindyDefeat:
	.string "Oh, my!$"

Route104_Text_CindyPostBattle:
	.string "“Hello” is the beginning of\n"
	.string "“good-bye.” I hope we meet again.$"

Route104_Text_BillyIntro:
	.string "Leaving footprints in the sand is\n"
	.string "so fun!$"

Route104_Text_BillyDefeat:
	.string "Waah! I got sand in my runners!\n"
	.string "They're all gritty!$"

Route104_Text_BillyPostBattle:
	.string "I want to leave my footprints in\n"
	.string "the sand everywhere, but they\l"
	.string "disappear quickly...$"

Route104_Text_DarianIntro:
	.string "I fished up a tough-looking POKéMON!\p"
	.string "It has this magical quality to it!\n"
	.string "It surely looks tough, yes it does!$"

Route104_Text_DarianDefeat:
	.string "What the...$"

Route104_Text_DarianPostBattle:
	.string "Hey, MAGIKARP, you sure don't live\n"
	.string "up to your name, do you?$"

Route104_Text_ExpertFIntro:
	.string "Plant BERRIES in soft soil and they\n"
	.string "will grow. Please take this one.$"

Route104_Text_ExpertFDone:
	.string "TRAINERS often make a POKéMON hold\n"
	.string "a BERRY. It can turn a battle\l"
	.string "around.$"

Route104_Text_ExpertFNoRoom:
	.string "Oh, your BAG is full.\p"
	.string "Come back when you have room.$"

Route104_Text_Boy2Intro:
	.string "I like filling my mouth with seeds,\n"
	.string "then spitting them out fast!\p"
	.string "You can have this, so you try it\n"
	.string "out!\p"
	.string "Use it on a POKéMON, and it will\n"
	.string "learn a move for firing seeds\l"
	.string "rapidly.$"

Route104_Text_Boy2Done:
	.string "I love spitting seeds out fast! Try\n"
	.string "BULLET SEED with a POKéMON that\l"
	.string "learns it.$"

Route104_Text_Boy2NoRoom:
	.string "Oh, your BAG is full.\p"
	.string "Come back when you have room.$"

Route104_EventScript_WhiteHerbFlorist::
	lock
	faceplayer
	goto_if_set FLAG_HR2_GOT_WHITE_HERB, Route104_EventScript_ReceivedWhiteHerb
	msgbox Route104_Text_DontNeedThisTakeIt, MSGBOX_DEFAULT
	giveitem ITEM_WHITE_HERB
	goto_if_eq VAR_RESULT, FALSE, EventScript_BagIsFull
	setflag FLAG_HR2_GOT_WHITE_HERB
	release
	end

Route104_Text_DontNeedThisTakeIt:
	.string "This FLOWER SHOP started selling\n"
	.string "saplings recently.\p"
	.string "It made me so happy, I went\n"
	.string "overboard shopping.\p"
	.string "I don't need this WHITE HERB\n"
	.string "anymore. Would you take it, please?$"

Route104_EventScript_ReceivedWhiteHerb::
	msgbox Route104_Text_FlowerShopSellingSaplings, MSGBOX_DEFAULT
	release
	end

Route104_Text_FlowerShopSellingSaplings:
	.string "This FLOWER SHOP started selling\n"
	.string "saplings recently.\p"
	.string "It made me so happy, I went\n"
	.string "overboard shopping. Where should I\l"
	.string "put them?$"
