BlackthornCity_MapScripts::
	.byte 0

BlackthornCity_EventScript_Youngster::
	msgbox BlackthornYoungsterText, MSGBOX_NPC
	end

BlackthornCity_EventScript_CoolTrainerF2::
	msgbox BlackthornCooltrainerF2Text, MSGBOX_NPC
	end

BlackthornCity_EventScript_CoolTrainerF::
	msgbox BlackthornCooltrainerF1Text, MSGBOX_NPC
	end

BlackthornCity_EventScript_BlackBelt::
	msgbox BlackBeltText_VoicesInMyHead, MSGBOX_NPC
	end

BlackthornCity_EventScript_DragonsDenSign::
	msgbox BlackthornCity_Text_DragonDenSign, MSGBOX_SIGN
	end

BlackthornCity_EventScript_GymSign::
	msgbox BlackthornGymSignText, MSGBOX_SIGN
	end

BlackthornCity_EventScript_MoveHouseSign::
	msgbox BlackthornCity_Text_MoveDeletersHouseSign, MSGBOX_SIGN
	end

BlackthornCity_EventScript_CitySign::
	msgbox BlackthornCitySignText, MSGBOX_SIGN
	end

BlackthornYoungsterText:
	.string "Dragon masters all come from the city\n"
	.string "of BLACKTHORN.$"

BlackthornCooltrainerF2Text:
	.string "Wow, you came through the ICE PATH?\p"
	.string "You must be a real hotshot trainer!$"

BlackthornCooltrainerF1Text:
	.string "Are you going to make your POKéMON\n"
	.string "remember some moves?$"

BlackBeltText_VoicesInMyHead:
	.string "Arooo! Voices in my head!\p"
	.string "Huh? I'm listening to my radio!$"

BlackthornCity_Text_DragonDenSign:
	.string "DRAGON'S DEN AHEAD$"

BlackthornGymSignText:
	.string "BLACKTHORN CITY POKéMON GYM\n"
	.string "LEADER: CLAIR\p"
	.string "The Blessed User of Dragon POKéMON$"

BlackthornCity_Text_MoveDeletersHouseSign:
	.string "MOVE BROS' HOUSE$"

BlackthornCitySignText:
	.string "BLACKTHORN CITY\p"
	.string "A Quiet Mountain Retreat$"

@ ---- v3-npc ambient NPCs (tools_hns/npc/specs) BEGIN ----
BlackthornCity_EventScript_GymBoy::
	lock
	faceplayer
	goto_if_set FLAG_BADGE_JOHTO_RISING, BlackthornCity_EventScript_GymBoyBeaten
	msgbox BlackthornCity_Text_ClairIsIn, MSGBOX_DEFAULT
	release
	end

BlackthornCity_EventScript_GymBoyBeaten::
	msgbox BlackthornCity_Text_ClairIsBeaten, MSGBOX_DEFAULT
	release
	end

BlackthornCity_Text_ClairIsIn:
	.string "CLAIR, our GYM LEADER, is waiting\n"
	.string "for you.\p"
	.string "It would be impossible for a run-\n"
	.string "of-the-mill trainer to win.\p"
	.string "But you are KANTO's CHAMPION.\n"
	.string "She'll want to see that.$"

BlackthornCity_Text_ClairIsBeaten:
	.string "You defeated CLAIR?\p"
	.string "That's amazing!\p"
	.string "I've never heard of her losing to\n"
	.string "anyone other than LANCE.$"
@ ---- v3-npc END ----
