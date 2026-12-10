IcePath_B1F_MapScripts::
	.byte 0

IcePath_B1F_EventScript_Sign::
	msgbox IcePath_B1F_Text_Sign, MSGBOX_SIGN
	end

IcePath_B1F_Text_Sign:
	.string "CAUTION: SLIPPERY ICE\n"
	.string "Once you start sliding, you can't\l"
	.string "stop until you hit something.$"
