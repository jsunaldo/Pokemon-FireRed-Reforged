SevenIsland_TanobyRuins_ViapoisChamber_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, SevenIsland_TanobyRuins_ViapoisChamber_OnTransition
	.byte 0

SevenIsland_TanobyRuins_ViapoisChamber_OnTransition::
	call EventScript_TryDarkenRuins
	@ Phantom ENTEI: only after the researcher reported all 28 letters, and only until it is beaten.
	call SevenIsland_TanobyRuins_ViapoisChamber_EventScript_SetPhantomFlags
	end

SevenIsland_TanobyRuins_ViapoisChamber_EventScript_SetPhantomFlags::
	clearflag FLAG_TANOBY_PHANTOM_BATTLE @ stale after a white-out mid-battle
	goto_if_unset FLAG_SYS_UNLOCKED_TANOBY_RUINS, SevenIsland_TanobyRuins_ViapoisChamber_EventScript_HidePhantom
	goto_if_unset FLAG_TANOBY_ALL_LETTERS, SevenIsland_TanobyRuins_ViapoisChamber_EventScript_HidePhantom
	goto_if_set FLAG_TANOBY_PHANTOM_DEFEATED, SevenIsland_TanobyRuins_ViapoisChamber_EventScript_PhantomBeaten
	clearflag FLAG_TANOBY_HIDE_PHANTOM
	setflag FLAG_TANOBY_HIDE_ASH
	return

SevenIsland_TanobyRuins_ViapoisChamber_EventScript_HidePhantom::
	setflag FLAG_TANOBY_HIDE_PHANTOM
	setflag FLAG_TANOBY_HIDE_ASH
	return

@ Beaten: the phantom stays gone; the SACRED ASH ball keeps whatever flag it has (cleared until picked up, set after).
SevenIsland_TanobyRuins_ViapoisChamber_EventScript_PhantomBeaten::
	setflag FLAG_TANOBY_HIDE_PHANTOM
	return


SevenIsland_TanobyRuins_ViapoisChamber_EventScript_Wall::
	goto_if_unset FLAG_SYS_UNLOCKED_TANOBY_RUINS, Tanoby_EventScript_WallDark
	setvar VAR_0x8004, 6
	goto Tanoby_EventScript_WallViapois
	end
