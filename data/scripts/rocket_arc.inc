@ v3 Johto Rocket arc: shared scripts (whirlpool crossing, Radio Tower takeover flags). Story state: VAR_ROCKET_ARC.

@ ---------------------------------------------------------------- whirlpools (Route 41, Dragon's Den)
@ Four objects (one whirlpool sprite + three invisible blockers) share this script. With the WHIRL PADDLE in the bag the
@ player is carried 3 tiles across the 2x2 patch in the direction faced.
EventScript_Whirlpool::
	lockall
	checkitem ITEM_WHIRL_PADDLE
	goto_if_eq VAR_RESULT, FALSE, EventScript_CantWhirlpool
	msgbox Text_UseWhirlPaddle, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, EventScript_WhirlpoolDecline
	playse SE_M_WHIRLPOOL
	goto_if_eq VAR_FACING, DIR_NORTH, EventScript_WhirlpoolGoNorth
	goto_if_eq VAR_FACING, DIR_SOUTH, EventScript_WhirlpoolGoSouth
	goto_if_eq VAR_FACING, DIR_EAST, EventScript_WhirlpoolGoEast
	goto_if_eq VAR_FACING, DIR_WEST, EventScript_WhirlpoolGoWest
	releaseall
	end

EventScript_WhirlpoolGoNorth::
	applymovement OBJ_EVENT_ID_PLAYER, Movement_WhirlpoolNorth
	waitmovement 0
	releaseall
	end

EventScript_WhirlpoolGoSouth::
	applymovement OBJ_EVENT_ID_PLAYER, Movement_WhirlpoolSouth
	waitmovement 0
	releaseall
	end

EventScript_WhirlpoolGoEast::
	applymovement OBJ_EVENT_ID_PLAYER, Movement_WhirlpoolEast
	waitmovement 0
	releaseall
	end

EventScript_WhirlpoolGoWest::
	applymovement OBJ_EVENT_ID_PLAYER, Movement_WhirlpoolWest
	waitmovement 0
	releaseall
	end

EventScript_WhirlpoolDecline::
	releaseall
	end

EventScript_CantWhirlpool::
	msgbox Text_CantWhirlpool, MSGBOX_DEFAULT
	releaseall
	end

Movement_WhirlpoolNorth:
	slide_up
	slide_up
	slide_up
	step_end

Movement_WhirlpoolSouth:
	slide_down
	slide_down
	slide_down
	step_end

Movement_WhirlpoolEast:
	slide_right
	slide_right
	slide_right
	step_end

Movement_WhirlpoolWest:
	slide_left
	slide_left
	slide_left
	step_end

Text_CantWhirlpool:
	.string "The water is swirling and spinning\n"
	.string "around with a mighty roar.\p"
	.string "Nothing in the bag could get you\n"
	.string "across it.\p"
	.string "PROF. ELM in NEW BARK TOWN studies\n"
	.string "water. He might know a way across.$"

Text_UseWhirlPaddle:
	.string "The water is swirling and spinning\n"
	.string "around with a mighty roar.\p"
	.string "Paddle across with the WHIRL\n"
	.string "PADDLE?$"

@ ---------------------------------------------------------------- Radio Tower takeover
@ Called from every tower map's OnTransition: Rocket objects exist only while 3 <= VAR_ROCKET_ARC <= 5; the civilians (v3-emptysweep) are there the rest of the time,
@ and the real DIRECTOR sits in his office before the arc (arc < 3) and after it (arc >= 6).
EventScript_RadioTowerTakeoverFlags::
	setflag FLAG_HIDE_RADIO_TOWER_ROCKETS
	setflag FLAG_HIDE_RADIO_TOWER_GIOVANNI
	setflag FLAG_HIDE_RADIO_TOWER_DIRECTOR
	clearflag FLAG_HIDE_RADIO_TOWER_CIVILIANS
	goto_if_ge VAR_ROCKET_ARC, ROCKET_ARC_DISBANDED, EventScript_RadioTowerTakeoverFlags_Disbanded
	goto_if_ge VAR_ROCKET_ARC, ROCKET_ARC_MAHOGANY_DONE, EventScript_RadioTowerTakeoverFlags_Active
	clearflag FLAG_HIDE_RADIO_TOWER_DIRECTOR
	return

EventScript_RadioTowerTakeoverFlags_Active::
	clearflag FLAG_HIDE_RADIO_TOWER_ROCKETS
	setflag FLAG_HIDE_RADIO_TOWER_CIVILIANS
	goto_if_eq VAR_ROCKET_ARC, ROCKET_ARC_ARCHER_DOWN, EventScript_RadioTowerTakeoverFlags_ShowGiovanni
	return

EventScript_RadioTowerTakeoverFlags_ShowGiovanni::
	clearflag FLAG_HIDE_RADIO_TOWER_GIOVANNI
	return

EventScript_RadioTowerTakeoverFlags_Disbanded::
	clearflag FLAG_HIDE_RADIO_TOWER_DIRECTOR
	return
