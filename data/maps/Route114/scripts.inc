Route114_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Hoenn_OnTransition_HideTrainerStubs
	.byte 0

Route114_EventScript_Item8::
	finditem ITEM_RARE_CANDY
	end

Route114_EventScript_Item9::
	finditem ITEM_PROTEIN
	end

Route114_EventScript_RoarGentleman::
	msgbox Hoenn_Text_NpcStub, MSGBOX_NPC
	end

Route114_EventScript_Man::
	msgbox Hoenn_Text_NpcStub, MSGBOX_NPC
	end

Route114_EventScript_Item25::
	finditem ITEM_ENERGY_POWDER
	end

Route114_EventScript_MeteorFallsSign::
	msgbox Route114_Text_MeteorFallsSign, MSGBOX_SIGN
	end

Route114_EventScript_FossilManiacsHouseSign::
	msgbox Route114_Text_FossilManiacsHouseSign, MSGBOX_SIGN
	end

Route114_EventScript_LanettesHouseSign::
	msgbox Route114_Text_LanettesHouse, MSGBOX_SIGN
	end

Route114_Text_MeteorFallsSign:
	.string "METEOR FALLS\n"
	.string "RUSTBORO CITY THROUGH HERE$"

Route114_Text_FossilManiacsHouseSign:
	.string "FOSSIL MANIAC'S HOUSE\n"
	.string "“Fossils gratefully accepted!”$"

Route114_Text_LanettesHouse:
	.string "LANETTE'S HOUSE$"
