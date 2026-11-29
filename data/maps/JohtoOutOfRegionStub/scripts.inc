JohtoOutOfRegionStub_MapScripts::
	.byte 0

JohtoOutOfRegionStub_EventScript_Sign::
	msgbox JohtoOutOfRegionStub_Text_Sign, MSGBOX_NPC
	end

JohtoOutOfRegionStub_Text_Sign:
	.string "This door leads out of Johto.\n"
	.string "It is not open yet.\p"
	.string "Use the door to head back.$"
