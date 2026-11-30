MtSilver_SuicuneGrotto_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, BeastStory_Suicune_OnTransition
	map_script MAP_SCRIPT_ON_RESUME, BeastStory_Suicune_OnResume
	.byte 0

@ Hidden until the Burned Tower release (FLAG_BEASTS_RELEASED); static Lv 60 battle in data/scripts/johto_beast_story.inc.
@ v3 scene: the first time you walk up the spit (row 20, two tiles from the tip) or talk to Suicune, it runs across the lake
@ while the water shimmers silver-blue, lands back on the tip, then the usual cry + battle. Later visits (after a flee) get
@ just the short shimmer before the cry.
@ Shimmer special (SuicuneShimmerBlend): 0x8004 0 = whole screen to white / 1 = lake water to silver-blue, 0x8005 start coeff,
@ 0x8006 target coeff, 0x8007 frames per step minus one. Coeff 0 restores the real palette.
MtSilver_SuicuneGrotto_EventScript_SpitTrigger::
	setvar VAR_TEMP_0, 1
	goto_if_questlog EventScript_ReleaseEnd
	goto_if_set FLAG_BEASTS_HIDE_SUICUNE, EventScript_Return
	goto_if_set FLAG_BEASTS_SAW_SUICUNE_RUN, EventScript_Return
	lock
	setvar VAR_LAST_TALKED, LOCALID_MT_SILVER_SUICUNE_GROTTO_SUICUNE
	goto MtSilver_SuicuneGrotto_EventScript_LakeRun
	end

MtSilver_SuicuneGrotto_EventScript_Suicune::
	goto_if_questlog EventScript_ReleaseEnd
	lock
	goto_if_set FLAG_BEASTS_SAW_SUICUNE_RUN, MtSilver_SuicuneGrotto_EventScript_ShortShimmer
	goto MtSilver_SuicuneGrotto_EventScript_LakeRun
	end

MtSilver_SuicuneGrotto_EventScript_ShortShimmer::
	setvar VAR_0x8004, 1
	setvar VAR_0x8005, 0
	setvar VAR_0x8006, 11
	setvar VAR_0x8007, 2
	special SuicuneShimmerBlend
	delay 70
	setvar VAR_0x8005, 11
	setvar VAR_0x8006, 0
	setvar VAR_0x8007, 3
	special SuicuneShimmerBlend
	delay 50
	goto BeastStory_Suicune
	end

MtSilver_SuicuneGrotto_EventScript_LakeRun::
	setflag FLAG_BEASTS_SAW_SUICUNE_RUN
	delay 30
	applymovement LOCALID_MT_SILVER_SUICUNE_GROTTO_SUICUNE, MtSilver_SuicuneGrotto_Movement_Notice
	waitmovement 0
	delay 20
	special SpawnCameraObject
	applymovement LOCALID_MT_SILVER_SUICUNE_GROTTO_SUICUNE, MtSilver_SuicuneGrotto_Movement_RunOut
	applymovement OBJ_EVENT_ID_CAMERA, MtSilver_SuicuneGrotto_Movement_RunOut
	waitmovement LOCALID_MT_SILVER_SUICUNE_GROTTO_SUICUNE
	@ Mid-lake: soft white flash, then the water turns pale silver-blue and fades back while Suicune keeps running.
	applymovement LOCALID_MT_SILVER_SUICUNE_GROTTO_SUICUNE, MtSilver_SuicuneGrotto_Movement_RunLoop
	applymovement OBJ_EVENT_ID_CAMERA, MtSilver_SuicuneGrotto_Movement_RunLoop
	setvar VAR_0x8004, 0
	setvar VAR_0x8005, 0
	setvar VAR_0x8006, 9
	setvar VAR_0x8007, 0
	special SuicuneShimmerBlend
	delay 14
	setvar VAR_0x8005, 9
	setvar VAR_0x8006, 0
	special SuicuneShimmerBlend
	delay 16
	setvar VAR_0x8004, 1
	setvar VAR_0x8005, 0
	setvar VAR_0x8006, 11
	setvar VAR_0x8007, 2
	special SuicuneShimmerBlend
	delay 55
	setvar VAR_0x8005, 11
	setvar VAR_0x8006, 0
	setvar VAR_0x8007, 3
	special SuicuneShimmerBlend
	waitmovement LOCALID_MT_SILVER_SUICUNE_GROTTO_SUICUNE
	special RemoveCameraObject
	delay 30
	goto BeastStory_Suicune
	end

MtSilver_SuicuneGrotto_Movement_Notice:
	face_down
	delay_16
	delay_16
	face_up
	delay_8
	step_end

@ From the tip (23,18) north across the open water to (23,12).
MtSilver_SuicuneGrotto_Movement_RunOut:
	walk_faster_up
	walk_faster_up
	walk_faster_up
	walk_faster_up
	walk_faster_up
	walk_faster_up
	step_end

@ Out to the east pool, down, and back west along the spit's north edge, then onto the tip.
MtSilver_SuicuneGrotto_Movement_RunLoop:
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_down
	walk_faster_down
	walk_faster_down
	walk_faster_down
	walk_faster_down
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_down
	step_end
