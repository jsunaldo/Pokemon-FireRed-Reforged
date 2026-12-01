SafariZone_Southwest_MapScripts::
	.byte 0

SafariZone_Southwest_EventScript_Woman::
	msgbox SafariZone_Southwest_Text_Woman, MSGBOX_NPC
	end

SafariZone_Southwest_EventScript_Item1::
	finditem ITEM_MAX_REVIVE
	end

SafariZone_Southwest_EventScript_SignStub0::
	msgbox SafariZone_Southwest_Text_AreaSign, MSGBOX_SIGN
	end


SafariZone_Southwest_Text_Woman::
	.string "The REST HOUSE is just up ahead.\n"
	.string "Take a breather!$"

SafariZone_Southwest_Text_AreaSign::
	.string "SAFARI ZONE SOUTHWEST\n"
	.string "Marsh and pond. REST HOUSE ahead.$"
