Route124_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Hoenn_OnTransition_HideTrainerStubs
	.byte 0

Route124_EventScript_Item5::
	finditem ITEM_RED_SHARD
	end

Route124_EventScript_Item6::
	finditem ITEM_BLUE_SHARD
	end

Route124_EventScript_Item7::
	finditem ITEM_YELLOW_SHARD
	end

Route124_EventScript_Item13::
	finditem ITEM_RED_SHARD
	end

Route124_EventScript_HuntersHouseSign::
	msgbox Route124_Text_HuntersHouse, MSGBOX_SIGN
	end

Route124_Text_HuntersHouse:
	.string "HUNTER'S HOUSE$"
