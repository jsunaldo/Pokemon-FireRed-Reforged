SealedChamber_InnerRoom_MapScripts::
	.byte 0

SealedChamber_InnerRoom_EventScript_BrailleStoryPart1::
	lockall
	msgbox HLeg_Braille_SealedChamber_InnerRoom_Braille_InThisCaveWeHaveLived, MSGBOX_DEFAULT
	release
	end

SealedChamber_InnerRoom_EventScript_BrailleStoryPart2::
	lockall
	msgbox HLeg_Braille_SealedChamber_InnerRoom_Braille_WeOweAllToThePokemon, MSGBOX_DEFAULT
	release
	end

SealedChamber_InnerRoom_EventScript_BrailleStoryPart3::
	lockall
	msgbox HLeg_Braille_SealedChamber_InnerRoom_Braille_ButWeSealedThePokemonAway, MSGBOX_DEFAULT
	release
	end

SealedChamber_InnerRoom_EventScript_BrailleStoryPart4::
	lockall
	msgbox HLeg_Braille_SealedChamber_InnerRoom_Braille_WeFearedIt, MSGBOX_DEFAULT
	release
	end

SealedChamber_InnerRoom_EventScript_BrailleStoryPart5::
	lockall
	msgbox HLeg_Braille_SealedChamber_InnerRoom_Braille_ThoseWithCourageHope, MSGBOX_DEFAULT
	release
	end

SealedChamber_InnerRoom_EventScript_BrailleStoryPart6::
	lockall
	msgbox HLeg_Braille_SealedChamber_InnerRoom_Braille_OpenDoorEternalPokemonWaits, MSGBOX_DEFAULT
	release
	end

SealedChamber_InnerRoom_EventScript_BrailleBackWall::
	lockall
	msgbox HLeg_Braille_SealedChamber_InnerRoom_Braille_FirstWailordLastRelicanth, MSGBOX_DEFAULT
	goto_if_set FLAG_HLEG_DOORS_OPENED, EventScript_ReleaseEnd
	specialvar VAR_RESULT, HLeg_CheckWailordRelicanth
	goto_if_eq VAR_RESULT, FALSE, EventScript_ReleaseEnd
	fadeoutbgm 0
	playse SE_TRUCK_MOVE
	setvar VAR_0x8004, 2
	setvar VAR_0x8005, 0
	setvar VAR_0x8006, 50
	setvar VAR_0x8007, 5
	special ShakeScreen
	waitstate
	delay 40
	setvar VAR_0x8004, 3
	setvar VAR_0x8006, 2
	special ShakeScreen
	waitstate
	playse SE_DOOR
	delay 40
	special ShakeScreen
	waitstate
	playse SE_DOOR
	delay 40
	msgbox SealedChamber_InnerRoom_Text_DoorsOpened, MSGBOX_DEFAULT
	closemessage
	fadeinbgm 0
	setflag FLAG_HLEG_DOORS_OPENED
	releaseall
	end

SealedChamber_InnerRoom_Text_DoorsOpened:
	.string "A door has opened somewhere far\n"
	.string "away.$"

