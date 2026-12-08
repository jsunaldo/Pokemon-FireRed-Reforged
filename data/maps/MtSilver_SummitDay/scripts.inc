MtSilver_SummitDay_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, MtSilver_SummitDay_OnTransition
	.byte 0

@ v3 E4 round 2: RED waits at the summit once the player has beaten Elite Four round 2.
MtSilver_SummitDay_OnTransition::
	setflag FLAG_HIDE_SILVER_RED
	goto_if_unset FLAG_E4_ROUND2_CLEARED, MtSilver_SummitDay_OnTransitionEnd
	clearflag FLAG_HIDE_SILVER_RED
MtSilver_SummitDay_OnTransitionEnd::
	end

MtSilver_SummitDay_EventScript_Red::
	lock
	faceplayer
	goto_if_defeated TRAINER_RED_SILVER, MtSilver_SummitDay_EventScript_RedDone
	msgbox MtSilver_SummitDay_Text_RedIntro
	trainerbattle_no_intro TRAINER_RED_SILVER, MtSilver_SummitDay_Text_RedDefeat
	msgbox MtSilver_SummitDay_Text_RedPost
	release
	end

MtSilver_SummitDay_EventScript_RedDone::
	msgbox MtSilver_SummitDay_Text_RedPost
	release
	end


MtSilver_SummitDay_Text_RedIntro::
    .string "…\p"
    .string "RED stands at the summit, silent.\n"
    .string "He tips his cap and pulls out a POKé\l"
    .string "BALL.$"

MtSilver_SummitDay_Text_RedDefeat::
    .string "…!$"

MtSilver_SummitDay_Text_RedPost::
    .string "…\p"
    .string "RED gives a small nod, and says\n"
    .string "nothing.$"
