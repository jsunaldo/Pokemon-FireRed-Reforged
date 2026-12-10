BurnedTower_B1F_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, BurnedTower_B1F_OnTransition
	map_script MAP_SCRIPT_ON_FRAME_TABLE, BurnedTower_B1F_OnFrame
	.byte 0

@ v3 beast story: the first time the player walks into the basement the three beasts wake and flee (ported from Heart & Soul's
@ BurnedTower_B1F release scene; Silver and Eusine's walk-on are cut). Gate: none, so it is available as soon as the player can
@ reach Ecruteak. The scene sets FLAG_BEASTS_RELEASED, which unlocks the three beast homes, Eusine (outside the tower), the
@ Kimono Girl battles and Morty's Entei line. VAR_TEMP_1 stops the frame script from re-running on later visits.
BurnedTower_B1F_OnTransition:
	setflag FLAG_BEASTS_HIDE_EUSINE_B1F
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
	@ The warp-in tiles are 10+ tiles from the beasts (they were off the 15x10 view); pan the camera onto the beasts first.
	getplayerxy VAR_0x8004, VAR_0x8005
	special SpawnCameraObject
	compare VAR_0x8004, 20
	call_if_ge BurnedTower_B1F_EventScript_PanFromEast
	call_if_lt BurnedTower_B1F_EventScript_PanFromSouth
	delay 20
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
	compare VAR_0x8004, 20
	call_if_ge BurnedTower_B1F_EventScript_PanBackToEast
	call_if_lt BurnedTower_B1F_EventScript_PanBackToSouth
	special RemoveCameraObject
	setflag FLAG_BEASTS_RELEASED
	msgbox BurnedTower_B1F_Text_BeastsFled, MSGBOX_DEFAULT
	@ Eusine (Crystal: he turns up here after the beasts flee). He walks in from just off screen, straight up to the player (both landing
	@ tiles have an open column to the south of them), talks, and walks back out. Plays once: part of this release scene.
	getplayerxy VAR_0x8004, VAR_0x8005
	compare VAR_0x8004, 20
	call_if_ge BurnedTower_B1F_EventScript_EusineStartEast
	call_if_lt BurnedTower_B1F_EventScript_EusineStartSouth
	clearflag FLAG_BEASTS_HIDE_EUSINE_B1F
	addobject LOCALID_BURNEDTOWER_B1F_EUSINE
	applymovement LOCALID_BURNEDTOWER_B1F_EUSINE, BurnedTower_B1F_Movement_EusineWalkUp
	waitmovement 0
	turnobject OBJ_EVENT_ID_PLAYER, DIR_SOUTH
	playse SE_PIN
	applymovement LOCALID_BURNEDTOWER_B1F_EUSINE, Common_Movement_ExclamationMark
	waitmovement 0
	delay 20
	msgbox BurnedTower_B1F_Text_Eusine, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_BURNEDTOWER_B1F_EUSINE, BurnedTower_B1F_Movement_EusineWalkDown
	waitmovement 0
	removeobject LOCALID_BURNEDTOWER_B1F_EUSINE
	setflag FLAG_BEASTS_HIDE_EUSINE_B1F
	releaseall
	end

BurnedTower_B1F_EventScript_EusineStartEast::
	setobjectxyperm LOCALID_BURNEDTOWER_B1F_EUSINE, 26, 13
	return

BurnedTower_B1F_EventScript_EusineStartSouth::
	setobjectxyperm LOCALID_BURNEDTOWER_B1F_EUSINE, 16, 18
	return

BurnedTower_B1F_Movement_EusineWalkUp:
	walk_up
	walk_up
	walk_up
	walk_up
	walk_up
	step_end

BurnedTower_B1F_Movement_EusineWalkDown:
	walk_down
	walk_down
	walk_down
	walk_down
	walk_down
	step_end

BurnedTower_B1F_EventScript_PanFromEast::
	applymovement LOCALID_CAMERA, BurnedTower_B1F_Movement_CameraFromEast
	waitmovement 0
	return

BurnedTower_B1F_EventScript_PanFromSouth::
	applymovement LOCALID_CAMERA, BurnedTower_B1F_Movement_CameraFromSouth
	waitmovement 0
	return

BurnedTower_B1F_EventScript_PanBackToEast::
	applymovement LOCALID_CAMERA, BurnedTower_B1F_Movement_CameraBackToEast
	waitmovement 0
	return

BurnedTower_B1F_EventScript_PanBackToSouth::
	applymovement LOCALID_CAMERA, BurnedTower_B1F_Movement_CameraBackToSouth
	waitmovement 0
	return

@ Camera target (16,9) frames all three beasts (14..18, 8..9) and their first jumps. Landing tiles: (26,7) east, (16,12) south.
BurnedTower_B1F_Movement_CameraFromEast:
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_fast_down
	walk_fast_down
	step_end

BurnedTower_B1F_Movement_CameraBackToEast:
	walk_fast_up
	walk_fast_up
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	step_end

BurnedTower_B1F_Movement_CameraFromSouth:
	walk_fast_up
	walk_fast_up
	walk_fast_up
	step_end

BurnedTower_B1F_Movement_CameraBackToSouth:
	walk_fast_down
	walk_fast_down
	walk_fast_down
	step_end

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
	.string "ashes and fled into the wild!$"

BurnedTower_B1F_Text_Eusine:
	.string "EUSINE: ...Did you see that?!\p"
	.string "RAIKOU, ENTEI and SUICUNE...\n"
	.string "They were sleeping down here!\p"
	.string "I have studied SUICUNE for years.\n"
	.string "It runs like the north wind.\p"
	.string "It must have gone to MT. SILVER,\n"
	.string "where the air is pure and cold.\p"
	.string "I'll keep searching for it.\n"
	.string "{PLAYER}, we will meet again!$"
