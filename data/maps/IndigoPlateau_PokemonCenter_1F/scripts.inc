IndigoPlateau_PokemonCenter_1F_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, IndigoPlateau_PokemonCenter_1F_OnTransition
	map_script MAP_SCRIPT_ON_RESUME, CableClub_OnResume
	.byte 0

IndigoPlateau_PokemonCenter_1F_OnTransition::
	setrespawn HEAL_LOCATION_INDIGO_PLATEAU
	call IndigoPlateau_PokemonCenter_1F_EventScript_LeagueOpen
	call_if_eq VAR_RESULT, FALSE, IndigoPlateau_PokemonCenter_1F_EventScript_BlockDoor
	end

IndigoPlateau_PokemonCenter_1F_EventScript_BlockDoor::
	setobjectxyperm LOCALID_LEAGUE_DOOR_GUARD, 4, 2
	return

@ VAR_RESULT = TRUE when walking into Lorelei's room leads to a battle. The rooms seal behind you, so the guard
@ must stand in the doorway whenever they would not (Jason walked in, Lorelei refused, no way out: 2026-12-09).
@ Jason 2026-12-09: after the first Champion win the League hinges ONLY on the eight Johto badges, and stays open
@ for replays once round 2 is cleared. Kanto gym rematches are for fun and gate nothing.
IndigoPlateau_PokemonCenter_1F_EventScript_LeagueOpen::
	setvar VAR_RESULT, TRUE
	goto_if_unset FLAG_SYS_GAME_CLEAR, EventScript_Return
	special CheckE4Round2Era                                          @ 8 Johto badges, or round 2 already cleared (replay)
	return

IndigoPlateau_PokemonCenter_1F_EventScript_DoorGuard::
	lock
	faceplayer
	goto_if_unset FLAG_SYS_GAME_CLEAR, IndigoPlateau_PokemonCenter_1F_EventScript_GoodLuck
	special CheckE4Round2Era
	goto_if_eq VAR_RESULT, FALSE, IndigoPlateau_PokemonCenter_1F_EventScript_NeedJohtoBadges
	goto_if_set FLAG_HOENN_LEAGUE_CLEARED, IndigoPlateau_PokemonCenter_1F_EventScript_HoennDone
	goto_if_set FLAG_E4_ROUND2_CLEARED, IndigoPlateau_PokemonCenter_1F_EventScript_AllRoundsDone
	msgbox IndigoPlateau_PokemonCenter_1F_Text_Round2Open
	release
	end

IndigoPlateau_PokemonCenter_1F_EventScript_AllRoundsDone::
	msgbox IndigoPlateau_PokemonCenter_1F_Text_AllRoundsDone
	call EventScript_GiveHoennTicket   @ retry for a ticket lost to a full pocket or a reset
	release
	end

IndigoPlateau_PokemonCenter_1F_EventScript_HoennDone::
	msgbox IndigoPlateau_PokemonCenter_1F_Text_HoennDone
	release
	end

IndigoPlateau_PokemonCenter_1F_EventScript_NeedJohtoBadges::
	specialvar VAR_RESULT, JohtoBadgeCountSpecial
	buffernumberstring STR_VAR_1, VAR_RESULT
	msgbox IndigoPlateau_PokemonCenter_1F_Text_NeedJohtoBadges
	call_if_unset FLAG_GOT_JOHTO_TICKET, IndigoPlateau_PokemonCenter_1F_EventScript_JohtoTicketHint
	release
	end

IndigoPlateau_PokemonCenter_1F_EventScript_JohtoTicketHint::
	msgbox IndigoPlateau_PokemonCenter_1F_Text_JohtoTicketHint
	return

IndigoPlateau_PokemonCenter_1F_EventScript_GoodLuck::
	msgbox IndigoPlateau_PokemonCenter_1F_Text_FaceEliteFourGoodLuck
	release
	end

IndigoPlateau_PokemonCenter_1F_EventScript_GymGuy::
	msgbox IndigoPlateau_PokemonCenter_1F_Text_GymGuyAdvice, MSGBOX_NPC
	end

IndigoPlateau_PokemonCenter_1F_EventScript_Clerk::
	goto_if_questlog EventScript_ReleaseEnd
	lock
	faceplayer
	message Text_MayIHelpYou
	waitmessage
	pokemart IndigoPlateau_PokemonCenter_1F_Items
	msgbox Text_PleaseComeAgain
	release
	end

	.align 2
IndigoPlateau_PokemonCenter_1F_Items::
	.2byte ITEM_ULTRA_BALL
	.2byte ITEM_HYPER_POTION
	.2byte ITEM_FULL_RESTORE
	.2byte ITEM_REVIVE
	.2byte ITEM_FULL_HEAL
	.2byte ITEM_ELIXIR
	.2byte ITEM_TM13_ICE_BEAM
	.2byte ITEM_TM24_THUNDERBOLT
	.2byte ITEM_TM35_FLAMETHROWER
	.2byte ITEM_TM19_GIGA_DRAIN
	.2byte ITEM_TM22_SOLAR_BEAM
	.2byte ITEM_TM31_BRICK_BREAK
	.2byte ITEM_TM39_ROCK_TOMB
	.2byte ITEM_NONE
	release
	end

IndigoPlateau_PokemonCenter_1F_EventScript_Nurse::
	lock
	faceplayer
	call EventScript_PkmnCenterNurse
	release
	end
