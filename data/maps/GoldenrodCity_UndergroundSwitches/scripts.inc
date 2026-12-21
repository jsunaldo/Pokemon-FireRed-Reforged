GoldenrodCity_UndergroundSwitches_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Rocket2_OnTransition
	.byte 0

GoldenrodCity_UndergroundSwitches_EventScript_Panel::
	msgbox GoldenrodCity_UndergroundSwitches_Text_Panel, MSGBOX_SIGN
	end

GoldenrodCity_UndergroundSwitches_Text_Panel:
	.string "The switch is stuck fast.\n"
	.string "The shutters have been left open.$"
