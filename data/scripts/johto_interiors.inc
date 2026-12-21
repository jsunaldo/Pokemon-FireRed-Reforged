@ Text for background objects in Johto interiors (v3-jint).

JohtoInt_EventScript_WallClock::
	msgbox JohtoInt_Text_WallClock, MSGBOX_SIGN
	end

JohtoInt_Text_WallClock:
	.string "It's a wall clock.\n"
	.string "Tick, tock… Tick, tock…$"

JohtoInt_EventScript_UnownText::
	msgbox JohtoInt_Text_UnownText, MSGBOX_SIGN
	end

JohtoInt_Text_UnownText:
	.string "It's UNOWN text!$"

JohtoInt_EventScript_Bike::
	msgbox JohtoInt_Text_Bike, MSGBOX_SIGN
	end

JohtoInt_Text_Bike:
	.string "It's a shiny new BICYCLE!$"

JohtoItem_Find_KingsRock::
	finditem ITEM_KINGS_ROCK
	end
