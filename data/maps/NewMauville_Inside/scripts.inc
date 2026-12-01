NewMauville_Inside_MapScripts::
	.byte 0

NewMauville_Inside_EventScript_Item0::
	finditem ITEM_ULTRA_BALL
	end

NewMauville_Inside_EventScript_Item1::
	finditem ITEM_ESCAPE_ROPE
	end

NewMauville_Inside_EventScript_Item2::
	finditem ITEM_THUNDER_STONE
	end

NewMauville_Inside_EventScript_Item3::
	finditem ITEM_FULL_HEAL
	end

NewMauville_Inside_EventScript_Item4::
	finditem ITEM_PARALYZE_HEAL
	end

NewMauville_Inside_EventScript_SignStub0::
	msgbox NewMauville_Inside_Text_SignStub0, MSGBOX_SIGN
	end

NewMauville_Inside_EventScript_SignStub1::
	msgbox NewMauville_Inside_Text_SignStub1, MSGBOX_SIGN
	end

NewMauville_Inside_EventScript_SignStub2::
	msgbox NewMauville_Inside_Text_SignStub2, MSGBOX_SIGN
	end

NewMauville_Inside_EventScript_SignStub3::
	msgbox NewMauville_Inside_Text_SignStub3, MSGBOX_SIGN
	end

NewMauville_Inside_EventScript_SignStub4::
	msgbox NewMauville_Inside_Text_SignStub4, MSGBOX_SIGN
	end

NewMauville_Inside_EventScript_SignStub5::
	msgbox NewMauville_Inside_Text_SignStub5, MSGBOX_SIGN
	end

NewMauville_Inside_EventScript_SignStub6::
	msgbox NewMauville_Inside_Text_SignStub6, MSGBOX_SIGN
	end

NewMauville_Inside_EventScript_SignStub7::
	msgbox NewMauville_Inside_Text_SignStub7, MSGBOX_SIGN
	end

NewMauville_Inside_Text_SignStub0:
	.string "The generator quieted down.$"

NewMauville_Inside_Text_SignStub1:
	.string "The generator quieted down.\p"
	.string "It hums softly.$"

NewMauville_Inside_Text_SignStub2:
	.string "The generator is off. It's cool to\n"
	.string "the touch now.$"

NewMauville_Inside_Text_SignStub3:
	.string "The generator quieted down.$"

NewMauville_Inside_Text_SignStub4:
	.string "The generator has stopped. Only a\n"
	.string "faint hum remains.$"

NewMauville_Inside_Text_SignStub5:
	.string "The generator quieted down.\p"
	.string "The room feels calm.$"

NewMauville_Inside_Text_SignStub6:
	.string "The generator quieted down.$"

NewMauville_Inside_Text_SignStub7:
	.string "The generator is idle now.$"
