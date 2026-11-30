BurnedTower_B1F_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, BurnedTower_B1F_OnTransition
	map_script MAP_SCRIPT_ON_FRAME_TABLE, BurnedTower_B1F_OnFrame
	.byte 0

@ v3 beast story: the first time the player walks into the basement the three beasts wake and flee (ported from Heart & Soul's
@ BurnedTower_B1F release scene; Silver and Eusine's walk-on are cut). Gate: none, so it is available as soon as the player can
@ reach Ecruteak. The scene sets FLAG_BEASTS_RELEASED, which unlocks the three beast homes, Eusine (outside the tower), the
@ Kimono Girl battles and Morty's Entei line. VAR_TEMP_1 stops the frame script from re-running on later visits.
BurnedTower_B1F_OnTransition:
	call_if_set FLAG_BEASTS_RELEASED, BurnedTower_B1F_AlreadyReleased
	call_if_unset FLAG_BEASTS_RELEASED, BurnedTower_B1F_BeastsPresent
	end

BurnedTower_B1F_AlreadyReleased::
	setflag FLAG_BEASTS_HIDE_CUTSCENE
	setvar VAR_TEMP_1, 1
	return

BurnedTower_B1F_BeastsPresent::
	clearflag FLAG_BEASTS_HIDE_CUTSCENE
	return

BurnedTower_B1F_OnFrame:
	map_script_2 VAR_TEMP_1, 0, BurnedTower_B1F_EventScript_ReleaseBeasts
	.2byte 0

BurnedTower_B1F_EventScript_ReleaseBeasts::
	lockall
	setvar VAR_TEMP_1, 1
	turnobject OBJ_EVENT_ID_PLAYER, DIR_WEST
	delay 60
	turnobject OBJ_EVENT_ID_PLAYER, DIR_EAST
	delay 60
	playse SE_PIN
	applymovement OBJ_EVENT_ID_PLAYER, Common_Movement_ExclamationMark
	waitmovement 0
	turnobject OBJ_EVENT_ID_PLAYER, DIR_NORTH
	delay 60
	playmoncry SPECIES_ENTEI, CRY_MODE_NORMAL
	applymovement LOCALID_BURNEDTOWER_B1F_ENTEI, BurnedTower_B1F_Movement_AwakenBeasts
	playse SE_LEDGE
	waitse
	playse SE_LEDGE
	waitse
	playse SE_LEDGE
	waitse
	waitmovement 0
	playmoncry SPECIES_RAIKOU, CRY_MODE_NORMAL
	applymovement LOCALID_BURNEDTOWER_B1F_RAIKOU, BurnedTower_B1F_Movement_AwakenBeasts
	playse SE_LEDGE
	waitse
	playse SE_LEDGE
	waitse
	playse SE_LEDGE
	waitse
	waitmovement 0
	playmoncry SPECIES_SUICUNE, CRY_MODE_NORMAL
	applymovement LOCALID_BURNEDTOWER_B1F_SUICUNE, BurnedTower_B1F_Movement_AwakenBeasts
	playse SE_LEDGE
	waitse
	playse SE_LEDGE
	waitse
	playse SE_LEDGE
	waitse
	waitmovement 0
	applymovement LOCALID_BURNEDTOWER_B1F_ENTEI, BurnedTower_B1F_Movement_EnteiLeave
	playse SE_LEDGE
	delay 30
	playse SE_LEDGE
	delay 30
	playse SE_LEDGE
	delay 30
	playse SE_LEDGE
	delay 30
	playse SE_LEDGE
	delay 30
	waitmovement 0
	applymovement LOCALID_BURNEDTOWER_B1F_RAIKOU, BurnedTower_B1F_Movement_RaikouLeave
	playse SE_LEDGE
	delay 30
	playse SE_LEDGE
	delay 30
	playse SE_LEDGE
	delay 30
	playse SE_LEDGE
	delay 30
	playse SE_LEDGE
	delay 30
	waitmovement 0
	applymovement LOCALID_BURNEDTOWER_B1F_SUICUNE, BurnedTower_B1F_Movement_SuicuneLeave
	delay 30
	playse SE_LEDGE
	delay 30
	playmoncry SPECIES_SUICUNE, CRY_MODE_NORMAL
	waitse
	playse SE_LEDGE
	delay 30
	playse SE_LEDGE
	delay 30
	playse SE_LEDGE
	delay 30
	playse SE_LEDGE
	delay 30
	playse SE_LEDGE
	waitmovement 0
	setflag FLAG_BEASTS_HIDE_CUTSCENE
	removeobject LOCALID_BURNEDTOWER_B1F_ENTEI
	removeobject LOCALID_BURNEDTOWER_B1F_RAIKOU
	removeobject LOCALID_BURNEDTOWER_B1F_SUICUNE
	delay 55
	setflag FLAG_BEASTS_RELEASED
	msgbox BurnedTower_B1F_Text_BeastsFled, MSGBOX_DEFAULT
	releaseall
	end

BurnedTower_B1F_Movement_AwakenBeasts:
	jump_in_place_down
	jump_in_place_down
	jump_in_place_down
	step_end

BurnedTower_B1F_Movement_EnteiLeave:
	jump_down
	jump_2_right
	jump_2_right
	jump_2_right
	jump_2_right
	step_end

BurnedTower_B1F_Movement_RaikouLeave:
	jump_down
	jump_2_left
	jump_2_left
	jump_2_left
	jump_2_left
	step_end

BurnedTower_B1F_Movement_SuicuneLeave:
	jump_2_down
	delay_8
	jump_in_place_right_left
	jump_in_place_right_left
	jump_left
	jump_2_down
	jump_2_down
	jump_2_down
	step_end

BurnedTower_B1F_Text_BeastsFled:
	.string "The three beasts burst from the\n"
	.string "ashes and fled into the wild!\p"
	.string "Someone is calling from outside\n"
	.string "the tower.$"
