Route39_Barn_MapScripts::
	.byte 0

@ ---- Route 39 Moomoo quest (v3-moomoo): ported from Crystal Route39Barn.asm ----
Route39_Barn_EventScript_Twin::
	goto_if_questlog EventScript_ReleaseEnd
	lock
	faceplayer
	goto_if_set FLAG_HEALED_MOOMOO, Route39_Barn_EventScript_TwinHealed
	msgbox Route39_Barn_Text_TwinMoomooIsSick, MSGBOX_DEFAULT
	release
	end

Route39_Barn_EventScript_TwinHealed::
	msgbox Route39_Barn_Text_TwinMoomooIsBetter, MSGBOX_DEFAULT
	release
	end

Route39_Barn_EventScript_Moomoo::
	goto_if_questlog EventScript_ReleaseEnd
	lock
	goto_if_set FLAG_HEALED_MOOMOO, Route39_Barn_EventScript_HappyCow
	waitse
	playmoncry SPECIES_MILTANK, CRY_MODE_WEAK
	msgbox Route39_Barn_Text_MoomooWeakMoo, MSGBOX_DEFAULT
	waitmoncry
	msgbox Route39_Barn_Text_ItsCryIsWeak, MSGBOX_DEFAULT
	goto_if_unset FLAG_TALKED_TO_FARMER_ABOUT_MOOMOO, Route39_Barn_EventScript_MoomooEnd
	msgbox Route39_Barn_Text_AskGiveBerry, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Route39_Barn_EventScript_RefusedBerry
	checkitem ITEM_ORAN_BERRY
	goto_if_eq VAR_RESULT, FALSE, Route39_Barn_EventScript_NoBerries
	removeitem ITEM_ORAN_BERRY
	addvar VAR_MOOMOO_BERRIES, 1
	goto_if_eq VAR_MOOMOO_BERRIES, 3, Route39_Barn_EventScript_ThreeBerries
	goto_if_eq VAR_MOOMOO_BERRIES, 5, Route39_Barn_EventScript_FiveBerries
	goto_if_eq VAR_MOOMOO_BERRIES, 7, Route39_Barn_EventScript_SevenBerries
	msgbox Route39_Barn_Text_GaveBerry, MSGBOX_DEFAULT
	goto Route39_Barn_EventScript_MoomooEnd

Route39_Barn_EventScript_ThreeBerries::
	msgbox Route39_Barn_Text_GaveBerry, MSGBOX_DEFAULT
	msgbox Route39_Barn_Text_LittleHealthier, MSGBOX_DEFAULT
	goto Route39_Barn_EventScript_MoomooEnd

Route39_Barn_EventScript_FiveBerries::
	msgbox Route39_Barn_Text_GaveBerry, MSGBOX_DEFAULT
	msgbox Route39_Barn_Text_QuiteHealthy, MSGBOX_DEFAULT
	goto Route39_Barn_EventScript_MoomooEnd

Route39_Barn_EventScript_SevenBerries::
	playfanfare MUS_HEAL
	msgbox Route39_Barn_Text_GaveBerry, MSGBOX_DEFAULT
	waitfanfare
	msgbox Route39_Barn_Text_TotallyHealthy, MSGBOX_DEFAULT
	setflag FLAG_HEALED_MOOMOO
	goto Route39_Barn_EventScript_MoomooEnd

Route39_Barn_EventScript_NoBerries::
	msgbox Route39_Barn_Text_NoBerries, MSGBOX_DEFAULT
	goto Route39_Barn_EventScript_MoomooEnd

Route39_Barn_EventScript_RefusedBerry::
	msgbox Route39_Barn_Text_RefusedBerry, MSGBOX_DEFAULT
	goto Route39_Barn_EventScript_MoomooEnd

Route39_Barn_EventScript_HappyCow::
	waitse
	playmoncry SPECIES_MILTANK, CRY_MODE_NORMAL
	msgbox Route39_Barn_Text_HappyMoo, MSGBOX_DEFAULT
	waitmoncry
Route39_Barn_EventScript_MoomooEnd::
	release
	end

Route39_Barn_Text_TwinMoomooIsSick:
	.string "MOOMOO is sick…\p"
	.string "She needs lots of\n"
	.string "ORAN BERRIES.$"

Route39_Barn_Text_TwinMoomooIsBetter:
	.string "MOOMOO is all better!\n"
	.string "She's eating up a storm.$"

Route39_Barn_Text_MoomooWeakMoo:
	.string "MILTANK: …Moo…$"

Route39_Barn_Text_ItsCryIsWeak:
	.string "Its cry is weak…$"

Route39_Barn_Text_HappyMoo:
	.string "MILTANK: Mooo!$"

Route39_Barn_Text_AskGiveBerry:
	.string "Give an ORAN BERRY to\n"
	.string "MILTANK?$"

Route39_Barn_Text_GaveBerry:
	.string "{PLAYER} gave an ORAN BERRY\n"
	.string "to MILTANK.$"

Route39_Barn_Text_LittleHealthier:
	.string "MILTANK became a\n"
	.string "little healthier!$"

Route39_Barn_Text_QuiteHealthy:
	.string "MILTANK became\n"
	.string "quite healthy!$"

Route39_Barn_Text_TotallyHealthy:
	.string "MILTANK became\n"
	.string "totally healthy!$"

Route39_Barn_Text_NoBerries:
	.string "{PLAYER} has no\n"
	.string "ORAN BERRIES…$"

Route39_Barn_Text_RefusedBerry:
	.string "{PLAYER} wouldn't give an\n"
	.string "ORAN BERRY.\p"
	.string "MILTANK looks sad.$"
