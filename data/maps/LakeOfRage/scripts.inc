LakeOfRage_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, LakeOfRage_OnTransition
	.byte 0

@ v3 Rocket arc: Lance and the "old man" (Giovanni in disguise) wait here only between the red GYARADOS and the answer.
LakeOfRage_OnTransition::
	setflag FLAG_HIDE_LAKE_LOIS_PRE
	setflag FLAG_HIDE_LAKE_LOIS_POST
	goto_if_ge VAR_ROCKET_ARC, ROCKET_ARC_GYARADOS_DONE, LakeOfRage_OnTransition_LoisPost
	clearflag FLAG_HIDE_LAKE_LOIS_PRE
	goto LakeOfRage_OnTransition_LoisDone
LakeOfRage_OnTransition_LoisPost::
	clearflag FLAG_HIDE_LAKE_LOIS_POST
LakeOfRage_OnTransition_LoisDone::
	setflag FLAG_HIDE_LAKE_RAGE_LANCE
	setflag FLAG_HIDE_LAKE_RAGE_GIOVANNI
	setflag FLAG_HIDE_LAKE_RAGE_GIOVANNI_REVEAL
	goto_if_ne VAR_ROCKET_ARC, ROCKET_ARC_GYARADOS_DONE, LakeOfRage_OnTransition_Done
	clearflag FLAG_HIDE_LAKE_RAGE_LANCE
	clearflag FLAG_HIDE_LAKE_RAGE_GIOVANNI
LakeOfRage_OnTransition_Done::
	goto_if_eq VAR_ROCKET_ARC, 0, LakeOfRage_OnTransition_End
	setflag FLAG_HIDE_LAKE_RAGE_GYARADOS
LakeOfRage_OnTransition_End::
	end

LakeOfRage_EventScript_RedGyarados::
	lock
	faceplayer
	msgbox LakeOfRage_Text_GyaradosCry, MSGBOX_DEFAULT
	waitmessage
	playmoncry SPECIES_GYARADOS, CRY_MODE_ENCOUNTER
	delay 40
	waitmoncry
	special CreateRedGyarados
	dowildbattle
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_eq VAR_RESULT, B_OUTCOME_WON, LakeOfRage_EventScript_RedGyaradosDown
	goto_if_eq VAR_RESULT, B_OUTCOME_CAUGHT, LakeOfRage_EventScript_RedGyaradosDown
	release
	end

LakeOfRage_EventScript_RedGyaradosDown::
	setflag FLAG_HIDE_LAKE_RAGE_GYARADOS
	removeobject LOCALID_RA_LAKE_GYARADOS
	giveitem ITEM_RED_SCALE
	goto_if_ne VAR_ROCKET_ARC, 0, LakeOfRage_EventScript_RedGyaradosDone
	setvar VAR_ROCKET_ARC, ROCKET_ARC_GYARADOS_DONE
	msgbox LakeOfRage_Text_LanceCallsOut, MSGBOX_DEFAULT
	closemessage
	clearflag FLAG_HIDE_LAKE_RAGE_LANCE
	clearflag FLAG_HIDE_LAKE_RAGE_GIOVANNI
	addobject LOCALID_RA_LAKE_LANCE
	addobject LOCALID_RA_LAKE_GIO
LakeOfRage_EventScript_RedGyaradosDone::
	release
	end

LakeOfRage_EventScript_Lance::
	lock
	faceplayer
	goto_if_set FLAG_ROCKET_LANCE_REFUSED, LakeOfRage_EventScript_LanceAskAgain
	msgbox LakeOfRage_Text_LanceForcedToEvolve, MSGBOX_DEFAULT
	closemessage
	turnobject LOCALID_RA_LAKE_GIO, DIR_NORTH
	msgbox LakeOfRage_Text_GioBefore, MSGBOX_DEFAULT
	closemessage
	turnobject LOCALID_RA_LAKE_LANCE, DIR_WEST
	msgbox LakeOfRage_Text_LanceIntro, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_RA_LAKE_LANCE, Common_Movement_FacePlayer
	waitmovement 0
	msgbox LakeOfRage_Text_LanceAsk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, LakeOfRage_EventScript_LanceRefused
LakeOfRage_EventScript_LanceAgreed::
	msgbox LakeOfRage_Text_LanceRadioSignal, MSGBOX_DEFAULT
	closemessage
	playse SE_M_TELEPORT
	fadescreen FADE_TO_BLACK
	setflag FLAG_HIDE_LAKE_RAGE_LANCE
	removeobject LOCALID_RA_LAKE_LANCE
	delay 30
	fadescreen FADE_FROM_BLACK
	@ the old man stays: he looks at the player, drops the disguise, and walks off
	applymovement LOCALID_RA_LAKE_GIO, Common_Movement_FacePlayer
	waitmovement 0
	applymovement LOCALID_RA_LAKE_GIO, Common_Movement_ExclamationMark
	waitmovement 0
	delay 30
	setflag FLAG_HIDE_LAKE_RAGE_GIOVANNI
	removeobject LOCALID_RA_LAKE_GIO
	clearflag FLAG_HIDE_LAKE_RAGE_GIOVANNI_REVEAL
	addobject LOCALID_RA_LAKE_GIO2
	applymovement LOCALID_RA_LAKE_GIO2, Common_Movement_FacePlayer
	waitmovement 0
	playse SE_PIN
	delay 30
	msgbox LakeOfRage_Text_GioReveal, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_RA_LAKE_GIO2, LakeOfRage_Movement_GioLeaves
	waitmovement 0
	setflag FLAG_HIDE_LAKE_RAGE_GIOVANNI_REVEAL
	removeobject LOCALID_RA_LAKE_GIO2
	setvar VAR_ROCKET_ARC, ROCKET_ARC_HELPING_LANCE
	release
	end

LakeOfRage_Movement_GioLeaves:
	walk_down
	walk_left
	walk_left
	walk_left
	walk_left
	walk_left
	walk_left
	walk_left
	walk_left
	walk_left
	step_end

LakeOfRage_EventScript_GioRevealed::
	release
	end

LakeOfRage_EventScript_LanceRefused::
	msgbox LakeOfRage_Text_LanceRefused, MSGBOX_DEFAULT
	setflag FLAG_ROCKET_LANCE_REFUSED
	release
	end

LakeOfRage_EventScript_LanceAskAgain::
	msgbox LakeOfRage_Text_LanceAskAgain, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, LakeOfRage_EventScript_LanceRefused
	goto LakeOfRage_EventScript_LanceAgreed

LakeOfRage_EventScript_Gio::
	lock
	turnobject LOCALID_RA_LAKE_GIO, DIR_NORTH
	msgbox LakeOfRage_Text_GioBefore, MSGBOX_DEFAULT
	msgbox LakeOfRage_Text_GioFamiliar, MSGBOX_DEFAULT
	release
	end

LakeOfRage_EventScript_Gramps::
	lock
	faceplayer
	goto_if_ge VAR_ROCKET_ARC, ROCKET_ARC_MAHOGANY_DONE, LakeOfRage_EventScript_GrampsAfter
	msgbox LakeOfRage_Text_Gramps, MSGBOX_DEFAULT
	release
	end

LakeOfRage_EventScript_GrampsAfter::
	msgbox LakeOfRage_Text_GrampsAfter, MSGBOX_DEFAULT
	release
	end

LakeOfRage_Text_GyaradosCry:
	.string "GYARADOS: Gyashaa!$"

LakeOfRage_Text_LanceCallsOut:
	.string "A voice calls across the lake.\p"
	.string "LANCE: {PLAYER}! Over here!$"

LakeOfRage_Text_LanceForcedToEvolve:
	.string "LANCE: {PLAYER}, I thought it might\n"
	.string "be you. I saw how you handled that\l"
	.string "red GYARADOS.\p"
	.string "A lake like this holds only a few\n"
	.string "GYARADOS. Now they're everywhere.\p"
	.string "Something is forcing the MAGIKARP\n"
	.string "here to evolve.$"

LakeOfRage_Text_LanceIntro:
	.string "LANCE: This man tipped me off to\n"
	.string "the rumors. He is a local, and he\l"
	.string "insisted on coming along.\p"
	.string "He has barely said a word, but he\n"
	.string "knows these waters well.\p"
	.string "...Something about the old man's\n"
	.string "stance seems oddly familiar.$"

LakeOfRage_Text_LanceAsk:
	.string "LANCE: You are the strongest trainer\n"
	.string "I know. I would not ask lightly.\p"
	.string "TEAM ROCKET broke up only recently.\n"
	.string "If a few of them are still at it,\l"
	.string "this is exactly their kind of work.\p"
	.string "Will you help us investigate?$"

LakeOfRage_Text_LanceRadioSignal:
	.string "LANCE: Good. It seems the MAGIKARP\n"
	.string "are being forced to evolve by a\l"
	.string "strange radio signal.\p"
	.string "The signal is coming from MAHOGANY\n"
	.string "TOWN, close by.\p"
	.string "We will be waiting for you there,\n"
	.string "{PLAYER}.$"

LakeOfRage_Text_LanceRefused:
	.string "LANCE: I see. If you change your\n"
	.string "mind, please come back and help us.$"

LakeOfRage_Text_LanceAskAgain:
	.string "LANCE: Hm? Have you decided to help\n"
	.string "us after all?$"

LakeOfRage_Text_GioBefore:
	.string "GYARADOS everywhere...\p"
	.string "I know it's them.$"

LakeOfRage_Text_GioFamiliar:
	.string "The old man glances your way, then\n"
	.string "back at the lake.\p"
	.string "That gravelly voice sounds oddly\n"
	.string "familiar...$"

LakeOfRage_Text_GioReveal:
	.string "GIOVANNI: Hmph. You see through me,\n"
	.string "{PLAYER}. No disguise fools you.\p"
	.string "I disbanded TEAM ROCKET. Yet word\n"
	.string "came that some of my former men\l"
	.string "are at work in JOHTO.\p"
	.string "I came to see it for myself.\p"
	.string "Say nothing to LANCE. This is my\n"
	.string "business.$"

LakeOfRage_Text_Gramps:
	.string "The GYARADOS are angry!\p"
	.string "It's a bad omen!$"

LakeOfRage_Text_GrampsAfter:
	.string "Hahah! The MAGIKARP are biting!$"

LakeOfRage_EventScript_Lass::
	msgbox LakeOfRage_Text_CooltrainerF, MSGBOX_NPC
	end

LakeOfRage_EventScript_Nerd::
	msgbox LakeOfRage_Text_SuperNerd, MSGBOX_NPC
	end

LakeOfRage_EventScript_Sign1::
	msgbox LakeOfRage_Text_Sign, MSGBOX_SIGN
	end

LakeOfRage_EventScript_Sign2::
	msgbox LakeOfRage_Text_FishingGuruSign, MSGBOX_SIGN
	end

LakeOfRage_Text_CooltrainerF:
    .string "Did my eyes deceive me? I saw a\n"
    .string "red GYARADOS in the LAKE…\p"
    .string "But I thought GYARADOS were\n"
    .string "usually blue?$"

LakeOfRage_Text_SuperNerd:
    .string "I heard this lake was made by\n"
    .string "rampaging GYARADOS.\p"
    .string "I wonder if there is any\n"
    .string "connection to their mass outbreak\l"
    .string "now?$"

LakeOfRage_Text_Sign:
    .string "LAKE OF RAGE,\n"
    .string "also known as GYARADOS LAKE.$"

LakeOfRage_Text_FishingGuruSign:
    .string "FISHING GURU'S HOUSE$"

LakeOfRage_EventScript_Andre::
	trainerbattle_single TRAINER_JR_ANDRE, LakeOfRage_Text_FisherAndreSeen, LakeOfRage_Text_FisherAndreBeaten
	msgbox LakeOfRage_Text_FisherAndreAfter, MSGBOX_AUTOCLOSE
	end

LakeOfRage_EventScript_Raymond::
	trainerbattle_single TRAINER_JR_RAYMOND, LakeOfRage_Text_FisherRaymondSeen, LakeOfRage_Text_FisherRaymondBeaten
	msgbox LakeOfRage_Text_FisherRaymondAfter, MSGBOX_AUTOCLOSE
	end

@ LOIS: two objects at the same spot (trainer sight needs trainerbattle first in the script). OnTransition shows the
@ "what happened to the red GYARADOS?" one only once VAR_ROCKET_ARC >= 1 (red GYARADOS gone); before that the pre one.
LakeOfRage_EventScript_Lois::
	trainerbattle_single TRAINER_JR_LOIS, LakeOfRage_Text_CooltrainerfLoisSeen, LakeOfRage_Text_CooltrainerfLoisBeaten
	msgbox LakeOfRage_Text_CooltrainerfLoisAfter, MSGBOX_AUTOCLOSE
	end

LakeOfRage_EventScript_LoisPre::
	trainerbattle_single TRAINER_JR_LOIS, LakeOfRage_Text_CooltrainerfLoisSeenPre, LakeOfRage_Text_CooltrainerfLoisBeaten
	msgbox LakeOfRage_Text_CooltrainerfLoisAfter, MSGBOX_AUTOCLOSE
	end

LakeOfRage_Text_CooltrainerfLoisSeenPre:
	.string "I heard there's a red GYARADOS\n"
	.string "in this lake.\p"
	.string "I came all this way to see it!\p"
	.string "While I wait for it to show\n"
	.string "up--let's battle!$"

LakeOfRage_EventScript_Aaron::
	trainerbattle_single TRAINER_JR_AARON, LakeOfRage_Text_CooltrainermAaronSeen, LakeOfRage_Text_CooltrainermAaronBeaten
	msgbox LakeOfRage_Text_CooltrainermAaronAfter, MSGBOX_AUTOCLOSE
	end

LakeOfRage_Text_FisherAndreSeen:
	.string "Let me battle with the POKéMON I\n"
	.string "just caught!$"

LakeOfRage_Text_FisherAndreBeaten:
	.string "I might be an expert angler, but\n"
	.string "I stink as a POKéMON trainer...$"

LakeOfRage_Text_FisherAndreAfter:
	.string "I won't lose as an angler! I catch\n"
	.string "POKéMON all day.$"

LakeOfRage_Text_FisherRaymondSeen:
	.string "No matter what I do, all I catch\n"
	.string "are the same POKéMON...$"

LakeOfRage_Text_FisherRaymondBeaten:
	.string "My line's all tangled up...$"

LakeOfRage_Text_FisherRaymondAfter:
	.string "Why can't I catch any good\n"
	.string "POKéMON?$"

LakeOfRage_Text_CooltrainerfLoisSeen:
	.string "What happened to the red\n"
	.string "GYARADOS?\p"
	.string "It's gone?\p"
	.string "Oh, darn. I came here for\n"
	.string "nothing?\p"
	.string "I know--let's battle!$"

LakeOfRage_Text_CooltrainerfLoisBeaten:
	.string "Good going!$"

LakeOfRage_Text_CooltrainerfLoisAfter:
	.string "Come to think of it, I've seen a\n"
	.string "pink BUTTERFREE.$"

LakeOfRage_Text_CooltrainermAaronSeen:
	.string "If a trainer spots another trainer,\n"
	.string "he has to make a challenge.\p"
	.string "That is our destiny.$"

LakeOfRage_Text_CooltrainermAaronBeaten:
	.string "Whew... Good battle.$"

LakeOfRage_Text_CooltrainermAaronAfter:
	.string "POKéMON and their trainer become\n"
	.string "powerful through constant battling.$"
