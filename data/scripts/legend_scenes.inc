@ v3 legendary encounter scenes (branch v3-legend-scenes), in the spirit of the Suicune lake run in MtSilver_SuicuneGrotto.
@ Each scene is called from the legend's own battle script just before setwildbattle; the battle, levels, flags and randomizer
@ handling are untouched. The first time plays the full scene and sets its FLAG_LSCENE_* flag (constants/flags.h, 2000..2047);
@ after a flee, the same legend plays a short version. Pieces: LegendTintPulse (screen tint), LegendSlideSprite (ease a sprite back
@ to its tile), ShakeScreen, movement scripts, SEs. All use VAR_LAST_TALKED (the legend the player just spoke to) as the object.
@ Macros: legendtint r, g, b, from, to, speed / legendshake y, x, count, frames / legendslide id, yoffset, frames per pixel
@ (asm/macros/event.inc). A tint coeff of 0 is the real palette, so every pulse must end on 0.

@ ---------------------------------------------------------------------------------------------------------------------
@ Raikou: storm. A bolt of lightning, Raikou hops back up the plateau, a second bolt, and it leaps down at you.
@ ---------------------------------------------------------------------------------------------------------------------

LegendScene_Raikou::
	goto_if_set FLAG_LSCENE_RAIKOU, LegendScene_Raikou_Short
	goto LegendScene_Raikou_Full

LegendScene_Raikou_Full::
	setflag FLAG_LSCENE_RAIKOU
	delay 45
	legendtint 31, 31, 31, 0, 14, 0
	playse SE_THUNDER
	delay 14
	legendtint 31, 31, 31, 14, 0, 1
	applymovement VAR_LAST_TALKED, LegendScene_Raikou_Movement_LeapBack
	waitmovement 0
	delay 55
	legendtint 31, 31, 22, 0, 14, 0
	playse SE_THUNDER2
	applymovement VAR_LAST_TALKED, LegendScene_Raikou_Movement_LeapDown
	delay 14
	legendtint 31, 31, 22, 14, 0, 2
	waitmovement 0
	legendshake 3, 0, 8, 2
	delay 60
	return

LegendScene_Raikou_Short::
	delay 15
	legendtint 31, 31, 31, 0, 14, 0
	playse SE_THUNDER
	delay 14
	legendtint 31, 31, 31, 14, 0, 1
	delay 40
	return

LegendScene_Raikou_Movement_LeapBack:
	face_down
	jump_up
	face_down
	step_end

LegendScene_Raikou_Movement_LeapDown:
	jump_down
	face_down
	step_end

@ ---------------------------------------------------------------------------------------------------------------------
@ Entei: the chamber quakes, the air glows orange like heat, Entei rears up and roars.
@ ---------------------------------------------------------------------------------------------------------------------

LegendScene_Entei::
	goto_if_set FLAG_LSCENE_ENTEI, LegendScene_Entei_Short
	goto LegendScene_Entei_Full

LegendScene_Entei_Full::
	setflag FLAG_LSCENE_ENTEI
	delay 20
	legendshake 0, 4, 14, 3
	delay 10
	legendtint 31, 14, 0, 0, 10, 3
	playse SE_M_FLAMETHROWER
	delay 40
	applymovement VAR_LAST_TALKED, LegendScene_Entei_Movement_Rear
	legendshake 0, 6, 12, 2
	waitmovement 0
	legendtint 31, 22, 4, 10, 12, 3
	delay 30
	legendtint 31, 14, 0, 12, 0, 3
	delay 55
	return

LegendScene_Entei_Short::
	delay 15
	legendshake 0, 4, 8, 3
	legendtint 31, 14, 0, 0, 10, 2
	delay 40
	legendtint 31, 14, 0, 10, 0, 2
	delay 40
	return

LegendScene_Entei_Movement_Rear:
	jump_in_place_down
	delay_8
	jump_in_place_down
	face_down
	step_end

@ ---------------------------------------------------------------------------------------------------------------------
@ Ho-Oh: the rainbow. The screen sweeps through the colours of the spectrum while Ho-Oh vanishes into the light, then it
@ glides back down onto the roof.
@ ---------------------------------------------------------------------------------------------------------------------

LegendScene_HoOh::
	goto_if_set FLAG_LSCENE_HOOH, LegendScene_HoOh_Short
	goto LegendScene_HoOh_Full

LegendScene_HoOh_Full::
	setflag FLAG_LSCENE_HOOH
	delay 20
	legendtint 31, 6, 6, 0, 8, 1
	playse SE_M_SACRED_FIRE
	delay 18
	legendtint 31, 18, 4, 8, 8, 0
	delay 14
	applymovement VAR_LAST_TALKED, LegendScene_Move_Hide
	legendtint 31, 31, 6, 8, 8, 0
	delay 14
	legendtint 8, 31, 10, 8, 8, 0
	delay 14
	legendtint 6, 28, 31, 8, 8, 0
	delay 14
	legendslide VAR_LAST_TALKED, -56, 2
	applymovement VAR_LAST_TALKED, LegendScene_Move_Show
	legendtint 8, 10, 31, 8, 8, 0
	delay 14
	legendtint 24, 8, 31, 8, 8, 0
	delay 14
	legendtint 31, 31, 31, 8, 8, 0
	delay 14
	legendtint 31, 31, 31, 8, 0, 3
	delay 90
	return

LegendScene_HoOh_Short::
	delay 15
	legendtint 31, 18, 4, 0, 8, 1
	delay 16
	legendtint 8, 31, 10, 8, 8, 0
	delay 14
	legendtint 8, 10, 31, 8, 8, 0
	delay 14
	legendtint 8, 10, 31, 8, 0, 2
	delay 40
	return

@ ---------------------------------------------------------------------------------------------------------------------
@ Lugia: the sea goes dark, the water heaves in waves, and Lugia rises out of it.
@ ---------------------------------------------------------------------------------------------------------------------

LegendScene_Lugia::
	goto_if_set FLAG_LSCENE_LUGIA, LegendScene_Lugia_Short
	goto LegendScene_Lugia_Full

LegendScene_Lugia_Full::
	setflag FLAG_LSCENE_LUGIA
	delay 15
	legendtint 1, 4, 12, 0, 12, 3
	delay 50
	playse SE_M_SURF
	legendshake 3, 0, 8, 7
	delay 45
	applymovement VAR_LAST_TALKED, LegendScene_Move_Hide
	waitmovement 0
	playse SE_M_WHIRLPOOL
	legendshake 5, 0, 10, 6
	delay 20
	legendslide VAR_LAST_TALKED, 40, 2
	applymovement VAR_LAST_TALKED, LegendScene_Move_Show
	delay 50
	legendtint 1, 4, 12, 12, 0, 3
	delay 90
	return

LegendScene_Lugia_Short::
	delay 15
	legendtint 1, 4, 12, 0, 8, 3
	playse SE_M_SURF
	legendshake 3, 0, 8, 7
	delay 45
	legendtint 1, 4, 12, 8, 0, 3
	delay 35
	return

@ ---------------------------------------------------------------------------------------------------------------------
@ Celebi: a green shimmer, and it floats in from above the shrine. First scene each time the shrine is used (a fled Celebi
@ shows only the shimmer next time).
@ ---------------------------------------------------------------------------------------------------------------------

LegendScene_Celebi::
	goto_if_set FLAG_LSCENE_CELEBI, LegendScene_Celebi_Short
	goto LegendScene_Celebi_Full

LegendScene_Celebi_Full::
	setflag FLAG_LSCENE_CELEBI
	applymovement LOCALID_LEGENDS_CELEBI, LegendScene_Move_Hide
	waitmovement 0
	setobjectxy LOCALID_LEGENDS_CELEBI, 32, 34
	delay 10
	legendtint 12, 31, 14, 0, 9, 3
	playse SE_M_MORNING_SUN
	delay 36
	applymovement LOCALID_LEGENDS_CELEBI, LegendScene_Move_Show
	waitmovement 0
	applymovement LOCALID_LEGENDS_CELEBI, LegendScene_Celebi_Movement_FloatIn
	delay 20
	legendtint 12, 31, 14, 9, 5, 4
	waitmovement LOCALID_LEGENDS_CELEBI
	legendtint 12, 31, 14, 5, 0, 3
	delay 32
	return

LegendScene_Celebi_Short::
	delay 10
	legendtint 12, 31, 14, 0, 8, 2
	playse SE_M_MORNING_SUN
	delay 30
	legendtint 12, 31, 14, 8, 0, 2
	delay 30
	return

LegendScene_Celebi_Movement_FloatIn:
	walk_slow_left
	walk_slow_down
	walk_slow_down
	walk_slow_down
	face_right
	step_end

@ ---------------------------------------------------------------------------------------------------------------------
@ Jirachi: a starlit twinkle (pale yellow / pale blue / white, flickering), called before and between the two white pulses.
@ ---------------------------------------------------------------------------------------------------------------------

LegendScene_Jirachi_Twinkle::
	legendtint 31, 31, 22, 0, 5, 0
	delay 8
	legendtint 22, 28, 31, 5, 5, 0
	delay 8
	legendtint 31, 31, 31, 5, 5, 0
	delay 6
	legendtint 31, 31, 22, 5, 2, 1
	delay 14
	legendtint 22, 28, 31, 2, 6, 0
	delay 8
	legendtint 31, 31, 22, 6, 6, 0
	delay 8
	legendtint 22, 28, 31, 6, 0, 1
	delay 16
	return

@ ---------------------------------------------------------------------------------------------------------------------
@ Deoxys: a red pulse, then it teleports in short hops (hide, show at a new tile) and settles at a new spot.
@ ---------------------------------------------------------------------------------------------------------------------

LegendScene_Deoxys::
	goto_if_set FLAG_LSCENE_DEOXYS, LegendScene_Deoxys_Short
	goto LegendScene_Deoxys_Full

LegendScene_Deoxys_Full::
	setflag FLAG_LSCENE_DEOXYS
	delay 20
	legendtint 31, 2, 2, 0, 10, 2
	playse SE_M_PSYBEAM
	delay 36
	call LegendScene_Deoxys_Hop1
	call LegendScene_Deoxys_Hop2
	call LegendScene_Deoxys_Hop3
	legendtint 31, 2, 2, 10, 0, 3
	delay 75
	return

LegendScene_Deoxys_Hop1::
	applymovement VAR_LAST_TALKED, LegendScene_Move_Hide
	waitmovement 0
	playse SE_M_TELEPORT
	setobjectxy VAR_LAST_TALKED, 10, 6
	applymovement VAR_LAST_TALKED, LegendScene_Move_Show
	waitmovement 0
	delay 32
	return

LegendScene_Deoxys_Hop2::
	applymovement VAR_LAST_TALKED, LegendScene_Move_Hide
	waitmovement 0
	playse SE_M_TELEPORT
	setobjectxy VAR_LAST_TALKED, 16, 6
	applymovement VAR_LAST_TALKED, LegendScene_Move_Show
	waitmovement 0
	delay 32
	return

LegendScene_Deoxys_Hop3::
	applymovement VAR_LAST_TALKED, LegendScene_Move_Hide
	waitmovement 0
	playse SE_M_TELEPORT
	setobjectxy VAR_LAST_TALKED, 11, 8
	applymovement VAR_LAST_TALKED, LegendScene_Move_Show
	waitmovement 0
	delay 32
	return

LegendScene_Deoxys_Short::
	delay 15
	legendtint 31, 2, 2, 0, 8, 2
	playse SE_M_TELEPORT
	delay 30
	legendtint 31, 2, 2, 8, 0, 2
	delay 30
	return

@ ---------------------------------------------------------------------------------------------------------------------
@ Light touch for the Kanto / Sevii static legendaries: one coloured flash (themed to the Pokemon) and its sound before the
@ existing cry + battle. Short enough to need no separate repeat version. Hooked just before the cry in each map script.
@ ---------------------------------------------------------------------------------------------------------------------

LegendScene_Touch_MEWTWO::
	delay 10
	legendtint 22, 8, 31, 0, 9, 1
	playse SE_M_PSYBEAM2
	delay 20
	legendtint 22, 8, 31, 9, 0, 2
	delay 45
	return

LegendScene_Touch_MEW::
	delay 10
	legendtint 31, 18, 28, 0, 9, 1
	playse SE_M_COSMIC_POWER
	delay 20
	legendtint 31, 18, 28, 9, 0, 2
	delay 45
	return

LegendScene_Touch_ARTICUNO::
	delay 10
	legendtint 16, 26, 31, 0, 9, 1
	playse SE_M_ICY_WIND
	delay 20
	legendtint 16, 26, 31, 9, 0, 2
	delay 45
	return

LegendScene_Touch_ZAPDOS::
	delay 10
	legendtint 31, 31, 16, 0, 9, 1
	playse SE_THUNDER
	delay 20
	legendtint 31, 31, 16, 9, 0, 2
	delay 45
	return

LegendScene_Touch_MOLTRES::
	delay 10
	legendtint 31, 14, 2, 0, 9, 1
	playse SE_M_SACRED_FIRE
	delay 20
	legendtint 31, 14, 2, 9, 0, 2
	delay 45
	return

LegendScene_Touch_KYOGRE::
	delay 10
	legendtint 4, 10, 31, 0, 9, 1
	playse SE_M_SURF
	delay 20
	legendtint 4, 10, 31, 9, 0, 2
	delay 45
	return

LegendScene_Touch_GROUDON::
	delay 10
	legendtint 31, 4, 2, 0, 9, 1
	playse SE_M_EARTHQUAKE
	legendshake 0, 4, 8, 3
	delay 20
	legendtint 31, 4, 2, 9, 0, 2
	delay 45
	return

LegendScene_Touch_RAYQUAZA::
	delay 10
	legendtint 6, 28, 12, 0, 9, 1
	playse SE_M_DRAGON_RAGE
	delay 20
	legendtint 6, 28, 12, 9, 0, 2
	delay 45
	return

LegendScene_Touch_REGIROCK::
	delay 10
	legendtint 22, 14, 6, 0, 9, 1
	playse SE_M_EARTHQUAKE
	delay 20
	legendtint 22, 14, 6, 9, 0, 2
	delay 45
	return

LegendScene_Touch_REGICE::
	delay 10
	legendtint 14, 26, 31, 0, 9, 1
	playse SE_M_ICY_WIND
	delay 20
	legendtint 14, 26, 31, 9, 0, 2
	delay 45
	return

LegendScene_Touch_REGISTEEL::
	delay 10
	legendtint 22, 22, 26, 0, 9, 1
	playse SE_M_DETECT
	delay 20
	legendtint 22, 22, 26, 9, 0, 2
	delay 45
	return

LegendScene_Touch_LATIAS::
	delay 10
	legendtint 31, 10, 12, 0, 9, 1
	playse SE_M_PSYBEAM
	delay 20
	legendtint 31, 10, 12, 9, 0, 2
	delay 45
	return

LegendScene_Touch_LATIOS::
	delay 10
	legendtint 10, 12, 31, 0, 9, 1
	playse SE_M_PSYBEAM
	delay 20
	legendtint 10, 12, 31, 9, 0, 2
	delay 45
	return

@ ---------------------------------------------------------------------------------------------------------------------
@ shared movements
@ ---------------------------------------------------------------------------------------------------------------------

LegendScene_Move_Hide:
	set_invisible
	step_end

LegendScene_Move_Show:
	set_visible
	step_end
