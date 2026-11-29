BlackthornCity_Gym_MapScripts::
	.byte 0

BlackthornCity_Gym_EventScript_Clair::
	trainerbattle_single TRAINER_JOHTO_LEADER_CLAIR, BlackthornGym_Text_ClairIntroText, BlackthornGym_Text_ClairWinText, BlackthornCity_Gym_EventScript_Defeated, NO_MUSIC
	goto_if_unset FLAG_JOHTO_GOT_TM_RISING, BlackthornCity_Gym_EventScript_GiveTM
	msgbox BlackthornGym_Text_ClairText_League
	release
	end

BlackthornCity_Gym_EventScript_Defeated::
	msgbox DragonsDen_Shrine_Text_HereRisingBadge
	message DragonsDen_Shrine_Text_PlayerReceivedRisingBadge
	waitmessage
	playfanfare MUS_OBTAIN_BADGE
	waitfanfare
	msgbox JohtoCore_Text_RisingBadgeSpeech
	setflag FLAG_BADGE_JOHTO_RISING
	goto BlackthornCity_Gym_EventScript_GiveTM
	end

BlackthornCity_Gym_EventScript_GiveTM::
	checkitemspace ITEM_TM02
	goto_if_eq VAR_RESULT, FALSE, BlackthornCity_Gym_EventScript_NoRoomForTM
	giveitem_msg JohtoCore_Text_ReceivedTMRising, ITEM_TM02
	setflag FLAG_JOHTO_GOT_TM_RISING
	msgbox DragonsDen_Cavern_Text_ClairDescribeDragonclaw
	release
	end

BlackthornCity_Gym_EventScript_NoRoomForTM::
	msgbox JohtoCore_Text_NoRoomForTM
	release
	end

BlackthornCity_Gym_EventScript_Mike::
	trainerbattle_single TRAINER_JGYM_MIKE, BlackthornGym_Text_CooltrainermMikeSeenText, BlackthornGym_Text_CooltrainermMikeBeatenText
	msgbox BlackthornGym_Text_CooltrainermMikeAfterBattleText, MSGBOX_AUTOCLOSE
	end

BlackthornCity_Gym_EventScript_Paul::
	trainerbattle_single TRAINER_JGYM_PAUL, BlackthornGym_Text_CooltrainermPaulSeenText, BlackthornGym_Text_CooltrainermPaulBeatenText
	msgbox BlackthornGym_Text_CooltrainermPaulAfterBattleText, MSGBOX_AUTOCLOSE
	end

BlackthornCity_Gym_EventScript_Lola::
	trainerbattle_single TRAINER_JGYM_LOLA, BlackthornGym_Text_CooltrainerfLolaSeenText, BlackthornGym_Text_CooltrainerfLolaBeatenText
	msgbox BlackthornGym_Text_CooltrainerfLolaAfterBattleText, MSGBOX_AUTOCLOSE
	end

BlackthornCity_Gym_EventScript_Fran::
	trainerbattle_single TRAINER_JGYM_FRAN, BlackthornGym_Text_CooltrainerfFranSeenText, BlackthornGym_Text_CooltrainerfFranBeatenText
	msgbox BlackthornGym_Text_CooltrainerfFranAfterBattleText, MSGBOX_AUTOCLOSE
	end

BlackthornCity_Gym_EventScript_Cody::
	trainerbattle_single TRAINER_JGYM_CODY, BlackthornGym_Text_CooltrainermCodySeenText, BlackthornGym_Text_CooltrainermCodyBeatenText
	msgbox BlackthornGym_Text_CooltrainermCodyAfterBattleText, MSGBOX_AUTOCLOSE
	end

BlackthornGym_Text_ClairIntroText:
	.string "I am CLAIR.\p"
	.string "The world's best dragon master.\p"
	.string "I can hold my own against even the\n"
	.string "POKéMON LEAGUE's ELITE FOUR.\p"
	.string "Do you still want to take me on?\p"
	.string "…Fine. Let's do it!\p"
	.string "As a GYM LEADER, I will use my full\n"
	.string "power against any opponent!$"

BlackthornGym_Text_ClairWinText:
	.string "I lost?\p"
	.string "I don't believe it. There must be\n"
	.string "some mistake…$"

DragonsDen_Shrine_Text_PlayerReceivedRisingBadge:
	.string "{PLAYER} received RISINGBADGE.$"

DragonsDen_Cavern_Text_ClairDescribeDragonclaw:
	.string "That contains DRAGON CLAW.\p"
	.string "No, it doesn't have anything to\n"
	.string "do with my nails.\p"
	.string "If you don't want it, you don't\n"
	.string "have to take it.$"

BlackthornGym_Text_ClairText_League:
	.string "What's the matter?\p"
	.string "Aren't you headed to the POKéMON\n"
	.string "LEAGUE?\p"
	.string "Don't you know where it is?\p"
	.string "From here, go to NEW BARK TOWN.\p"
	.string "Then SURF east. The route there is\n"
	.string "very tough.\p"
	.string "Don't you dare lose at the POKéMON\n"
	.string "LEAGUE!\p"
	.string "If you do, I'll feel even worse\n"
	.string "about having lost to you!\p"
	.string "Give it everything you've got.$"

DragonsDen_Shrine_Text_HereRisingBadge:
	.string "Here, this is the RISINGBADGE…\p"
	.string "Hurry up! Take it!$"

JohtoCore_Text_RisingBadgeSpeech:
	.string "That's the RISINGBADGE, proof that you\n"
	.string "beat the BLACKTHORN GYM.\p"
	.string "I also want you to have this.$"

JohtoCore_Text_ReceivedTMRising:
	.string "{PLAYER} received TM02 DRAGON CLAW!$"

JohtoCore_Text_NoRoomForTM:
	.string "Your BAG is full.\n"
	.string "Make room, then talk to me again\l"
	.string "and I'll give you the TM.$"

BlackthornGym_Text_CooltrainermMikeSeenText:
	.string "My chance of losing? Not even one\n"
	.string "percent!$"

BlackthornGym_Text_CooltrainermMikeBeatenText:
	.string "That's odd.$"

BlackthornGym_Text_CooltrainermMikeAfterBattleText:
	.string "I know my short-comings now.\p"
	.string "Thanks for showing me!$"

BlackthornGym_Text_CooltrainermPaulSeenText:
	.string "Your first battle against dragons?\p"
	.string "I'll show you how tough they are!$"

BlackthornGym_Text_CooltrainermPaulBeatenText:
	.string "My dragon POKéMON lost?$"

BlackthornGym_Text_CooltrainermPaulAfterBattleText:
	.string "LANCE told you that he'd like to\n"
	.string "see you again?\p"
	.string "Not a chance!$"

BlackthornGym_Text_CooltrainerfLolaSeenText:
	.string "Dragons are sacred POKéMON.\p"
	.string "They are full of life energy.\p"
	.string "If you're not serious, you won't\n"
	.string "be able to beat them.$"

BlackthornGym_Text_CooltrainerfLolaBeatenText:
	.string "Way to go!$"

BlackthornGym_Text_CooltrainerfLolaAfterBattleText:
	.string "Dragons are weak against DRAGON-\n"
	.string "type moves.$"

BlackthornGym_Text_CooltrainerfFranSeenText:
	.string "I can't allow a nameless trainer\n"
	.string "past me!\p"
	.string "CLAIR would be livid if I did!$"

BlackthornGym_Text_CooltrainerfFranBeatenText:
	.string "Awww… I lost…$"

BlackthornGym_Text_CooltrainerfFranAfterBattleText:
	.string "Uh-oh… CLAIR is going to be mad…$"

BlackthornGym_Text_CooltrainermCodySeenText:
	.string "I just got access to use DRAGON-\n"
	.string "type POKéMON!$"

BlackthornGym_Text_CooltrainermCodyBeatenText:
	.string "Rats! If only I had a DRAGONITE!$"

BlackthornGym_Text_CooltrainermCodyAfterBattleText:
	.string "Members of our dragon-user clan\n"
	.string "can use dragon POKéMON only after\l"
	.string "our MASTER allows it.$"
