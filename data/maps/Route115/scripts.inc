Route115_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Hoenn_OnTransition_HideTrainerStubs
	.byte 0

Route115_EventScript_Woman::
	msgbox Route115_Text_NeverKnowWhenCavePokemonWillAppear, MSGBOX_NPC
	end

Route115_EventScript_Item9::
	finditem ITEM_SUPER_POTION
	end

Route115_EventScript_Item10::
	finditem ITEM_TM01_FOCUS_PUNCH
	end

Route115_EventScript_Item11::
	finditem ITEM_IRON
	end

Route115_EventScript_Item15::
	finditem ITEM_GREAT_BALL
	end

Route115_EventScript_Item21::
	finditem ITEM_PP_UP
	end

Route115_EventScript_Item22::
	finditem ITEM_HEAL_POWDER
	end

Route115_EventScript_RouteSignRustboro::
	msgbox Route115_Text_RouteSignRustboro, MSGBOX_SIGN
	end

Route115_EventScript_MeteorFallsSign::
	msgbox Route115_Text_MeteorFallsSign, MSGBOX_SIGN
	end

Route115_Text_NeverKnowWhenCavePokemonWillAppear:
	.string "Exploring a cave isn't like walking\n"
	.string "on a road.\p"
	.string "You never know when wild POKéMON will\n"
	.string "appear. It's full of suspense.$"

Route115_Text_RouteSignRustboro:
	.string "ROUTE 115\n"
	.string "{DOWN_ARROW} RUSTBORO CITY$"

Route115_Text_MeteorFallsSign:
	.string "METEOR FALLS\n"
	.string "FALLARBOR TOWN THROUGH HERE$"
