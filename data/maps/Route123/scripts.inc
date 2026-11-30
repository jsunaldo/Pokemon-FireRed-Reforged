Route123_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Hoenn_OnTransition_HideTrainerStubs
	.byte 0

Route123_EventScript_Item20::
	finditem ITEM_CALCIUM
	end

Route123_EventScript_GigaDrainGirl::
	msgbox Hoenn_Text_NpcStub, MSGBOX_NPC
	end

Route123_EventScript_Item31::
	finditem ITEM_ULTRA_BALL
	end

Route123_EventScript_Item32::
	finditem ITEM_ELIXIR
	end

Route123_EventScript_Item39::
	finditem ITEM_PP_UP
	end

Route123_EventScript_Item42::
	finditem ITEM_REVIVAL_HERB
	end

Route123_EventScript_RouteSignMtPyre::
	msgbox Route123_Text_RouteSignMtPyre, MSGBOX_SIGN
	end

Route123_EventScript_RouteSign::
	msgbox Route123_Text_RouteSign, MSGBOX_SIGN
	end

Route123_EventScript_BerryMastersHouseSign::
	msgbox Route123_Text_BerryMastersHouse, MSGBOX_SIGN
	end

Route123_Text_RouteSignMtPyre:
	.string "{UP_ARROW} MT. PYRE\n"
	.string "“Forbidden to the faint of heart.”$"

Route123_Text_RouteSign:
	.string "{RIGHT_ARROW} ROUTE 123\n"
	.string "{LEFT_ARROW} ROUTE 118$"

Route123_Text_BerryMastersHouse:
	.string "BERRY MASTER'S HOUSE$"
