MeteorFalls_1F_1R_MapScripts::
	.byte 0

MeteorFalls_1F_1R_EventScript_Item0::
	finditem ITEM_TM23_IRON_TAIL
	end

MeteorFalls_1F_1R_EventScript_Item1::
	finditem ITEM_MOON_STONE
	end

MeteorFalls_1F_1R_EventScript_Item2::
	finditem ITEM_SUN_STONE
	end

MeteorFalls_1F_1R_EventScript_Item3::
	finditem ITEM_PP_UP
	end

MeteorFalls_1F_1R_EventScript_SignStub0::
	msgbox MeteorFalls_1F_1R_Text_SignStub0, MSGBOX_SIGN
	end

MeteorFalls_1F_1R_Text_SignStub0:
	.string "METEOR FALLS\p"
	.string "Watch your step on the wet rocks.$"
