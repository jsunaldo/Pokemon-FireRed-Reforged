GoldenrodCity_GameCorner_MapScripts::
	.byte 0

@ ---- v3-npc ambient NPCs (tools_hns/npc/specs) BEGIN ----
GoldenrodCity_GameCorner_EventScript_PokefanM::
	msgbox GoldenrodCity_GameCorner_Text_PokefanM, MSGBOX_NPC
	end

GoldenrodCity_GameCorner_Text_PokefanM:
	.string "I just love this new slot machine.\p"
	.string "It's more of a challenge than the\n"
	.string "ones in CELADON.$"

GoldenrodCity_GameCorner_EventScript_PokefanF::
	msgbox GoldenrodCity_GameCorner_Text_PokefanF, MSGBOX_NPC
	end

GoldenrodCity_GameCorner_Text_PokefanF:
	.string "The slots are my game.\p"
	.string "They look like pure luck, but I\n"
	.string "watch the reels closely.\p"
	.string "One day I'll hit the jackpot!$"

GoldenrodCity_GameCorner_EventScript_Gentleman::
	msgbox GoldenrodCity_GameCorner_Text_Gentleman, MSGBOX_NPC
	end

GoldenrodCity_GameCorner_Text_Gentleman:
	.string "I wanted ICE BEAM for my POKéMON.\p"
	.string "It was hard to get enough coins for\n"
	.string "it, but it was worth it.$"

GoldenrodCity_GameCorner_EventScript_Pharmacist::
	msgbox GoldenrodCity_GameCorner_Text_Pharmacist, MSGBOX_NPC
	end

GoldenrodCity_GameCorner_Text_Pharmacist:
	.string "I always play this slot machine.\p"
	.string "It pays out more than others,\n"
	.string "I think.$"

GoldenrodCity_GameCorner_EventScript_CooltrainerM::
	msgbox GoldenrodCity_GameCorner_Text_CooltrainerM, MSGBOX_NPC
	end

GoldenrodCity_GameCorner_Text_CooltrainerM:
	.string "Life is a gamble. I'm going to pull\n"
	.string "till I drop!$"

GoldenrodCity_GameCorner_EventScript_Woman::
	msgbox GoldenrodCity_GameCorner_Text_Woman, MSGBOX_NPC
	end

GoldenrodCity_GameCorner_Text_Woman:
	.string "I can't stop winning!$"

GoldenrodCity_GameCorner_EventScript_Hiker::
	msgbox GoldenrodCity_GameCorner_Text_Hiker, MSGBOX_NPC
	end

GoldenrodCity_GameCorner_Text_Hiker:
	.string "Wahahah! The coins keep rolling in!$"
@ ---- v3-npc END ----

@ ---- v3-jmisc: slot machines work exactly like CELADON's (same playslotmachine, COIN CASE gate, R = max bet in slot_machine.c) ----
GoldenrodCity_GameCorner_EventScript_SlotMachine::
	lockall
	checkitem ITEM_COIN_CASE
	goto_if_eq VAR_RESULT, FALSE, CeladonCity_GameCorner_EventScript_SlotMachineNoCoinCase
	msgbox CeladonCity_GameCorner_Text_SlotMachineWantToPlay, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, CeladonCity_GameCorner_EventScript_DontPlaySlotMachine
	setfieldeffectargument 0, LOCALID_PLAYER
	setfieldeffectargument 1, MAP_NUM(MAP_GOLDENROD_CITY_GAME_CORNER)
	setfieldeffectargument 2, MAP_GROUP(MAP_GOLDENROD_CITY_GAME_CORNER)
	dofieldeffect FLDEFF_SMILEY_FACE_ICON
	waitfieldeffect FLDEFF_SMILEY_FACE_ICON
	specialvar VAR_RESULT, GetRandomSlotMachineId
	playslotmachine VAR_RESULT
	releaseall
	end
