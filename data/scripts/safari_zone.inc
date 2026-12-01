SafariZone_EventScript_OutOfBallsMidBattle::
	setvar VAR_MAP_SCENE_FUCHSIA_CITY_SAFARI_ZONE_ENTRANCE, 3
	special ExitSafariMode
	goto_if_eq VAR_SAFARI_WHICH, 1, SafariZone_EventScript_OutOfBallsMidBattleJohto
	goto_if_eq VAR_SAFARI_WHICH, 3, SafariZone_EventScript_OutOfBallsMidBattleHoenn
	setwarp MAP_FUCHSIA_CITY_SAFARI_ZONE_ENTRANCE, 4, 1
	end

@ v3: Hoenn Safari Game (VAR_SAFARI_WHICH 3) returns to the Hoenn gate (the safari door tile at (2, 5))
SafariZone_EventScript_OutOfBallsMidBattleHoenn::
	setwarp MAP_ROUTE121_SAFARI_ZONE_ENTRANCE, 2, 5
	end

@ v3: Johto Safari Game (VAR_SAFARI_WHICH 1) returns to the Johto gate lobby
SafariZone_EventScript_OutOfBallsMidBattleJohto::
	setwarp MAP_JOHTO_SAFARI_GATE_LOBBY, 9, 1
	end

SafariZone_EventScript_Exit::
	setvar VAR_MAP_SCENE_FUCHSIA_CITY_SAFARI_ZONE_ENTRANCE, 1
	special ExitSafariMode
	goto_if_eq VAR_SAFARI_WHICH, 1, SafariZone_EventScript_ExitJohto
	goto_if_eq VAR_SAFARI_WHICH, 3, SafariZone_EventScript_ExitHoenn
	warp MAP_FUCHSIA_CITY_SAFARI_ZONE_ENTRANCE, 4, 1
	waitstate
	end

SafariZone_EventScript_ExitHoenn::
	warp MAP_ROUTE121_SAFARI_ZONE_ENTRANCE, 2, 5
	waitstate
	end

SafariZone_EventScript_ExitJohto::
	warp MAP_JOHTO_SAFARI_GATE_LOBBY, 9, 1
	waitstate
	end

SafariZone_EventScript_RetirePrompt::
	lockall
	msgbox SafariZone_Text_WouldYouLikeToExit, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, YES, SafariZone_EventScript_Retire
	releaseall
	end

SafariZone_EventScript_Retire::
	goto SafariZone_EventScript_Exit

SafariZone_EventScript_TimesUp::
	lockall
	playse SE_DING_DONG
	msgbox SafariZone_Text_TimesUp
	goto SafariZone_EventScript_Exit
	end

SafariZone_EventScript_OutOfBalls::
	lockall
	playse SE_DING_DONG
	msgbox SafariZone_Text_OutOfBalls
	goto SafariZone_EventScript_Exit
	end
