SootopolisCity_PokemonCenter_1F_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, SootopolisCity_PokemonCenter_1F_OnTransition
	.byte 0

SootopolisCity_PokemonCenter_1F_OnTransition:
	setrespawn HEAL_LOCATION_HOENN_SOOTOPOLIS
	end

SootopolisCity_PokemonCenter_1F_EventScript_Nurse::
	lock
	faceplayer
	call EventScript_PkmnCenterNurse
	release
	end

SootopolisCity_PokemonCenter_1F_EventScript_Gentleman::
	msgbox SootopolisCity_PokemonCenter_1F_Text_Gentleman, MSGBOX_NPC
	end

SootopolisCity_PokemonCenter_1F_EventScript_Woman::
	msgbox SootopolisCity_PokemonCenter_1F_Text_Woman, MSGBOX_NPC
	end

SootopolisCity_PokemonCenter_1F_EventScript_NpcStub3::
	lock
	faceplayer
	goto_if_set FLAG_HNPC_SOOTOPOLISCITY_POKEMONCENTER_1F_NPCSTUB3, SootopolisCity_PokemonCenter_1F_EventScript_NpcStub3_Taught
	msgbox SootopolisCity_PokemonCenter_1F_Text_NpcStub3Intro, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, SootopolisCity_PokemonCenter_1F_EventScript_NpcStub3_Declined
	call EventScript_CanOnlyBeLearnedOnce
	goto_if_eq VAR_RESULT, NO, SootopolisCity_PokemonCenter_1F_EventScript_NpcStub3_Declined
	msgbox SootopolisCity_PokemonCenter_1F_Text_NpcStub3Which
	setvar VAR_0x8005, MOVETUTOR_COUNTER
	call EventScript_ChooseMoveTutorMon
	goto_if_eq VAR_RESULT, FALSE, SootopolisCity_PokemonCenter_1F_EventScript_NpcStub3_Declined
	setflag FLAG_HNPC_SOOTOPOLISCITY_POKEMONCENTER_1F_NPCSTUB3
	goto SootopolisCity_PokemonCenter_1F_EventScript_NpcStub3_Taught
	end

SootopolisCity_PokemonCenter_1F_EventScript_NpcStub3_Declined::
	msgbox SootopolisCity_PokemonCenter_1F_Text_NpcStub3Declined
	release
	end

SootopolisCity_PokemonCenter_1F_EventScript_NpcStub3_Taught::
	msgbox SootopolisCity_PokemonCenter_1F_Text_NpcStub3Taught
	release
	end

SootopolisCity_PokemonCenter_1F_Text_Gentleman:
	.string "WALLACE is the leader of this town's\n"
	.string "GYM, and he's one of the toughest\l"
	.string "TRAINERS in the whole HOENN region.$"

SootopolisCity_PokemonCenter_1F_Text_Woman:
	.string "Whenever, wherever, and whatever\n"
	.string "happens, I will always be friends\l"
	.string "with POKéMON.\p"
	.string "Because it's fun to be with\n"
	.string "POKéMON!$"

SootopolisCity_PokemonCenter_1F_Text_NpcStub3Intro:
	.string "I once taught a ferocious move.\p"
	.string "I can teach one POKéMON COUNTER.\p"
	.string "It takes a hit and returns it,\n"
	.string "doubled.\p"
	.string "Want to learn it?$"

SootopolisCity_PokemonCenter_1F_Text_NpcStub3Which:
	.string "Which POKéMON will learn it?$"

SootopolisCity_PokemonCenter_1F_Text_NpcStub3Declined:
	.string "Strength and spirit go together.\n"
	.string "Come back when you have both.$"

SootopolisCity_PokemonCenter_1F_Text_NpcStub3Taught:
	.string "COUNTER only works against physical\n"
	.string "hits.\p"
	.string "Wait, endure it, then answer back.$"
