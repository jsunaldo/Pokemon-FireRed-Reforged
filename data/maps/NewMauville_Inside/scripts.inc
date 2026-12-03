NewMauville_Inside_MapScripts::
	map_script MAP_SCRIPT_ON_RESUME, NewMauville_Inside_OnResume
	map_script MAP_SCRIPT_ON_TRANSITION, NewMauville_Inside_OnTransition
	.byte 0

@ v3-hoenn-reach: Emerald's floor buttons were dropped, so the two laser-barrier colours stayed shut and everything past the first
@ room was sealed. Ported from pokeemerald (barrier / button metatile ids are the converted ones, tools_hns/htrain/extend_tileset.py).
@ Blue buttons open the blue barriers and close the green ones, green buttons do the opposite. The generator / red button is not ported.
NewMauville_Inside_OnResume:
	call_if_eq VAR_TEMP_1, 1, NewMauville_Inside_EventScript_SetBarrierStateBlueButton
	call_if_eq VAR_TEMP_2, 1, NewMauville_Inside_EventScript_SetBarrierStateGreenButton
	end

NewMauville_Inside_OnTransition:
	setvar VAR_TEMP_1, 0
	setvar VAR_TEMP_2, 0
	end

NewMauville_Inside_EventScript_BlueButton::
	lockall
	setvar VAR_TEMP_1, 1
	setvar VAR_TEMP_2, 0
	playse SE_PIN
	call NewMauville_Inside_EventScript_SetBarrierStateBlueButton
	special DrawWholeMapView
	releaseall
	end

NewMauville_Inside_EventScript_GreenButton::
	lockall
	setvar VAR_TEMP_1, 0
	setvar VAR_TEMP_2, 1
	playse SE_PIN
	call NewMauville_Inside_EventScript_SetBarrierStateGreenButton
	special DrawWholeMapView
	releaseall
	end

NewMauville_Inside_EventScript_SetBarrierStateBlueButton::
	setmetatile 23, 34, 834, TRUE
	setmetatile 23, 35, 835, TRUE
	setmetatile 23, 36, 836, FALSE
	setmetatile 23, 37, 837, FALSE
	setmetatile 10, 16, 834, TRUE
	setmetatile 10, 17, 835, TRUE
	setmetatile 10, 18, 836, FALSE
	setmetatile 10, 19, 837, FALSE
	setmetatile 10, 0, 834, TRUE
	setmetatile 10, 1, 835, TRUE
	setmetatile 10, 2, 836, FALSE
	setmetatile 10, 3, 837, FALSE
	setmetatile 37, 33, 786, TRUE
	setmetatile 37, 34, 794, TRUE
	setmetatile 37, 35, 801, TRUE
	setmetatile 37, 36, 804, TRUE
	setmetatile 28, 22, 786, TRUE
	setmetatile 28, 23, 794, TRUE
	setmetatile 28, 24, 801, TRUE
	setmetatile 28, 25, 804, TRUE
	setmetatile 10, 24, 786, TRUE
	setmetatile 10, 25, 794, TRUE
	setmetatile 10, 26, 801, TRUE
	setmetatile 10, 27, 804, TRUE
	setmetatile 21, 2, 786, TRUE
	setmetatile 21, 3, 794, TRUE
	setmetatile 21, 4, 801, TRUE
	setmetatile 21, 5, 804, TRUE
	setmetatile 6, 11, 838, FALSE
	setmetatile 13, 10, 838, FALSE
	setmetatile 16, 22, 838, FALSE
	setmetatile 4, 26, 838, FALSE
	setmetatile 30, 38, 838, FALSE
	setmetatile 2, 11, 684, FALSE
	setmetatile 17, 10, 684, FALSE
	setmetatile 25, 18, 684, FALSE
	setmetatile 18, 36, 684, FALSE
	return

NewMauville_Inside_EventScript_SetBarrierStateGreenButton::
	setmetatile 23, 34, 787, TRUE
	setmetatile 23, 35, 795, TRUE
	setmetatile 23, 36, 802, TRUE
	setmetatile 23, 37, 805, TRUE
	setmetatile 10, 16, 787, TRUE
	setmetatile 10, 17, 795, TRUE
	setmetatile 10, 18, 802, TRUE
	setmetatile 10, 19, 805, TRUE
	setmetatile 10, 0, 787, TRUE
	setmetatile 10, 1, 795, TRUE
	setmetatile 10, 2, 802, TRUE
	setmetatile 10, 3, 805, TRUE
	setmetatile 37, 33, 834, TRUE
	setmetatile 37, 34, 835, TRUE
	setmetatile 37, 35, 836, FALSE
	setmetatile 37, 36, 837, FALSE
	setmetatile 28, 22, 834, TRUE
	setmetatile 28, 23, 835, TRUE
	setmetatile 28, 24, 836, FALSE
	setmetatile 28, 25, 837, FALSE
	setmetatile 10, 24, 834, TRUE
	setmetatile 10, 25, 835, TRUE
	setmetatile 10, 26, 836, FALSE
	setmetatile 10, 27, 837, FALSE
	setmetatile 21, 2, 834, TRUE
	setmetatile 21, 3, 835, TRUE
	setmetatile 21, 4, 836, FALSE
	setmetatile 21, 5, 837, FALSE
	setmetatile 2, 11, 838, FALSE
	setmetatile 17, 10, 838, FALSE
	setmetatile 25, 18, 838, FALSE
	setmetatile 18, 36, 838, FALSE
	setmetatile 6, 11, 692, FALSE
	setmetatile 13, 10, 692, FALSE
	setmetatile 16, 22, 692, FALSE
	setmetatile 4, 26, 692, FALSE
	setmetatile 30, 38, 692, FALSE
	return


NewMauville_Inside_EventScript_Item0::
	finditem ITEM_ULTRA_BALL
	end

NewMauville_Inside_EventScript_Item1::
	finditem ITEM_ESCAPE_ROPE
	end

NewMauville_Inside_EventScript_Item2::
	finditem ITEM_THUNDER_STONE
	end

NewMauville_Inside_EventScript_Item3::
	finditem ITEM_FULL_HEAL
	end

NewMauville_Inside_EventScript_Item4::
	finditem ITEM_PARALYZE_HEAL
	end

NewMauville_Inside_EventScript_SignStub0::
	msgbox NewMauville_Inside_Text_SignStub0, MSGBOX_SIGN
	end

NewMauville_Inside_EventScript_SignStub1::
	msgbox NewMauville_Inside_Text_SignStub1, MSGBOX_SIGN
	end

NewMauville_Inside_EventScript_SignStub2::
	msgbox NewMauville_Inside_Text_SignStub2, MSGBOX_SIGN
	end

NewMauville_Inside_EventScript_SignStub3::
	msgbox NewMauville_Inside_Text_SignStub3, MSGBOX_SIGN
	end

NewMauville_Inside_EventScript_SignStub4::
	msgbox NewMauville_Inside_Text_SignStub4, MSGBOX_SIGN
	end

NewMauville_Inside_EventScript_SignStub5::
	msgbox NewMauville_Inside_Text_SignStub5, MSGBOX_SIGN
	end

NewMauville_Inside_EventScript_SignStub6::
	msgbox NewMauville_Inside_Text_SignStub6, MSGBOX_SIGN
	end

NewMauville_Inside_EventScript_SignStub7::
	msgbox NewMauville_Inside_Text_SignStub7, MSGBOX_SIGN
	end

NewMauville_Inside_Text_SignStub0:
	.string "The generator quieted down.$"

NewMauville_Inside_Text_SignStub1:
	.string "The generator quieted down.\p"
	.string "It hums softly.$"

NewMauville_Inside_Text_SignStub2:
	.string "The generator is off. It's cool to\n"
	.string "the touch now.$"

NewMauville_Inside_Text_SignStub3:
	.string "The generator quieted down.$"

NewMauville_Inside_Text_SignStub4:
	.string "The generator has stopped. Only a\n"
	.string "faint hum remains.$"

NewMauville_Inside_Text_SignStub5:
	.string "The generator quieted down.\p"
	.string "The room feels calm.$"

NewMauville_Inside_Text_SignStub6:
	.string "The generator quieted down.$"

NewMauville_Inside_Text_SignStub7:
	.string "The generator is idle now.$"

NewMauville_Inside_EventScript_Voltorb1::
	lock
	faceplayer
	setwildbattle SPECIES_VOLTORB, 25
	waitse
	playmoncry SPECIES_VOLTORB, CRY_MODE_ENCOUNTER
	delay 40
	waitmoncry
	dowildbattle
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_eq VAR_RESULT, B_OUTCOME_WON, NewMauville_Inside_EventScript_DefeatedVoltorb1
	goto_if_eq VAR_RESULT, B_OUTCOME_RAN, NewMauville_Inside_EventScript_DefeatedVoltorb1
	goto_if_eq VAR_RESULT, B_OUTCOME_PLAYER_TELEPORTED, NewMauville_Inside_EventScript_DefeatedVoltorb1
	setflag FLAG_HR2_DEFEATED_NM_VOLTORB_1
	release
	end

NewMauville_Inside_EventScript_DefeatedVoltorb1::
	setflag FLAG_HR2_DEFEATED_NM_VOLTORB_1
	goto EventScript_RemoveStaticMon
	end

NewMauville_Inside_EventScript_Voltorb2::
	lock
	faceplayer
	setwildbattle SPECIES_VOLTORB, 25
	waitse
	playmoncry SPECIES_VOLTORB, CRY_MODE_ENCOUNTER
	delay 40
	waitmoncry
	dowildbattle
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_eq VAR_RESULT, B_OUTCOME_WON, NewMauville_Inside_EventScript_DefeatedVoltorb2
	goto_if_eq VAR_RESULT, B_OUTCOME_RAN, NewMauville_Inside_EventScript_DefeatedVoltorb2
	goto_if_eq VAR_RESULT, B_OUTCOME_PLAYER_TELEPORTED, NewMauville_Inside_EventScript_DefeatedVoltorb2
	setflag FLAG_HR2_DEFEATED_NM_VOLTORB_2
	release
	end

NewMauville_Inside_EventScript_DefeatedVoltorb2::
	setflag FLAG_HR2_DEFEATED_NM_VOLTORB_2
	goto EventScript_RemoveStaticMon
	end

NewMauville_Inside_EventScript_Voltorb3::
	lock
	faceplayer
	setwildbattle SPECIES_VOLTORB, 25
	waitse
	playmoncry SPECIES_VOLTORB, CRY_MODE_ENCOUNTER
	delay 40
	waitmoncry
	dowildbattle
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_eq VAR_RESULT, B_OUTCOME_WON, NewMauville_Inside_EventScript_DefeatedVoltorb3
	goto_if_eq VAR_RESULT, B_OUTCOME_RAN, NewMauville_Inside_EventScript_DefeatedVoltorb3
	goto_if_eq VAR_RESULT, B_OUTCOME_PLAYER_TELEPORTED, NewMauville_Inside_EventScript_DefeatedVoltorb3
	setflag FLAG_HR2_DEFEATED_NM_VOLTORB_3
	release
	end

NewMauville_Inside_EventScript_DefeatedVoltorb3::
	setflag FLAG_HR2_DEFEATED_NM_VOLTORB_3
	goto EventScript_RemoveStaticMon
	end
