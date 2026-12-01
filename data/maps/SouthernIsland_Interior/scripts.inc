SouthernIsland_Interior_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, SouthernIsland_Interior_OnTransition
	map_script MAP_SCRIPT_ON_RESUME, HLeg_OnResume
	.byte 0

SouthernIsland_Interior_OnTransition::
	call HLeg_Latias_OnTransition
	end

