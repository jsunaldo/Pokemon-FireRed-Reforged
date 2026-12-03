FortreeCity_House4_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, FortreeCity_House4_OnTransition
	.byte 0

FortreeCity_House4_OnTransition:
	goto_if_unset FLAG_HR2_WINGULL_ERRAND, FortreeCity_House4_OnTransition_End
	setflag FLAG_HR2_WINGULL_BACK
FortreeCity_House4_OnTransition_End:
	end

FortreeCity_House4_EventScript_Woman::
	msgbox FortreeCity_House4_Text_BringsWorldCloserTogether, MSGBOX_NPC
	end

FortreeCity_House4_EventScript_Boy::
	lock
	faceplayer
	goto_if_set FLAG_HR2_GOT_MENTAL_HERB, FortreeCity_House4_EventScript_ReceivedMentalHerb
	goto_if_set FLAG_HR2_WINGULL_BACK, FortreeCity_House4_EventScript_WingullReturned
	goto_if_set FLAG_HR2_WINGULL_ERRAND, FortreeCity_House4_EventScript_WingullOnErrand
	msgbox FortreeCity_House4_Text_GoBirdPokemon, MSGBOX_DEFAULT
	setflag FLAG_HR2_WINGULL_ERRAND
	release
	end

FortreeCity_House4_EventScript_ReceivedMentalHerb::
	msgbox FortreeCity_House4_Text_FriendsFarAwayThanksToWingull, MSGBOX_DEFAULT
	release
	end

FortreeCity_House4_EventScript_WingullReturned::
	msgbox FortreeCity_House4_Text_WelcomeWingullTakeMentalHerb, MSGBOX_DEFAULT
	giveitem ITEM_MENTAL_HERB
	goto_if_eq VAR_RESULT, FALSE, EventScript_BagIsFull
	setflag FLAG_HR2_GOT_MENTAL_HERB
	release
	end

FortreeCity_House4_EventScript_WingullOnErrand::
	msgbox FortreeCity_House4_Text_AskedWingullToRunErrand, MSGBOX_DEFAULT
	release
	end

FortreeCity_House4_Text_BringsWorldCloserTogether:
	.string "By being together with POKéMON,\n"
	.string "people make more and more friends.\p"
	.string "And that brings the world closer\n"
	.string "together. I think it's wonderful!$"

FortreeCity_House4_Text_FriendsFarAwayThanksToWingull:
	.string "Thanks to my WINGULL, I have friends\n"
	.string "who live far away.$"

FortreeCity_House4_Text_GoBirdPokemon:
	.string "There!\n"
	.string "Go, BIRD POKéMON!$"

FortreeCity_House4_Text_WelcomeWingullTakeMentalHerb:
	.string "Good!\n"
	.string "Welcome back, WINGULL!\p"
	.string "Huh? What is this?\n"
	.string "What is it holding?\p"
	.string "A MENTAL HERB?\n"
	.string "It must have picked it up somewhere.\p"
	.string "But I'm not a TRAINER, so you can\n"
	.string "have it.$"

FortreeCity_House4_Text_AskedWingullToRunErrand:
	.string "Heheh, I asked my WINGULL to run\n"
	.string "an errand for me.$"
