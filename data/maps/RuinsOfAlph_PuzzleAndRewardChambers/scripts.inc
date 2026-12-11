RuinsOfAlph_PuzzleAndRewardChambers_MapScripts::
	map_script MAP_SCRIPT_ON_LOAD, RuinsOfAlph_PuzzleAndRewardChambers_OnLoad
	.byte 0

RuinsOfAlph_PuzzleAndRewardChambers_MapScript_HoohDescription::
	msgbox RuinsOfAlph_PuzzleAndRewardChambers_Text_Hooh, MSGBOX_SIGN
	end

RuinsOfAlph_PuzzleAndRewardChambers_MapScript_KabutoDescripton::
	msgbox RuinsOfAlph_PuzzleAndRewardChambers_Text_Kabuto, MSGBOX_SIGN
	end

RuinsOfAlph_PuzzleAndRewardChambers_MapScript_OmanyteDescription::
	msgbox RuinsOfAlph_PuzzleAndRewardChambers_Text_Omanyte, MSGBOX_SIGN
	end

RuinsOfAlph_PuzzleAndRewardChambers_MapScript_AerodactylDescription::
	msgbox RuinsOfAlph_PuzzleAndRewardChambers_Text_Aerodactyl, MSGBOX_SIGN
	end

RuinsOfAlph_PuzzleAndRewardChambers_MapScript_StatueDescription::
	msgbox RuinsOfAlph_PuzzleAndRewardChambers_Text_Statue, MSGBOX_SIGN
	end

RuinsOfAlph_PuzzleAndRewardChambers_Text_Hooh:
	.string "A POKéMON that flew gracefully on\n"
	.string "rainbow-colored wings.$"

@==========================================================================================================================================================
@ Hooh

RuinsOfAlph_PuzzleAndRewardChambers_Text_Kabuto:
	.string "A POKéMON that hid on the sea floor.\n"
	.string "Eyes on its back scanned the area.$"

RuinsOfAlph_PuzzleAndRewardChambers_Text_Omanyte:
	.string "This POKéMON drifted in the sea\n"
	.string "by twisting its ten tentacles.$"

RuinsOfAlph_PuzzleAndRewardChambers_Text_Aerodactyl:
	.string "This flying POKéMON attacked its\n"
	.string "prey with saw-like fangs.$"

RuinsOfAlph_PuzzleAndRewardChambers_Text_Statue:
	.string "It's a replica of an ancient\n"
	.string "POKéMON.$"

@ ---- v3-johto-items NPCs (tools_hns/items/specs) BEGIN ----
RuinsOfAlph_PuzzleAndRewardChambers_EventScript_Receptionist::
	msgbox RuinsOfAlph_PuzzleAndRewardChambers_Text_Receptionist, MSGBOX_NPC
	end

RuinsOfAlph_PuzzleAndRewardChambers_Text_Receptionist:
	.string "Welcome to the chambers.\p"
	.string "The ancients drew a POKéMON on\n"
	.string "each of these walls.\p"
	.string "Scientists in the lab are examining\n"
	.string "some newly found patterns.$"
@ ---- v3-johto-items NPCs END ----

@ ---- v3 Ruins of Alph slide puzzles (src/unown_puzzle.c, Crystal rules) BEGIN ----
@ Each chamber's back-wall panel starts the puzzle.  Solved: the floor slab drops away (hole metatiles 753/754) and the
@ player falls to the inner chamber (B1F); the reward room door in the chamber's top wall only exists once it is solved.
@ Unsolved chambers keep the plain slab and a flat wall where the door would be.
RuinsOfAlph_PuzzleAndRewardChambers_OnLoad::
	call_if_set FLAG_SOLVED_KABUTO_PUZZLE, RuinsOfAlph_PuzzleAndRewardChambers_EventScript_KabutoOpen
	call_if_unset FLAG_SOLVED_KABUTO_PUZZLE, RuinsOfAlph_PuzzleAndRewardChambers_EventScript_KabutoSeal
	call_if_set FLAG_SOLVED_OMANYTE_PUZZLE, RuinsOfAlph_PuzzleAndRewardChambers_EventScript_OmanyteOpen
	call_if_unset FLAG_SOLVED_OMANYTE_PUZZLE, RuinsOfAlph_PuzzleAndRewardChambers_EventScript_OmanyteSeal
	call_if_set FLAG_SOLVED_AERODACTYL_PUZZLE, RuinsOfAlph_PuzzleAndRewardChambers_EventScript_AerodactylOpen
	call_if_unset FLAG_SOLVED_AERODACTYL_PUZZLE, RuinsOfAlph_PuzzleAndRewardChambers_EventScript_AerodactylSeal
	call_if_set FLAG_SOLVED_HOOH_PUZZLE, RuinsOfAlph_PuzzleAndRewardChambers_EventScript_HoohOpen
	call_if_unset FLAG_SOLVED_HOOH_PUZZLE, RuinsOfAlph_PuzzleAndRewardChambers_EventScript_HoohSeal
	end

RuinsOfAlph_PuzzleAndRewardChambers_EventScript_KabutoOpen::
	setmetatile 20, 5, 753, FALSE
	setmetatile 21, 5, 754, FALSE
	return

RuinsOfAlph_PuzzleAndRewardChambers_EventScript_KabutoSeal::
	setmetatile 20, 1, 647, TRUE
	return

RuinsOfAlph_PuzzleAndRewardChambers_EventScript_PanelKabuto::
	lockall
	goto_if_set FLAG_SOLVED_KABUTO_PUZZLE, RuinsOfAlph_PuzzleAndRewardChambers_EventScript_KabutoPanelDone
	msgbox RuinsOfAlph_PuzzleAndRewardChambers_Text_PanelAsk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, RuinsOfAlph_PuzzleAndRewardChambers_EventScript_PanelLeave
	closemessage
	setvar VAR_0x8004, 0
	special DoUnownPuzzle
	waitstate
	goto_if_eq VAR_RESULT, FALSE, RuinsOfAlph_PuzzleAndRewardChambers_EventScript_PanelLeave
	setflag FLAG_SOLVED_KABUTO_PUZZLE
	delay 20
	setvar VAR_0x8004, 2
	setvar VAR_0x8005, 2
	setvar VAR_0x8006, 20
	setvar VAR_0x8007, 3
	special ShakeScreen
	delay 70
	setmetatile 20, 5, 753, FALSE
	setmetatile 21, 5, 754, FALSE
	special DrawWholeMapView
	playse SE_M_STRENGTH
	delay 40
	setwarp MAP_RUINS_OF_ALPH_B1F, 2
	goto EventScript_DoFallWarp

RuinsOfAlph_PuzzleAndRewardChambers_EventScript_KabutoPanelDone::
	msgbox RuinsOfAlph_PuzzleAndRewardChambers_Text_Kabuto, MSGBOX_DEFAULT
	releaseall
	end

RuinsOfAlph_PuzzleAndRewardChambers_EventScript_OmanyteOpen::
	setmetatile 4, 22, 753, FALSE
	setmetatile 5, 22, 754, FALSE
	return

RuinsOfAlph_PuzzleAndRewardChambers_EventScript_OmanyteSeal::
	setmetatile 4, 18, 647, TRUE
	return

RuinsOfAlph_PuzzleAndRewardChambers_EventScript_PanelOmanyte::
	lockall
	goto_if_set FLAG_SOLVED_OMANYTE_PUZZLE, RuinsOfAlph_PuzzleAndRewardChambers_EventScript_OmanytePanelDone
	msgbox RuinsOfAlph_PuzzleAndRewardChambers_Text_PanelAsk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, RuinsOfAlph_PuzzleAndRewardChambers_EventScript_PanelLeave
	closemessage
	setvar VAR_0x8004, 1
	special DoUnownPuzzle
	waitstate
	goto_if_eq VAR_RESULT, FALSE, RuinsOfAlph_PuzzleAndRewardChambers_EventScript_PanelLeave
	setflag FLAG_SOLVED_OMANYTE_PUZZLE
	delay 20
	setvar VAR_0x8004, 2
	setvar VAR_0x8005, 2
	setvar VAR_0x8006, 20
	setvar VAR_0x8007, 3
	special ShakeScreen
	delay 70
	setmetatile 4, 22, 753, FALSE
	setmetatile 5, 22, 754, FALSE
	special DrawWholeMapView
	playse SE_M_STRENGTH
	delay 40
	setwarp MAP_RUINS_OF_ALPH_B1F, 3
	goto EventScript_DoFallWarp

RuinsOfAlph_PuzzleAndRewardChambers_EventScript_OmanytePanelDone::
	msgbox RuinsOfAlph_PuzzleAndRewardChambers_Text_Omanyte, MSGBOX_DEFAULT
	releaseall
	end

RuinsOfAlph_PuzzleAndRewardChambers_EventScript_AerodactylOpen::
	setmetatile 20, 22, 753, FALSE
	setmetatile 21, 22, 754, FALSE
	return

RuinsOfAlph_PuzzleAndRewardChambers_EventScript_AerodactylSeal::
	setmetatile 20, 18, 647, TRUE
	return

RuinsOfAlph_PuzzleAndRewardChambers_EventScript_PanelAerodactyl::
	lockall
	goto_if_set FLAG_SOLVED_AERODACTYL_PUZZLE, RuinsOfAlph_PuzzleAndRewardChambers_EventScript_AerodactylPanelDone
	msgbox RuinsOfAlph_PuzzleAndRewardChambers_Text_PanelAsk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, RuinsOfAlph_PuzzleAndRewardChambers_EventScript_PanelLeave
	closemessage
	setvar VAR_0x8004, 2
	special DoUnownPuzzle
	waitstate
	goto_if_eq VAR_RESULT, FALSE, RuinsOfAlph_PuzzleAndRewardChambers_EventScript_PanelLeave
	setflag FLAG_SOLVED_AERODACTYL_PUZZLE
	delay 20
	setvar VAR_0x8004, 2
	setvar VAR_0x8005, 2
	setvar VAR_0x8006, 20
	setvar VAR_0x8007, 3
	special ShakeScreen
	delay 70
	setmetatile 20, 22, 753, FALSE
	setmetatile 21, 22, 754, FALSE
	special DrawWholeMapView
	playse SE_M_STRENGTH
	delay 40
	setwarp MAP_RUINS_OF_ALPH_B1F, 4
	goto EventScript_DoFallWarp

RuinsOfAlph_PuzzleAndRewardChambers_EventScript_AerodactylPanelDone::
	msgbox RuinsOfAlph_PuzzleAndRewardChambers_Text_Aerodactyl, MSGBOX_DEFAULT
	releaseall
	end

RuinsOfAlph_PuzzleAndRewardChambers_EventScript_HoohOpen::
	setmetatile 4, 5, 753, FALSE
	setmetatile 5, 5, 754, FALSE
	return

RuinsOfAlph_PuzzleAndRewardChambers_EventScript_HoohSeal::
	setmetatile 4, 1, 647, TRUE
	return

RuinsOfAlph_PuzzleAndRewardChambers_EventScript_PanelHooh::
	lockall
	goto_if_set FLAG_SOLVED_HOOH_PUZZLE, RuinsOfAlph_PuzzleAndRewardChambers_EventScript_HoohPanelDone
	msgbox RuinsOfAlph_PuzzleAndRewardChambers_Text_PanelAsk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, RuinsOfAlph_PuzzleAndRewardChambers_EventScript_PanelLeave
	closemessage
	setvar VAR_0x8004, 3
	special DoUnownPuzzle
	waitstate
	goto_if_eq VAR_RESULT, FALSE, RuinsOfAlph_PuzzleAndRewardChambers_EventScript_PanelLeave
	setflag FLAG_SOLVED_HOOH_PUZZLE
	delay 20
	setvar VAR_0x8004, 2
	setvar VAR_0x8005, 2
	setvar VAR_0x8006, 20
	setvar VAR_0x8007, 3
	special ShakeScreen
	delay 70
	setmetatile 4, 5, 753, FALSE
	setmetatile 5, 5, 754, FALSE
	special DrawWholeMapView
	playse SE_M_STRENGTH
	delay 40
	setwarp MAP_RUINS_OF_ALPH_B1F, 1
	goto EventScript_DoFallWarp

RuinsOfAlph_PuzzleAndRewardChambers_EventScript_HoohPanelDone::
	msgbox RuinsOfAlph_PuzzleAndRewardChambers_Text_Hooh, MSGBOX_DEFAULT
	releaseall
	end

RuinsOfAlph_PuzzleAndRewardChambers_EventScript_PanelLeave::
	releaseall
	end

RuinsOfAlph_PuzzleAndRewardChambers_Text_PanelAsk:
	.string "Patterns are carved into the wall.\n"
	.string "The stone pieces look loose.\p"
	.string "Slide them around to restore the\n"
	.string "picture?$"
@ ---- v3 Ruins of Alph slide puzzles END ----
