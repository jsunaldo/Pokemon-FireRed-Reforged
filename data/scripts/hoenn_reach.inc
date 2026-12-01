@ v3-hoenn-reach: scripts replacing dropped Emerald warp-driving scripts (hand-written; the BFS model is tools_hns/reach/hoenn_virtual.py)

@ ---------------------------------------------------------------- Route 112 <-> Mt. Chimney cable car
@ The cable car animation (special CableCar) was not ported. The attendants do the ride as a fade + warp between the two stations,
@ the player lands on the tile in front of the other attendant, as after a real ride.
Route112_CableCarStation_EventScript_Attendant::
	lock
	faceplayer
	msgbox Route112_CableCarStation_Text_CableCarReadyGetOn, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, YES, Route112_CableCarStation_EventScript_RideCableCar
	msgbox Route112_CableCarStation_Text_RideAnotherTime, MSGBOX_DEFAULT
	release
	end

Route112_CableCarStation_EventScript_RideCableCar::
	msgbox Route112_CableCarStation_Text_StepThisWay, MSGBOX_DEFAULT
	closemessage
	fadescreen FADE_TO_BLACK
	playse SE_ESCALATOR
	delay 60
	warp MAP_MT_CHIMNEY_CABLE_CAR_STATION, 255, 6, 7
	waitstate
	release
	end

MtChimney_CableCarStation_EventScript_Attendant::
	lock
	faceplayer
	msgbox MtChimney_CableCarStation_Text_CableCarReadyGetOn, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, YES, MtChimney_CableCarStation_EventScript_RideCableCar
	msgbox MtChimney_CableCarStation_Text_RideAnotherTime, MSGBOX_DEFAULT
	release
	end

MtChimney_CableCarStation_EventScript_RideCableCar::
	msgbox MtChimney_CableCarStation_Text_StepThisWay, MSGBOX_DEFAULT
	closemessage
	fadescreen FADE_TO_BLACK
	playse SE_ESCALATOR
	delay 60
	warp MAP_ROUTE112_CABLE_CAR_STATION, 255, 6, 7
	waitstate
	release
	end

Route112_CableCarStation_Text_CableCarReadyGetOn:
	.string "The CABLE CAR is ready to go up.\n"
	.string "Would you like to be on it?$"

Route112_CableCarStation_Text_StepThisWay:
	.string "Please step this way.$"

Route112_CableCarStation_Text_RideAnotherTime:
	.string "Please ride with us another time.$"

MtChimney_CableCarStation_Text_CableCarReadyGetOn:
	.string "The CABLE CAR is ready to go down.\n"
	.string "Would you like to be on it?$"

MtChimney_CableCarStation_Text_StepThisWay:
	.string "Please step this way.$"

MtChimney_CableCarStation_Text_RideAnotherTime:
	.string "Please ride with us another time.$"
