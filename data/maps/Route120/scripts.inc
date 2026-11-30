Route120_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Hoenn_OnTransition_HideTrainerStubs
	.byte 0

Route120_EventScript_Item15::
	finditem ITEM_NUGGET
	end

Route120_EventScript_Item21::
	finditem ITEM_FULL_HEAL
	end

Route120_EventScript_BerryBeauty::
	msgbox Hoenn_Text_NpcStub, MSGBOX_NPC
	end

Route120_EventScript_Item27::
	finditem ITEM_NEST_BALL
	end

Route120_EventScript_Item28::
	finditem ITEM_HYPER_POTION
	end

Route120_EventScript_Item43::
	finditem ITEM_REVIVE
	end

Route120_EventScript_RouteSignFortree::
	msgbox Route120_Text_RouteSignFortree, MSGBOX_SIGN
	end

Route120_EventScript_RouteSign121::
	msgbox Route120_Text_RouteSign121, MSGBOX_SIGN
	end

Route120_Text_RouteSignFortree:
	.string "ROUTE 120\n"
	.string "{LEFT_ARROW} FORTREE CITY$"

Route120_Text_RouteSign121:
	.string "{RIGHT_ARROW} ROUTE 121\n"
	.string "{LEFT_ARROW} ROUTE 120$"
