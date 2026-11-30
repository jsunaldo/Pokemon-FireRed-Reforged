Route116_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Hoenn_OnTransition_HideTrainerStubs
	.byte 0

Route116_EventScript_Item6::
	finditem ITEM_ETHER
	end

Route116_EventScript_Item7::
	finditem ITEM_REPEL
	end

Route116_EventScript_Item14::
	finditem ITEM_HP_UP
	end

Route116_EventScript_Item19::
	finditem ITEM_X_SPECIAL
	end

Route116_EventScript_Item24::
	finditem ITEM_POTION
	end

Route116_EventScript_RouteSignRustboro::
	msgbox Route116_Text_RouteSignRustboro, MSGBOX_SIGN
	end

Route116_EventScript_RusturfTunnelSign::
	msgbox Route116_Text_RusturfTunnelSign, MSGBOX_SIGN
	end

Route116_EventScript_TunnelersRestHouseSign::
	msgbox Route116_Text_TunnelersRestHouse, MSGBOX_SIGN
	end

Route116_EventScript_TrainerTipsBToStopEvolution::
	msgbox Route116_Text_TrainerTipsBToStopEvolution, MSGBOX_SIGN
	end

Route116_EventScript_TrainerTipsBagHasPockets::
	msgbox Route116_Text_TrainerTipsBagHasPockets, MSGBOX_SIGN
	end

Route116_Text_RouteSignRustboro:
	.string "ROUTE 116\n"
	.string "{LEFT_ARROW} RUSTBORO CITY$"

Route116_Text_RusturfTunnelSign:
	.string "RUSTURF TUNNEL\n"
	.string "“Linking RUSTBORO and VERDANTURF\p"
	.string "“The tunnel project has been\n"
	.string "canceled.”$"

Route116_Text_TunnelersRestHouse:
	.string "TUNNELER'S REST HOUSE$"

Route116_Text_TrainerTipsBToStopEvolution:
	.string "TRAINER TIPS\p"
	.string "POKéMON can learn new moves in several\n"
	.string "ways. Use your POKéDEX to see your\l"
	.string "POKéMON's potential!$"

Route116_Text_TrainerTipsBagHasPockets:
	.string "TRAINER TIPS\p"
	.string "Each POKéMON NATURE increases one of\n"
	.string "their stats by 10% and lowers another\l"
	.string "by the same amount.\p"
	.string "When looking at their SUMMARY screen,\n"
	.string "the raised stat is shown in RED, while\l"
	.string "the lowered stat will be BLUE.$"
