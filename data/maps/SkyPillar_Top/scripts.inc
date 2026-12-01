SkyPillar_Top_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, SkyPillar_Top_OnTransition
	map_script MAP_SCRIPT_ON_RESUME, HLeg_OnResume
	.byte 0

SkyPillar_Top_OnTransition::
	call HLeg_Rayquaza_OnTransition
	end

