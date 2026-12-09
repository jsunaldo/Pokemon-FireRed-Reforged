VioletCity_House1_MapScripts::
	.byte 0

@ v3 Johto in-game trade (Crystal Legacy): done-state lives in a bit of VAR_JOHTO_TRADES_DONE
VioletCity_House1_EventScript_KyleTrade::
	lock
	faceplayer
	setvar VAR_0x8008, INGAME_TRADE_ONIX
	specialvar VAR_RESULT, IsJohtoTradeDone
	goto_if_eq VAR_RESULT, TRUE, VioletCity_House1_EventScript_KyleTradeDone
	call EventScript_GetInGameTradeSpeciesInfo
	msgbox VioletCity_House1_Text_KyleTradeIntro, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, VioletCity_House1_EventScript_KyleTradeDecline
	call EventScript_ChooseMonForInGameTrade
	goto_if_ge VAR_0x8004, PARTY_SIZE, VioletCity_House1_EventScript_KyleTradeDecline
	call EventScript_GetInGameTradeSpecies
	goto_if_ne VAR_RESULT, VAR_0x8009, VioletCity_House1_EventScript_KyleTradeWrong
	call EventScript_DoInGameTrade
	setvar VAR_0x8008, INGAME_TRADE_ONIX
	special SetJohtoTradeDone
	msgbox VioletCity_House1_Text_KyleTradeComplete, MSGBOX_DEFAULT
	release
	end

VioletCity_House1_EventScript_KyleTradeDecline::
	msgbox VioletCity_House1_Text_KyleTradeDecline, MSGBOX_DEFAULT
	release
	end

VioletCity_House1_EventScript_KyleTradeWrong::
	bufferspeciesname STR_VAR_1, VAR_0x8009
	msgbox VioletCity_House1_Text_KyleTradeWrong, MSGBOX_DEFAULT
	release
	end

VioletCity_House1_EventScript_KyleTradeDone::
	msgbox VioletCity_House1_Text_KyleTradeAfter, MSGBOX_DEFAULT
	release
	end

VioletCity_House1_Text_KyleTradeIntro:
	.string "I'm hunting for a {STR_VAR_1}.\pWould you trade yours for my\n{STR_VAR_2}?$"

VioletCity_House1_Text_KyleTradeDecline:
	.string "Maybe another time, then.$"

VioletCity_House1_Text_KyleTradeWrong:
	.string "Hmm, that's not a {STR_VAR_1}.\pCome back with the real thing.$"

VioletCity_House1_Text_KyleTradeComplete:
	.string "Nice! ROCKY is a sturdy one.\nTreat it well.$"

VioletCity_House1_Text_KyleTradeAfter:
	.string "ROCKY must like its new home\nwith you.$"

@ ---- v3-npc ambient NPCs (tools_hns/npc/specs) BEGIN ----
VioletCity_House1_EventScript_Kyle::
	msgbox VioletCity_House1_Text_Kyle, MSGBOX_NPC
	end

VioletCity_House1_Text_Kyle:
	.string "A POKéMON you get in a trade\n"
	.string "grows quickly.\p"
	.string "But if you don't have the right\n"
	.string "GYM BADGE, they may disobey you.$"
@ ---- v3-npc END ----
