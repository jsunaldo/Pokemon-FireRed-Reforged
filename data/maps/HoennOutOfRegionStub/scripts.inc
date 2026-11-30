HoennOutOfRegionStub_MapScripts::
	.byte 0

HoennOutOfRegionStub_EventScript_Sign::
	msgbox HoennOutOfRegionStub_Text_Sign, MSGBOX_NPC
	end

HoennOutOfRegionStub_Text_Sign:
	.string "This door leads somewhere HOENN\n"
	.string "has not opened yet.\p"
	.string "Use the door to head back.$"
