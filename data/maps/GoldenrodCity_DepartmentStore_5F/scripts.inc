GoldenrodCity_DepartmentStore_5F_MapScripts::
	map_script MAP_SCRIPT_ON_FRAME_TABLE, GoldenrodCity_DepartmentStore_5F_OnFrame
	.byte 0

GoldenrodCity_DepartmentStore_5F_OnFrame::
	map_script_2 VAR_JOHTO_ELEVATOR, 1, GoldenrodDeptElevator_EventScript_StepOut
	.2byte 0

GoldenrodCity_DepartmentStore_5F_EventScript_Elevator::
	setvar VAR_0x8004, 1
	setvar VAR_0x8005, 8
	goto GoldenrodDeptElevator_EventScript_Ride
	end

GoldenrodCity_DepartmentStore_5F_EventScript_Clerk::
	goto_if_questlog EventScript_ReleaseEnd
	lock
	faceplayer
	message Text_MayIHelpYou
	waitmessage
	pokemart GoldenrodCity_DepartmentStore_5F_Items
	msgbox Text_PleaseComeAgain
	release
	end

	.align 2
GoldenrodCity_DepartmentStore_5F_Items::
	.2byte ITEM_TM34
	.2byte ITEM_TM35
	.2byte ITEM_TM13
	.2byte ITEM_TM31
	.2byte ITEM_TM39
	.2byte ITEM_NONE
	release
	end

@ v3 Johto in-game trade (Crystal Legacy): done-state lives in a bit of VAR_JOHTO_TRADES_DONE
GoldenrodCity_DepartmentStore_5F_EventScript_Mike::
	lock
	faceplayer
	setvar VAR_0x8008, INGAME_TRADE_MACHOP
	specialvar VAR_RESULT, IsJohtoTradeDone
	goto_if_eq VAR_RESULT, TRUE, GoldenrodCity_DepartmentStore_5F_EventScript_MikeDone
	call EventScript_GetInGameTradeSpeciesInfo
	msgbox GoldenrodCity_DepartmentStore_5F_Text_MikeIntro, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, GoldenrodCity_DepartmentStore_5F_EventScript_MikeDecline
	call EventScript_ChooseMonForInGameTrade
	goto_if_ge VAR_0x8004, PARTY_SIZE, GoldenrodCity_DepartmentStore_5F_EventScript_MikeDecline
	call EventScript_GetInGameTradeSpecies
	goto_if_ne VAR_RESULT, VAR_0x8009, GoldenrodCity_DepartmentStore_5F_EventScript_MikeWrong
	call EventScript_DoInGameTrade
	setvar VAR_0x8008, INGAME_TRADE_MACHOP
	special SetJohtoTradeDone
	msgbox GoldenrodCity_DepartmentStore_5F_Text_MikeComplete, MSGBOX_DEFAULT
	release
	end

GoldenrodCity_DepartmentStore_5F_EventScript_MikeDecline::
	msgbox GoldenrodCity_DepartmentStore_5F_Text_MikeDecline, MSGBOX_DEFAULT
	release
	end

GoldenrodCity_DepartmentStore_5F_EventScript_MikeWrong::
	bufferspeciesname STR_VAR_1, VAR_0x8009
	msgbox GoldenrodCity_DepartmentStore_5F_Text_MikeWrong, MSGBOX_DEFAULT
	release
	end

GoldenrodCity_DepartmentStore_5F_EventScript_MikeDone::
	msgbox GoldenrodCity_DepartmentStore_5F_Text_MikeAfter, MSGBOX_DEFAULT
	release
	end

GoldenrodCity_DepartmentStore_5F_Text_MikeIntro:
	.string "I collect POKéMON, but I'm still\nmissing a {STR_VAR_1}.\pWill you swap yours for my\n{STR_VAR_2}?$"

GoldenrodCity_DepartmentStore_5F_Text_MikeDecline:
	.string "Oh, all right. The offer stands.$"

GoldenrodCity_DepartmentStore_5F_Text_MikeWrong:
	.string "That's no {STR_VAR_1}.\pCome back when you have one.$"

GoldenrodCity_DepartmentStore_5F_Text_MikeComplete:
	.string "Great! Take good care of MUSCLE.$"

GoldenrodCity_DepartmentStore_5F_Text_MikeAfter:
	.string "How is MUSCLE doing? It loves\nto flex when it's happy.$"

@ ---- v3-npc ambient NPCs (tools_hns/npc/specs) BEGIN ----
GoldenrodCity_DepartmentStore_5F_EventScript_PokefanM::
	msgbox GoldenrodCity_DepartmentStore_5F_Text_PokefanM, MSGBOX_NPC
	end

GoldenrodCity_DepartmentStore_5F_Text_PokefanM:
	.string "You can't rename a POKéMON you get\n"
	.string "in a trade.\p"
	.string "The name is a reflection of the\n"
	.string "original trainer's feelings for it.$"

@ emptysweep BEGIN

GoldenrodCity_DepartmentStore_5F_EventScript_TradeFan::
	msgbox GoldenrodCity_DepartmentStore_5F_Text_TradeFan, MSGBOX_NPC
	end

GoldenrodCity_DepartmentStore_5F_Text_TradeFan:
	.string "You can't rename a POKéMON you get\n"
	.string "in a trade.\p"
	.string "The name is a reflection of the\n"
	.string "original trainer's feelings for it.$"
@ emptysweep END
@ ---- v3-npc END ----


@ Floor directory sign (Crystal GoldenrodDeptStore5F), restored 2026-12-10
GoldenrodCity_DepartmentStore_5F_EventScript_Directory::
	msgbox GoldenrodCity_DepartmentStore_5F_Text_Directory, MSGBOX_SIGN
	end

GoldenrodCity_DepartmentStore_5F_Text_Directory:
	.string "Customize Your POKéMON\p5F TM CORNER$"
