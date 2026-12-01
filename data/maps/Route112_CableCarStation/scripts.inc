Route112_CableCarStation_MapScripts::
	.byte 0

Route112_CableCarStation_EventScript_Attendant::
	msgbox Route112_CableCarStation_Text_Attendant, MSGBOX_NPC
	end

Route112_CableCarStation_Text_Attendant:
	.string "The CABLE CAR is closed for upkeep.\p"
	.string "Please ride with us another time.$"
