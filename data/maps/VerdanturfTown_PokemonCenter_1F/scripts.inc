VerdanturfTown_PokemonCenter_1F_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, VerdanturfTown_PokemonCenter_1F_OnTransition
	.byte 0

VerdanturfTown_PokemonCenter_1F_OnTransition:
	setrespawn HEAL_LOCATION_HOENN_VERDANTURF
	end

VerdanturfTown_PokemonCenter_1F_EventScript_Nurse::
	lock
	faceplayer
	call EventScript_PkmnCenterNurse
	release
	end

VerdanturfTown_PokemonCenter_1F_EventScript_Gentleman::
	msgbox VerdanturfTown_PokemonCenter_1F_Text_FaithInYourPokemon, MSGBOX_NPC
	end

VerdanturfTown_PokemonCenter_1F_EventScript_ExpertM::
	msgbox VerdanturfTown_PokemonCenter_1F_Text_VisitForBattleTent, MSGBOX_NPC
	end

VerdanturfTown_PokemonCenter_1F_EventScript_NpcStub3::
	lock
	faceplayer
	goto_if_set FLAG_HNPC_VERDANTURFTOWN_POKEMONCENTER_1F_NPCSTUB3, VerdanturfTown_PokemonCenter_1F_EventScript_NpcStub3_Taught
	msgbox VerdanturfTown_PokemonCenter_1F_Text_NpcStub3Intro, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, VerdanturfTown_PokemonCenter_1F_EventScript_NpcStub3_Declined
	call EventScript_CanOnlyBeLearnedOnce
	goto_if_eq VAR_RESULT, NO, VerdanturfTown_PokemonCenter_1F_EventScript_NpcStub3_Declined
	msgbox VerdanturfTown_PokemonCenter_1F_Text_NpcStub3Which
	setvar VAR_0x8005, MOVETUTOR_SWORDS_DANCE
	call EventScript_ChooseMoveTutorMon
	goto_if_eq VAR_RESULT, FALSE, VerdanturfTown_PokemonCenter_1F_EventScript_NpcStub3_Declined
	setflag FLAG_HNPC_VERDANTURFTOWN_POKEMONCENTER_1F_NPCSTUB3
	goto VerdanturfTown_PokemonCenter_1F_EventScript_NpcStub3_Taught
	end

VerdanturfTown_PokemonCenter_1F_EventScript_NpcStub3_Declined::
	msgbox VerdanturfTown_PokemonCenter_1F_Text_NpcStub3Declined
	release
	end

VerdanturfTown_PokemonCenter_1F_EventScript_NpcStub3_Taught::
	msgbox VerdanturfTown_PokemonCenter_1F_Text_NpcStub3Taught
	release
	end

VerdanturfTown_PokemonCenter_1F_Text_FaithInYourPokemon:
	.string "You can't consider yourself a real\n"
	.string "TRAINER if you don't have faith\l"
	.string "in your POKéMON.\p"
	.string "Only those people who can believe\n"
	.string "in their battling POKéMON can win\l"
	.string "through to the very end.$"

VerdanturfTown_PokemonCenter_1F_Text_VisitForBattleTent:
	.string "The reason anyone visits VERDANTURF\n"
	.string "is the BATTLE TENT. It's closed for\l"
	.string "renovation right now.\p"
	.string "Or did you come to see somebody?$"

VerdanturfTown_PokemonCenter_1F_Text_NpcStub3Intro:
	.string "I once taught a sharp, dancing move.\p"
	.string "I can teach one POKéMON SWORDS\n"
	.string "DANCE.\p"
	.string "It sharpens the body for a fierce\n"
	.string "attack.\p"
	.string "Care to learn it?$"

VerdanturfTown_PokemonCenter_1F_Text_NpcStub3Which:
	.string "Which POKéMON should learn it?$"

VerdanturfTown_PokemonCenter_1F_Text_NpcStub3Declined:
	.string "The blade is patient. Come back\n"
	.string "anytime.$"

VerdanturfTown_PokemonCenter_1F_Text_NpcStub3Taught:
	.string "SWORDS DANCE raises ATTACK sharply.\p"
	.string "Use it once, and every hit lands\n"
	.string "harder.$"
