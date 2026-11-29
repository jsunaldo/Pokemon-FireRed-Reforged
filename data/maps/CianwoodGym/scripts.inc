CianwoodGym_MapScripts::
	.byte 0

CianwoodGym_EventScript_Chuck::
	msgbox CianwoodGym_Text_ChuckIntro1, MSGBOX_DEFAULT
	trainerbattle_single TRAINER_JOHTO_LEADER_CHUCK, CianwoodGym_Text_ChuckIntro3, CianwoodGym_Text_ChuckLoss, CianwoodGym_EventScript_Defeated, NO_MUSIC
	goto_if_unset FLAG_JOHTO_GOT_TM_STORM, CianwoodGym_EventScript_GiveTM
	msgbox CianwoodGym_Text_ChuckAfter
	release
	end

CianwoodGym_EventScript_Defeated::
	message CianwoodGym_Text_GetStormBadge
	waitmessage
	playfanfare MUS_OBTAIN_BADGE
	waitfanfare
	msgbox JohtoCore_Text_StormBadgeSpeech
	setflag FLAG_BADGE_JOHTO_STORM
	goto CianwoodGym_EventScript_GiveTM
	end

CianwoodGym_EventScript_GiveTM::
	checkitemspace ITEM_TM01
	goto_if_eq VAR_RESULT, FALSE, CianwoodGym_EventScript_NoRoomForTM
	giveitem_msg JohtoCore_Text_ReceivedTMStorm, ITEM_TM01
	setflag FLAG_JOHTO_GOT_TM_STORM
	msgbox CianwoodGym_Text_ChuckTMSpeech
	release
	end

CianwoodGym_EventScript_NoRoomForTM::
	msgbox JohtoCore_Text_NoRoomForTM
	release
	end

CianwoodGym_EventScript_Nob::
	trainerbattle_single TRAINER_JGYM_NOB, CianwoodGym_Text_BlackbeltNobSeen, CianwoodGym_Text_BlackbeltNobBeaten
	msgbox CianwoodGym_Text_BlackbeltNobAfter, MSGBOX_AUTOCLOSE
	end

CianwoodGym_EventScript_Yoshi::
	trainerbattle_single TRAINER_JGYM_YOSHI, CianwoodGym_Text_BlackbeltYoshiSeen, CianwoodGym_Text_BlackbeltYoshiBeaten
	msgbox CianwoodGym_Text_BlackbeltYoshiAfter, MSGBOX_AUTOCLOSE
	end

CianwoodGym_EventScript_Lao::
	trainerbattle_single TRAINER_JGYM_LAO, CianwoodGym_Text_BlackbeltLaoSeen, CianwoodGym_Text_BlackbeltLaoBeaten
	msgbox CianwoodGym_Text_BlackbeltLaoAfter, MSGBOX_AUTOCLOSE
	end

CianwoodGym_EventScript_Lung::
	trainerbattle_single TRAINER_JGYM_LUNG, CianwoodGym_Text_BlackbeltLungSeen, CianwoodGym_Text_BlackbeltLungBeaten
	msgbox CianwoodGym_Text_BlackbeltLungAfter, MSGBOX_AUTOCLOSE
	end

CianwoodGym_Text_ChuckIntro1:
	.string "WAHAHAH!\p"
	.string "So you've come this far!\p"
	.string "Let me tell you, I'm tough!\p"
	.string "My POKéMON will crush stones and\n"
	.string "shatter bones!\p"
	.string "Watch this!$"

CianwoodGym_Text_ChuckIntro3:
	.string "There! Scared now, are you?\p"
	.string "What? It has nothing to do with\n"
	.string "POKéMON?\p"
	.string "That's true!\p"
	.string "Come on. We shall do battle!$"

CianwoodGym_Text_ChuckLoss:
	.string "Wha? Huh? I lost?\p"
	.string "How about that!\n"
	.string "You're worthy of STORMBADGE!$"

CianwoodGym_Text_GetStormBadge:
	.string "{PLAYER} received STORMBADGE.$"

CianwoodGym_Text_ChuckTMSpeech:
	.string "That is FOCUS PUNCH.\p"
	.string "It moves slow but deals huge\n"
	.string "damage. Just don't get hit first!$"

CianwoodGym_Text_ChuckAfter:
	.string "WAHAHAH! I enjoyed battling you!\p"
	.string "But a loss is a loss!\p"
	.string "From now on, I'm going to train\n"
	.string "24 hours a day!$"

JohtoCore_Text_StormBadgeSpeech:
	.string "That's the STORMBADGE, proof that you\n"
	.string "beat the CIANWOOD GYM.\p"
	.string "I also want you to have this.$"

JohtoCore_Text_ReceivedTMStorm:
	.string "{PLAYER} received TM01 FOCUS PUNCH!$"

JohtoCore_Text_NoRoomForTM:
	.string "Your BAG is full.\n"
	.string "Make room, then talk to me again\l"
	.string "and I'll give you the TM.$"

CianwoodGym_Text_BlackbeltNobSeen:
	.string "Words are useless.\n"
	.string "Let your fists do the talking!$"

CianwoodGym_Text_BlackbeltNobBeaten:
	.string "…$"

CianwoodGym_Text_BlackbeltNobAfter:
	.string "I lost! I'm speechless!$"

CianwoodGym_Text_BlackbeltYoshiSeen:
	.string "My POKéMON and I are bound togeth-\n"
	.string "er by friendship.\p"
	.string "Our bond will never be broken!$"

CianwoodGym_Text_BlackbeltYoshiBeaten:
	.string "This isn't real!$"

CianwoodGym_Text_BlackbeltYoshiAfter:
	.string "You seem to have a strong bond\n"
	.string "with your POKéMON too!$"

CianwoodGym_Text_BlackbeltLaoSeen:
	.string "We martial artists fear nothing!$"

CianwoodGym_Text_BlackbeltLaoBeaten:
	.string "That's shocking!$"

CianwoodGym_Text_BlackbeltLaoAfter:
	.string "Fighting POKéMON are afraid of\n"
	.string "psychics…$"

CianwoodGym_Text_BlackbeltLungSeen:
	.string "My raging fists will shatter your\n"
	.string "POKéMON!$"

CianwoodGym_Text_BlackbeltLungBeaten:
	.string "I got shattered!$"

CianwoodGym_Text_BlackbeltLungAfter:
	.string "My POKéMON lost…\n"
	.string "My… my pride is shattered…$"
