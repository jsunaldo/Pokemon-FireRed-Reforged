Route119_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Hoenn_OnTransition_HideTrainerStubs
	.byte 0

Route119_EventScript_Item16::
	finditem ITEM_SUPER_REPEL
	end

Route119_EventScript_Item17::
	finditem ITEM_ZINC
	end

Route119_EventScript_Item18::
	finditem ITEM_ELIXIR
	end

Route119_EventScript_Item19::
	finditem ITEM_LEAF_STONE
	end

Route119_EventScript_Item20::
	finditem ITEM_RARE_CANDY
	end

Route119_EventScript_Item21::
	finditem ITEM_HYPER_POTION
	end

Route119_EventScript_Boy1::
	msgbox Route119_Text_ThoughtFlyByCatchingBirdMons, MSGBOX_NPC
	end

Route119_EventScript_CyclingTriathleteM::
	msgbox Route119_Text_TallGrassSnaresBikeTires, MSGBOX_NPC
	end

Route119_EventScript_Item31::
	finditem ITEM_HYPER_POTION
	end

Route119_EventScript_Boy2::
	msgbox Route119_Text_CanYourMonMakeSecretBase, MSGBOX_NPC
	end

Route119_EventScript_Item40::
	finditem ITEM_NUGGET
	end

Route119_EventScript_Item41::
	finditem ITEM_ELIXIR
	end

Route119_EventScript_WeatherInstituteSign::
	msgbox Route119_Text_WeatherInstitute, MSGBOX_SIGN
	end

Route119_EventScript_RouteSignFortree::
	msgbox Route119_Text_RouteSignFortree, MSGBOX_SIGN
	end

Route119_EventScript_TrainerTipsDecoration::
	msgbox Route119_Text_TrainerTipsDecoration, MSGBOX_SIGN
	end

Route119_Text_ThoughtFlyByCatchingBirdMons:
	.string "I thought you FLY by catching a whole\n"
	.string "flock of BIRD POKéMON, and then\l"
	.string "hanging on to them somehow.\p"
	.string "But it turns out there's an HM move\n"
	.string "called FLY!\p"
	.string "I wish I'd known about that a long\n"
	.string "time ago…$"

Route119_Text_TallGrassSnaresBikeTires:
	.string "Tch…\n"
	.string "It's a no-go…\p"
	.string "The tall grass snares BIKE tires.\n"
	.string "There's no way you can cycle here.$"

Route119_Text_CanYourMonMakeSecretBase:
	.string "Can your POKéMON use its SECRET POWER\n"
	.string "on a big pile of grass and make a\l"
	.string "SECRET BASE?$"

Route119_Text_WeatherInstitute:
	.string "WEATHER INSTITUTE$"

Route119_Text_RouteSignFortree:
	.string "ROUTE 119\n"
	.string "{RIGHT_ARROW} FORTREE CITY$"

Route119_Text_TrainerTipsDecoration:
	.string "TRAINER TIPS\p"
	.string "Some POKéMON find better cover in\n"
	.string "certain weather.\p"
	.string "A SANDSTORM increases the SP. DEF of a\n"
	.string "ROCK type POKéMON and those with SAND\l"
	.string "VEIL, while HAIL gives extra DEFENSE to\l"
	.string "ICE types.$"
