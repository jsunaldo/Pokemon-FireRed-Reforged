OlivineCity_House1_MapScripts::
	.byte 0

@ v3 Johto in-game trade (Crystal Legacy): done-state lives in a bit of VAR_JOHTO_TRADES_DONE
OlivineCity_House1_EventScript_Tim::
	lock
	faceplayer
	setvar VAR_0x8008, INGAME_TRADE_VOLTORB
	specialvar VAR_RESULT, IsJohtoTradeDone
	goto_if_eq VAR_RESULT, TRUE, OlivineCity_House1_EventScript_TimDone
	call EventScript_GetInGameTradeSpeciesInfo
	msgbox OlivineCity_House1_Text_TimIntro, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, OlivineCity_House1_EventScript_TimDecline
	call EventScript_ChooseMonForInGameTrade
	goto_if_ge VAR_0x8004, PARTY_SIZE, OlivineCity_House1_EventScript_TimDecline
	call EventScript_GetInGameTradeSpecies
	goto_if_ne VAR_RESULT, VAR_0x8009, OlivineCity_House1_EventScript_TimWrong
	call EventScript_DoInGameTrade
	setvar VAR_0x8008, INGAME_TRADE_VOLTORB
	special SetJohtoTradeDone
	msgbox OlivineCity_House1_Text_TimComplete, MSGBOX_DEFAULT
	release
	end

OlivineCity_House1_EventScript_TimDecline::
	msgbox OlivineCity_House1_Text_TimDecline, MSGBOX_DEFAULT
	release
	end

OlivineCity_House1_EventScript_TimWrong::
	bufferspeciesname STR_VAR_1, VAR_0x8009
	msgbox OlivineCity_House1_Text_TimWrong, MSGBOX_DEFAULT
	release
	end

OlivineCity_House1_EventScript_TimDone::
	msgbox OlivineCity_House1_Text_TimAfter, MSGBOX_DEFAULT
	release
	end

OlivineCity_House1_Text_TimIntro:
	.string "Hi! I'd give anything for a\n{STR_VAR_1}.\pWill you trade it for my\n{STR_VAR_2}?$"

OlivineCity_House1_Text_TimDecline:
	.string "Aw, okay. Maybe later.$"

OlivineCity_House1_Text_TimWrong:
	.string "Oh, that's not a {STR_VAR_1}.\pI'll keep looking.$"

OlivineCity_House1_Text_TimComplete:
	.string "Yay! Be kind to VOLTY.\nIt rolls when it's excited.$"

OlivineCity_House1_Text_TimAfter:
	.string "Is VOLTY rolling around?\nIt does that when it's happy.$"
