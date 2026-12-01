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
@ shared movements
@ ---------------------------------------------------------------------------------------------------------------------

LegendScene_Move_Hide:
	set_invisible
	step_end

LegendScene_Move_Show:
	set_visible
	step_end
