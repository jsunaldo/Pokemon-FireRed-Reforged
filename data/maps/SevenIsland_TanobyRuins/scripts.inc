SevenIsland_TanobyRuins_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, SevenIsland_TanobyRuins_OnTransition
	.byte 0

@ The UNOWN researcher only appears once the Tanoby Key puzzle has opened the ruins.
SevenIsland_TanobyRuins_OnTransition::
	goto_if_set FLAG_SYS_UNLOCKED_TANOBY_RUINS, SevenIsland_TanobyRuins_EventScript_ShowResearcher
	setflag FLAG_TANOBY_HIDE_RESEARCHER
	end

SevenIsland_TanobyRuins_EventScript_ShowResearcher::
	clearflag FLAG_TANOBY_HIDE_RESEARCHER
	end
