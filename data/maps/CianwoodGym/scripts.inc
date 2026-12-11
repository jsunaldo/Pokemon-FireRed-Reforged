CianwoodGym_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, CianwoodGym_OnTransition
	.byte 0

@ Gym trainers count as beaten once the leader is (Crystal/Emerald). Run on the leader's win and on map entry for old saves.
CianwoodGym_ClearTrainers::
	settrainerflag TRAINER_JGYM_NOB
	settrainerflag TRAINER_JGYM_YOSHI
	settrainerflag TRAINER_JGYM_LAO
	settrainerflag TRAINER_JGYM_LUNG
	return

@ Chuck's ace (POLIWRATH, redrawn from his party by sMapAces) stands at 11,2, where one of his rocks is. FLAG_TEMP_12 hides the
@ two rocks, FLAG_TEMP_13 hides the ace. Before the battle: rocks shown, ace hidden, and the ace appears in the scene after the
@ second rock breaks. After the win: rocks gone for good, ace shown. Both are temp flags, rebuilt on every entry.
CianwoodGym_OnTransition::
	call_if_set FLAG_BADGE_JOHTO_STORM, CianwoodGym_ClearTrainers
	goto_if_defeated TRAINER_JOHTO_LEADER_CHUCK, CianwoodGym_OnTransitionBeaten
	setflag FLAG_TEMP_13
	end

CianwoodGym_OnTransitionBeaten::
	setflag FLAG_TEMP_12
	end

.set LOCALID_CIANWOOD_CHUCK, 1
.set LOCALID_CIANWOOD_CHUCK_ROCK_RIGHT, 9
.set LOCALID_CIANWOOD_CHUCK_ROCK_LEFT, 10
.set LOCALID_CIANWOOD_CHUCK_ACE, 11

CianwoodGym_EventScript_Chuck::
	lock
	faceplayer
	goto_if_defeated TRAINER_JOHTO_LEADER_CHUCK, CianwoodGym_EventScript_ChuckBeaten
	msgbox CianwoodGym_Text_ChuckIntro1, MSGBOX_DEFAULT
	applymovement LOCALID_CIANWOOD_CHUCK, CianwoodGym_Movement_ChuckLeft
	waitmovement 0
	message CianwoodGym_Text_ChuckIntro2
	applymovement LOCALID_CIANWOOD_CHUCK_ROCK_LEFT, CianwoodGym_Movement_SmashRock
	playse SE_M_ROCK_THROW
	waitmovement 0
	delay 20
	applymovement LOCALID_CIANWOOD_CHUCK, CianwoodGym_Movement_ChuckRight
	waitmovement 0
	applymovement LOCALID_CIANWOOD_CHUCK_ROCK_RIGHT, CianwoodGym_Movement_SmashRock
	playse SE_M_ROCK_THROW
	waitmovement 0
	waitmessage
	removeobject LOCALID_CIANWOOD_CHUCK_ROCK_LEFT
	removeobject LOCALID_CIANWOOD_CHUCK_ROCK_RIGHT
	setflag FLAG_TEMP_12
	delay 20
	clearflag FLAG_TEMP_13
	addobject LOCALID_CIANWOOD_CHUCK_ACE
	special SetChampionAceEeveelution   @ redraw the new object as the ace species straight away
	delay 20
	turnobject LOCALID_CIANWOOD_CHUCK, DIR_SOUTH
	msgbox CianwoodGym_Text_ChuckIntro3, MSGBOX_DEFAULT
	trainerbattle_no_intro TRAINER_JOHTO_LEADER_CHUCK, CianwoodGym_Text_ChuckLoss
	goto CianwoodGym_EventScript_Defeated
	end

CianwoodGym_EventScript_ChuckBeaten::
	goto_if_unset FLAG_JOHTO_GOT_TM_STORM, CianwoodGym_EventScript_GiveTM
	goto_if_set FLAG_E4_ROUND2_CLEARED, JohtoRematch_EventScript_Chuck
	msgbox CianwoodGym_Text_ChuckAfter
	release
	end

CianwoodGym_EventScript_ChuckRock::
	end

CianwoodGym_Movement_ChuckLeft:
	jump_in_place_left
	step_end

CianwoodGym_Movement_ChuckRight:
	jump_in_place_right
	step_end

CianwoodGym_Movement_SmashRock:
	rock_smash_break
	step_end

CianwoodGym_EventScript_Defeated::
	message CianwoodGym_Text_GetStormBadge
	waitmessage
	playfanfare MUS_OBTAIN_BADGE
	waitfanfare
	waitbuttonpress
	msgbox JohtoCore_Text_StormBadgeSpeech
	call CianwoodGym_ClearTrainers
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

CianwoodGym_Text_ChuckIntro2:
	.string "CHUCK: Urggh!\n"
	.string "…\p"
	.string "Oooarrgh!$"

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
	.string "That's the STORMBADGE, proof that\n"
	.string "you beat the CIANWOOD GYM.\p"
	.string "I also want you to have this.$"

JohtoCore_Text_ReceivedTMStorm:
	.string "{PLAYER} received TM01 FOCUS PUNCH!$"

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

@ ---- sceneA: gym statues (Crystal) ----
CianwoodGym_EventScript_Statue::
	goto_if_set FLAG_BADGE_JOHTO_STORM, CianwoodGym_EventScript_StatueWinner
	msgbox CianwoodGym_Text_Statue, MSGBOX_SIGN
	end

CianwoodGym_EventScript_StatueWinner::
	msgbox CianwoodGym_Text_StatueWinner, MSGBOX_SIGN
	end

CianwoodGym_Text_Statue:
	.string "CIANWOOD CITY\n"
	.string "POKéMON GYM$"

CianwoodGym_Text_StatueWinner:
	.string "CIANWOOD CITY\n"
	.string "POKéMON GYM\l"
	.string "LEADER: CHUCK\p"
	.string "WINNING TRAINERS:\n"
	.string "{PLAYER}$"

