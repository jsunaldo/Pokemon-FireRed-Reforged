LakeOfRage_MapScripts::
	.byte 0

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

LakeOfRage_EventScript_Lois::
	trainerbattle_single TRAINER_JR_LOIS, LakeOfRage_Text_CooltrainerfLoisSeen, LakeOfRage_Text_CooltrainerfLoisBeaten
	msgbox LakeOfRage_Text_CooltrainerfLoisAfter, MSGBOX_AUTOCLOSE
	end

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
