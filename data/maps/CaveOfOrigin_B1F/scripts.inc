CaveOfOrigin_B1F_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, CaveOfOrigin_B1F_OnTransition
	map_script MAP_SCRIPT_ON_RESUME, HLeg_OnResume
	.byte 0

CaveOfOrigin_B1F_OnTransition::
	call HLeg_Kyogre_OnTransition
	call HLeg_Groudon_OnTransition
	end

