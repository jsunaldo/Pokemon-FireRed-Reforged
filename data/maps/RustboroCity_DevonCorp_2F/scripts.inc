RustboroCity_DevonCorp_2F_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, RustboroCity_DevonCorp_2F_OnTransition
	.byte 0

@ A fossil handed in earlier is ready the next time the player walks back into this floor.
RustboroCity_DevonCorp_2F_OnTransition:
	call_if_set FLAG_JFOSSIL_DEVON_WAIT, RustboroCity_DevonCorp_2F_EventScript_SetFossilReady
	end

RustboroCity_DevonCorp_2F_EventScript_SetFossilReady::
	clearflag FLAG_JFOSSIL_DEVON_WAIT
	setflag FLAG_JFOSSIL_DEVON_READY
	return

RustboroCity_DevonCorp_2F_EventScript_TalkToPokemonScientist::
	msgbox RustboroCity_DevonCorp_2F_Text_TalkToPokemonScientist, MSGBOX_NPC
	end

RustboroCity_DevonCorp_2F_EventScript_BallScientist::
	msgbox RustboroCity_DevonCorp_2F_Text_BallScientist, MSGBOX_NPC
	end

RustboroCity_DevonCorp_2F_EventScript_PokenavScientist::
	msgbox RustboroCity_DevonCorp_2F_Text_PokenavScientist, MSGBOX_NPC
	end

RustboroCity_DevonCorp_2F_EventScript_PokemonDreamsScientist::
	msgbox RustboroCity_DevonCorp_2F_Text_PokemonDreamsScientist, MSGBOX_NPC
	end

@ ---- v3-jmisc: ROOT / CLAW FOSSIL revival (Emerald's Devon Corp researcher) ----
RustboroCity_DevonCorp_2F_EventScript_FossilScientist::
	lock
	faceplayer
	goto_if_set FLAG_JFOSSIL_DEVON_READY, RustboroCity_DevonCorp_2F_EventScript_FossilMonReady
	goto_if_set FLAG_JFOSSIL_DEVON_WAIT, RustboroCity_DevonCorp_2F_EventScript_StillRegenerating
	checkitem ITEM_ROOT_FOSSIL
	goto_if_eq VAR_RESULT, TRUE, RustboroCity_DevonCorp_2F_EventScript_NoticeRootFossil
	goto RustboroCity_DevonCorp_2F_EventScript_CheckClawFossil
	end

RustboroCity_DevonCorp_2F_EventScript_CheckClawFossil::
	checkitem ITEM_CLAW_FOSSIL
	goto_if_eq VAR_RESULT, TRUE, RustboroCity_DevonCorp_2F_EventScript_NoticeClawFossil
	msgbox RustboroCity_DevonCorp_2F_Text_FossilScientist, MSGBOX_DEFAULT
	release
	end

RustboroCity_DevonCorp_2F_EventScript_NoticeRootFossil::
	bufferitemname STR_VAR_1, ITEM_ROOT_FOSSIL
	msgbox RustboroCity_DevonCorp_2F_Text_WantToBringFossilBackToLife, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, RustboroCity_DevonCorp_2F_EventScript_CheckClawFossil
	msgbox RustboroCity_DevonCorp_2F_Text_HandedFossilToResearcher, MSGBOX_DEFAULT
	removeitem ITEM_ROOT_FOSSIL
	clearflag FLAG_JFOSSIL_DEVON_CLAW
	setflag FLAG_JFOSSIL_DEVON_WAIT
	msgbox RustboroCity_DevonCorp_2F_Text_FossilRegeneratorTakesTime, MSGBOX_DEFAULT
	release
	end

RustboroCity_DevonCorp_2F_EventScript_NoticeClawFossil::
	bufferitemname STR_VAR_1, ITEM_CLAW_FOSSIL
	msgbox RustboroCity_DevonCorp_2F_Text_WantToBringFossilBackToLife, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, RustboroCity_DevonCorp_2F_EventScript_DeclineGiveFossil
	msgbox RustboroCity_DevonCorp_2F_Text_HandedFossilToResearcher, MSGBOX_DEFAULT
	removeitem ITEM_CLAW_FOSSIL
	setflag FLAG_JFOSSIL_DEVON_CLAW
	setflag FLAG_JFOSSIL_DEVON_WAIT
	msgbox RustboroCity_DevonCorp_2F_Text_FossilRegeneratorTakesTime, MSGBOX_DEFAULT
	release
	end

RustboroCity_DevonCorp_2F_EventScript_DeclineGiveFossil::
	msgbox RustboroCity_DevonCorp_2F_Text_OhIsThatSo, MSGBOX_DEFAULT
	release
	end

RustboroCity_DevonCorp_2F_EventScript_StillRegenerating::
	msgbox RustboroCity_DevonCorp_2F_Text_FossilRegeneratorTakesTime, MSGBOX_DEFAULT
	release
	end

RustboroCity_DevonCorp_2F_EventScript_FossilMonReady::
	goto_if_set FLAG_JFOSSIL_DEVON_CLAW, RustboroCity_DevonCorp_2F_EventScript_AnorithReady
	setvar VAR_TEMP_1, SPECIES_LILEEP
	setvar VAR_0x8004, SPECIES_LILEEP
	special Randomizer_PreviewGift
	bufferspeciesname STR_VAR_2, SPECIES_LILEEP
	msgbox RustboroCity_DevonCorp_2F_Text_FossilizedMonBroughtBackToLife, MSGBOX_DEFAULT
	givemon SPECIES_LILEEP, 30
	goto RustboroCity_DevonCorp_2F_EventScript_FossilMonGiven
	end

RustboroCity_DevonCorp_2F_EventScript_AnorithReady::
	setvar VAR_TEMP_1, SPECIES_ANORITH
	setvar VAR_0x8004, SPECIES_ANORITH
	special Randomizer_PreviewGift
	bufferspeciesname STR_VAR_2, SPECIES_ANORITH
	msgbox RustboroCity_DevonCorp_2F_Text_FossilizedMonBroughtBackToLife, MSGBOX_DEFAULT
	givemon SPECIES_ANORITH, 30
	goto RustboroCity_DevonCorp_2F_EventScript_FossilMonGiven
	end

RustboroCity_DevonCorp_2F_EventScript_FossilMonGiven::
	goto_if_eq VAR_RESULT, 2, EventScript_NoMoreRoomForPokemon
	clearflag FLAG_JFOSSIL_DEVON_READY
	goto_if_eq VAR_RESULT, 0, RustboroCity_DevonCorp_2F_EventScript_NicknameMonParty
	goto_if_eq VAR_RESULT, 1, RustboroCity_DevonCorp_2F_EventScript_NicknameMonPC
	end

RustboroCity_DevonCorp_2F_EventScript_NicknameMonParty::
	textcolor NPC_TEXT_COLOR_NEUTRAL
	playfanfare MUS_LEVEL_UP
	message RustboroCity_DevonCorp_2F_Text_ReceivedMonFromResearcher
	waitmessage
	waitfanfare
	waitbuttonpress
	msgbox Text_GiveNicknameToThisMon, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, RustboroCity_DevonCorp_2F_EventScript_EndGiveMon
	call EventScript_GetGiftMonPartySlot
	call EventScript_ChangePokemonNickname
	goto RustboroCity_DevonCorp_2F_EventScript_EndGiveMon
	end

RustboroCity_DevonCorp_2F_EventScript_NicknameMonPC::
	textcolor NPC_TEXT_COLOR_NEUTRAL
	playfanfare MUS_LEVEL_UP
	message RustboroCity_DevonCorp_2F_Text_ReceivedMonFromResearcher
	waitmessage
	waitfanfare
	waitbuttonpress
	msgbox Text_GiveNicknameToThisMon, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, RustboroCity_DevonCorp_2F_EventScript_MonSentToPC
	call EventScript_NameReceivedBoxMon
	goto RustboroCity_DevonCorp_2F_EventScript_MonSentToPC
	end

RustboroCity_DevonCorp_2F_EventScript_MonSentToPC::
	call EventScript_TransferredToPC
	goto RustboroCity_DevonCorp_2F_EventScript_EndGiveMon
	end

RustboroCity_DevonCorp_2F_EventScript_EndGiveMon::
	release
	end

RustboroCity_DevonCorp_2F_Text_WantToBringFossilBackToLife:
	.string "Wait! That thing you have there…\n"
	.string "Is that a {STR_VAR_1}?\p"
	.string "Would you like to bring that POKéMON\n"
	.string "back to life?\p"
	.string "I can with my newly developed\n"
	.string "FOSSIL REGENERATOR.$"

RustboroCity_DevonCorp_2F_Text_OhIsThatSo:
	.string "Oh, is that so?\n"
	.string "Well, the offer stands anytime.$"

RustboroCity_DevonCorp_2F_Text_HandedFossilToResearcher:
	.string "Excellent!\n"
	.string "Let's do this right away.\p"
	.string "{PLAYER} handed the {STR_VAR_1} to\n"
	.string "the DEVON RESEARCHER.$"

RustboroCity_DevonCorp_2F_Text_FossilRegeneratorTakesTime:
	.string "The FOSSIL REGENERATOR takes a\n"
	.string "little while to work.\p"
	.string "Go for a walk, then come back to\n"
	.string "this floor and see me.$"

RustboroCity_DevonCorp_2F_Text_FossilizedMonBroughtBackToLife:
	.string "Thanks for waiting!\p"
	.string "Your fossilized POKéMON has been\n"
	.string "brought back to life!\p"
	.string "The fossil was an ancient POKéMON.\n"
	.string "{STR_VAR_2}, it was!$"

RustboroCity_DevonCorp_2F_Text_ReceivedMonFromResearcher:
	.string "{PLAYER} received {STR_VAR_2} from\n"
	.string "the DEVON RESEARCHER.$"

RustboroCity_DevonCorp_2F_EventScript_MatchCallScientist::
	msgbox RustboroCity_DevonCorp_2F_Text_MatchCallScientist, MSGBOX_NPC
	end

RustboroCity_DevonCorp_2F_Text_TalkToPokemonScientist:
	.string "We're developing a device for\n"
	.string "talking with POKéMON.\p"
	.string "But we haven't had much success...$"

RustboroCity_DevonCorp_2F_Text_BallScientist:
	.string "I'm developing new kinds of\n"
	.string "POKé BALLS...\p"
	.string "But I haven't made much headway...$"

RustboroCity_DevonCorp_2F_Text_PokenavScientist:
	.string "I'm an engineer at DEVON.\p"
	.string "I used to work on a handheld\n"
	.string "navigation gadget.\p"
	.string "It never left the drawing board.$"

RustboroCity_DevonCorp_2F_Text_PokemonDreamsScientist:
	.string "I'm trying to develop a device that\n"
	.string "visually reproduces the dreams of\l"
	.string "POKéMON...\p"
	.string "But it's not going well.$"

RustboroCity_DevonCorp_2F_Text_FossilScientist:
	.string "Our research on ancient POKéMON\n"
	.string "continues here.\p"
	.string "It's a slow, careful business.$"

RustboroCity_DevonCorp_2F_Text_MatchCallScientist:
	.string "Well, now what shall I work on\n"
	.string "developing next?\p"
	.string "Our company allows us to make our\n"
	.string "inspirations into reality.\p"
	.string "One couldn't ask for a better\n"
	.string "environment as an engineer.$"
