BlackthornCity_House2_MapScripts::
	.byte 0

@ v3 Johto in-game trade (Crystal Legacy): done-state lives in a bit of VAR_JOHTO_TRADES_DONE
BlackthornCity_House2_EventScript_Emy::
	lock
	faceplayer
	setvar VAR_0x8008, INGAME_TRADE_MR_MIME_J
	specialvar VAR_RESULT, IsJohtoTradeDone
	goto_if_eq VAR_RESULT, TRUE, BlackthornCity_House2_EventScript_EmyDone
	call EventScript_GetInGameTradeSpeciesInfo
	msgbox BlackthornCity_House2_Text_EmyIntro, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, BlackthornCity_House2_EventScript_EmyDecline
	call EventScript_ChooseMonForInGameTrade
	goto_if_ge VAR_0x8004, PARTY_SIZE, BlackthornCity_House2_EventScript_EmyDecline
	call EventScript_GetInGameTradeSpecies
	goto_if_ne VAR_RESULT, VAR_0x8009, BlackthornCity_House2_EventScript_EmyWrong
	specialvar VAR_RESULT, CheckInGameTradeGender
	goto_if_eq VAR_RESULT, FALSE, BlackthornCity_House2_EventScript_EmyWrongGender
	call EventScript_DoInGameTrade
	setvar VAR_0x8008, INGAME_TRADE_MR_MIME_J
	special SetJohtoTradeDone
	msgbox BlackthornCity_House2_Text_EmyComplete, MSGBOX_DEFAULT
	release
	end

BlackthornCity_House2_EventScript_EmyDecline::
	msgbox BlackthornCity_House2_Text_EmyDecline, MSGBOX_DEFAULT
	release
	end

BlackthornCity_House2_EventScript_EmyWrong::
	bufferspeciesname STR_VAR_1, VAR_0x8009
	msgbox BlackthornCity_House2_Text_EmyWrong, MSGBOX_DEFAULT
	release
	end

BlackthornCity_House2_EventScript_EmyWrongGender::
	bufferspeciesname STR_VAR_1, VAR_0x8009
	msgbox BlackthornCity_House2_Text_EmyWrongGender, MSGBOX_DEFAULT
	release
	end

BlackthornCity_House2_EventScript_EmyDone::
	msgbox BlackthornCity_House2_Text_EmyAfter, MSGBOX_DEFAULT
	release
	end

BlackthornCity_House2_Text_EmyIntro:
	.string "I'm hoping for a female\n{STR_VAR_1}.\pWill you trade yours for my\n{STR_VAR_2}?$"

BlackthornCity_House2_Text_EmyDecline:
	.string "That's fine. Come back if you\nchange your mind.$"

BlackthornCity_House2_Text_EmyWrong:
	.string "That's not a {STR_VAR_1}.\pI need a female one.$"

BlackthornCity_House2_Text_EmyComplete:
	.string "Wonderful! DORIS loves to mime.\nPlease be gentle with it.$"

BlackthornCity_House2_Text_EmyAfter:
	.string "How is DORIS? I hope it is\nstill miming away.$"

BlackthornCity_House2_Text_EmyWrongGender:
	.string "Hmm, this {STR_VAR_1} is not\nfemale.\pI'm sorry, I need a female one.$"
