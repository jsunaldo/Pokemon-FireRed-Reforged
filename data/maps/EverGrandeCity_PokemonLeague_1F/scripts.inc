EverGrandeCity_PokemonLeague_1F_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, EverGrandeCity_PokemonLeague_1F_OnTransition
	.byte 0

EverGrandeCity_PokemonLeague_1F_OnTransition:
	setrespawn HEAL_LOCATION_HOENN_EVER_GRANDE_LEAGUE
	@ Turned off after the Hall of Fame save without saving again: the League was never reset.
	call_if_eq VAR_HLEAGUE_STATE, 6, HoennLeague_EventScript_Reset
	call_if_unset FLAG_HLEAGUE_ENTERED, EverGrandeCity_PokemonLeague_1F_EventScript_GuardsBlockDoor
	end

EverGrandeCity_PokemonLeague_1F_EventScript_GuardsBlockDoor::
	setobjectxyperm LOCALID_HLEAGUE_GUARD_1, 9, 2
	setobjectxyperm LOCALID_HLEAGUE_GUARD_2, 10, 2
	return


EverGrandeCity_PokemonLeague_1F_EventScript_Nurse::
	lock
	faceplayer
	call EventScript_PkmnCenterNurse
	release
	end

EverGrandeCity_PokemonLeague_1F_EventScript_Clerk1::
	goto_if_questlog EventScript_ReleaseEnd
	lock
	faceplayer
	message Text_MayIHelpYou
	waitmessage
	pokemart EverGrandeCity_PokemonLeague_1F_Mart_Items1
	msgbox Text_PleaseComeAgain
	release
	end

	.align 2
EverGrandeCity_PokemonLeague_1F_Mart_Items1::
	.2byte ITEM_ULTRA_BALL
	.2byte ITEM_HYPER_POTION
	.2byte ITEM_MAX_POTION
	.2byte ITEM_FULL_RESTORE
	.2byte ITEM_FULL_HEAL
	.2byte ITEM_REVIVE
	.2byte ITEM_MAX_REPEL
	.2byte ITEM_TM30_SHADOW_BALL
	.2byte ITEM_TM23_IRON_TAIL
	.2byte ITEM_TM36_SLUDGE_BOMB
	.2byte ITEM_TM37_SANDSTORM
	.2byte ITEM_TM18_RAIN_DANCE
	.2byte ITEM_TM11_SUNNY_DAY
	.2byte ITEM_TM07_HAIL
	.2byte ITEM_TM21_FRUSTRATION
	.2byte ITEM_TM27_RETURN
	.2byte ITEM_BLACK_GLASSES
	.2byte ITEM_SPELL_TAG
	.2byte ITEM_NONE
	release
	end

EverGrandeCity_PokemonLeague_1F_EventScript_DoorGuard::
	lockall
	goto_if_set FLAG_HLEAGUE_ENTERED, EverGrandeCity_PokemonLeague_1F_EventScript_GoForth
	getplayerxy VAR_TEMP_0, VAR_TEMP_1
	call_if_ge VAR_TEMP_0, 11, EverGrandeCity_PokemonLeague_1F_EventScript_PlayerMoveToFrontFromRight
	call_if_le VAR_TEMP_0, 8, EverGrandeCity_PokemonLeague_1F_EventScript_PlayerMoveToFrontFromLeft
	message EverGrandeCity_PokemonLeague_1F_Text_MustHaveAllGymBadges
	waitmessage
	delay 120
	goto_if_unset FLAG_BADGE_HOENN_STONE, EverGrandeCity_PokemonLeague_1F_EventScript_NotAllBadges
	goto_if_unset FLAG_BADGE_HOENN_KNUCKLE, EverGrandeCity_PokemonLeague_1F_EventScript_NotAllBadges
	goto_if_unset FLAG_BADGE_HOENN_DYNAMO, EverGrandeCity_PokemonLeague_1F_EventScript_NotAllBadges
	goto_if_unset FLAG_BADGE_HOENN_HEAT, EverGrandeCity_PokemonLeague_1F_EventScript_NotAllBadges
	goto_if_unset FLAG_BADGE_HOENN_BALANCE, EverGrandeCity_PokemonLeague_1F_EventScript_NotAllBadges
	goto_if_unset FLAG_BADGE_HOENN_FEATHER, EverGrandeCity_PokemonLeague_1F_EventScript_NotAllBadges
	goto_if_unset FLAG_BADGE_HOENN_MIND, EverGrandeCity_PokemonLeague_1F_EventScript_NotAllBadges
	goto_if_unset FLAG_BADGE_HOENN_RAIN, EverGrandeCity_PokemonLeague_1F_EventScript_NotAllBadges
	closemessage
	applymovement LOCALID_HLEAGUE_GUARD_1, EverGrandeCity_PokemonLeague_1F_Movement_LeftGuardOutOfWay
	applymovement LOCALID_HLEAGUE_GUARD_2, EverGrandeCity_PokemonLeague_1F_Movement_RightGuardOutOfWay
	waitmovement 0
	delay 10
	playfanfare MUS_OBTAIN_BADGE
	message EverGrandeCity_PokemonLeague_1F_Text_GoForth
	waitmessage
	waitfanfare
	waitbuttonpress
	closemessage
	copyobjectxytoperm LOCALID_HLEAGUE_GUARD_1
	copyobjectxytoperm LOCALID_HLEAGUE_GUARD_2
	setflag FLAG_HLEAGUE_ENTERED
	releaseall
	end

EverGrandeCity_PokemonLeague_1F_EventScript_PlayerMoveToFrontFromRight::
	applymovement LOCALID_PLAYER, EverGrandeCity_PokemonLeague_1F_Movement_MoveToFrontFromRight
	waitmovement 0
	return

EverGrandeCity_PokemonLeague_1F_EventScript_PlayerMoveToFrontFromLeft::
	applymovement LOCALID_PLAYER, EverGrandeCity_PokemonLeague_1F_Movement_MoveToFrontFromLeft
	waitmovement 0
	return

EverGrandeCity_PokemonLeague_1F_EventScript_NotAllBadges::
	playse SE_FAILURE
	msgbox EverGrandeCity_PokemonLeague_1F_Text_HaventObtainedAllBadges, MSGBOX_DEFAULT
	releaseall
	end

EverGrandeCity_PokemonLeague_1F_EventScript_GoForth::
	applymovement VAR_LAST_TALKED, Common_Movement_FacePlayer
	waitmovement 0
	msgbox EverGrandeCity_PokemonLeague_1F_Text_GoForth, MSGBOX_DEFAULT
	closemessage
	applymovement VAR_LAST_TALKED, Common_Movement_FaceOriginalDirection
	waitmovement 0
	releaseall
	end

EverGrandeCity_PokemonLeague_1F_Movement_LeftGuardOutOfWay:
	walk_left
	walk_in_place_faster_down
	step_end
EverGrandeCity_PokemonLeague_1F_Movement_RightGuardOutOfWay:
	walk_right
	walk_in_place_faster_down
	step_end
EverGrandeCity_PokemonLeague_1F_Movement_MoveToFrontFromRight:
	walk_down
	walk_left
	walk_in_place_faster_up
	step_end
EverGrandeCity_PokemonLeague_1F_Movement_MoveToFrontFromLeft:
	walk_down
	walk_right
	walk_in_place_faster_up
	step_end

EverGrandeCity_PokemonLeague_1F_Text_MustHaveAllGymBadges:
	.string "Beyond this point, only those\n"
	.string "TRAINERS who have collected all\l"
	.string "the GYM BADGES are permitted to\l"
	.string "enter.\p"
	.string "TRAINER, let us confirm that you\n"
	.string "have all the GYM BADGES.$"

EverGrandeCity_PokemonLeague_1F_Text_HaventObtainedAllBadges:
	.string "You haven't obtained all the\n"
	.string "BADGES.\p"
	.string "If you're bound for the POKéMON\n"
	.string "LEAGUE, you must return with them.$"

EverGrandeCity_PokemonLeague_1F_Text_GoForth:
	.string "TRAINER! Believe in yourself and\n"
	.string "your POKéMON, and go forth!$"
