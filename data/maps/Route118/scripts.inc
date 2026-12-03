Route118_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, HR1_Route118_OnTransition
	.byte 0

Route118_EventScript_Girl::
	msgbox Route118_Text_CanCrossRiversWithSurf, MSGBOX_NPC
	end

Route118_EventScript_GoodRodFisherman::
	msgbox Route118_Text_GoodRodFisherman, MSGBOX_NPC
	end

Route118_EventScript_Item19::
	finditem ITEM_HYPER_POTION
	end

Route118_EventScript_RouteSignMauville::
	msgbox Route118_Text_RouteSignMauville, MSGBOX_SIGN
	end

Route118_EventScript_RouteSign119::
	msgbox Route118_Text_RouteSign119, MSGBOX_SIGN
	end

Route118_Text_CanCrossRiversWithSurf:
	.string "Even if there isn't a boat, a RAFT\n"
	.string "lets you cross rivers and the sea.\p"
	.string "TRAINERS have it so easy these\n"
	.string "days!$"

Route118_Text_RouteSignMauville:
	.string "ROUTE 118\n"
	.string "{LEFT_ARROW} MAUVILLE CITY$"

Route118_Text_RouteSign119:
	.string "ROUTE 118\n"
	.string "{UP_ARROW} ROUTE 119$"

Route118_EventScript_Perry::
	trainerbattle_single TRAINER_HR_PERRY, Route118_Text_PerryIntro, Route118_Text_PerryDefeat
	msgbox Route118_Text_PerryPostBattle, MSGBOX_AUTOCLOSE
	end

Route118_EventScript_Rose::
	trainerbattle_single TRAINER_HR_ROSE_1, Route118_Text_RoseIntro, Route118_Text_RoseDefeat
	msgbox Route118_Text_RosePostBattle, MSGBOX_AUTOCLOSE
	end

Route118_EventScript_Wade::
	trainerbattle_single TRAINER_HR_WADE, Route118_Text_WadeIntro, Route118_Text_WadeDefeat
	msgbox Route118_Text_WadePostBattle, MSGBOX_AUTOCLOSE
	end

Route118_EventScript_Chester::
	trainerbattle_single TRAINER_HR_CHESTER, Route118_Text_ChesterIntro, Route118_Text_ChesterDefeat
	msgbox Route118_Text_ChesterPostBattle, MSGBOX_AUTOCLOSE
	end

Route118_EventScript_Barny::
	trainerbattle_single TRAINER_HR_BARNY, Route118_Text_BarnyIntro, Route118_Text_BarnyDefeat
	msgbox Route118_Text_BarnyPostBattle, MSGBOX_AUTOCLOSE
	end

Route118_EventScript_Dalton::
	trainerbattle_single TRAINER_HR_DALTON_1, Route118_Text_DaltonIntro, Route118_Text_DaltonDefeat
	msgbox Route118_Text_DaltonPostBattle, MSGBOX_AUTOCLOSE
	end

Route118_EventScript_Deandre::
	trainerbattle_single TRAINER_HR_DEANDRE, Route118_Text_DeandreIntro, Route118_Text_DeandreDefeat
	msgbox Route118_Text_DeandrePostBattle, MSGBOX_AUTOCLOSE
	end

Route118_Text_PerryIntro:
	.string "BIRD POKéMON that FLY elegantly in\n"
	.string "the sky... They're the best!$"

Route118_Text_PerryDefeat:
	.string "Urgh...\n"
	.string "I crashed...$"

Route118_Text_PerryPostBattle:
	.string "You've got great POKéMON.\n"
	.string "I'll have to train mine better.$"

Route118_Text_RoseIntro:
	.string "The aroma of flowers has a magical\n"
	.string "power. It cleanses us body and soul.$"

Route118_Text_RoseDefeat:
	.string "Oh, dear me.\n"
	.string "I seem to have lost.$"

Route118_Text_RosePostBattle:
	.string "Flowers, POKéMON...\n"
	.string "I love whatever smells nice.\p"
	.string "Stinky things...\n"
	.string "I'll pass.$"

Route118_Text_WadeIntro:
	.string "For FISHERMEN, equipment is the key.\p"
	.string "But for TRAINERS, the key\n"
	.string "ingredients are POKéMON and heart,\l"
	.string "of course!$"

Route118_Text_WadeDefeat:
	.string "I was beaten in heart?$"

Route118_Text_WadePostBattle:
	.string "Come to think of it, fishing is a\n"
	.string "battle between a FISHERMAN and a\l"
	.string "POKéMON.$"

Route118_Text_ChesterIntro:
	.string "Take flight!\n"
	.string "My BIRD POKéMON!$"

Route118_Text_ChesterDefeat:
	.string "They did take flight...$"

Route118_Text_ChesterPostBattle:
	.string "If they'd get stronger, they'd be\n"
	.string "able to fly more freely...$"

Route118_Text_BarnyIntro:
	.string "I'm a FISHERMAN, but also a\n"
	.string "TRAINER. I'm raising the POKéMON I\l"
	.string "caught.$"

Route118_Text_BarnyDefeat:
	.string "I thought I was doing okay in my\n"
	.string "training...$"

Route118_Text_BarnyPostBattle:
	.string "I couldn't win by training POKéMON\n"
	.string "while I fished...\p"
	.string "Was I doing things in half measures?$"

Route118_Text_DaltonIntro:
	.string "Let my melody rock your soul!$"

Route118_Text_DaltonDefeat:
	.string "La-lalala...$"

Route118_Text_DaltonPostBattle:
	.string "An electric guitar doesn't always\n"
	.string "have to be noisy...\p"
	.string "It can be strummed to squeeze out\n"
	.string "this heart-stirring melody...$"

Route118_Text_DeandreIntro:
	.string "Go, go, go!\n"
	.string "POKéMON 1, 2, and 3!$"

Route118_Text_DeandreDefeat:
	.string "Come in, POKéMON! Are you okay?\n"
	.string "POKéMON 1, 2, and 3?!$"

Route118_Text_DeandrePostBattle:
	.string "Isn't it cool that I have a POKéMON\n"
	.string "battle team?\p"
	.string "You can copy me--I don't mind!$"

Route118_Text_GoodRodFisherman:
	.string "Hmm! A GOOD ROD is really good!\p"
	.string "Wherever there's water, try your\n"
	.string "luck at fishing.$"
