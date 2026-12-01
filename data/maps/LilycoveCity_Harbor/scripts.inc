LilycoveCity_Harbor_MapScripts::
	.byte 0

LilycoveCity_Harbor_EventScript_Sailor::
	lock
	faceplayer
	goto_if_unset FLAG_HOENN_LEAGUE_CLEARED, LilycoveCity_Harbor_EventScript_SailorPlain
	goto_if_set FLAG_HLEG_DONE_LATIAS, LilycoveCity_Harbor_EventScript_SailorPlain
	msgbox LilycoveCity_Harbor_Text_SouthernOffer, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, LilycoveCity_Harbor_EventScript_SailorNo
	msgbox LilycoveCity_Harbor_Text_SouthernGo, MSGBOX_DEFAULT
	closemessage
	fadescreen FADE_TO_BLACK
	warp MAP_SOUTHERN_ISLAND_EXTERIOR, 255, 13, 22
	waitstate
	release
	end

LilycoveCity_Harbor_EventScript_SailorNo::
	msgbox LilycoveCity_Harbor_Text_SouthernNo, MSGBOX_DEFAULT
	release
	end

LilycoveCity_Harbor_EventScript_SailorPlain::
	msgbox LilycoveCity_Harbor_Text_Sailor, MSGBOX_DEFAULT
	release
	end

LilycoveCity_Harbor_Text_Sailor:
	.string "The S.S. TIDAL is sailing again.\p"
	.string "After all that waiting, my crew is\p"
	.string "finally back to work. Smooth seas!$"

LilycoveCity_Harbor_Text_SouthernOffer:
	.string "Hey, CHAMPION! Sailors whisper\n"
	.string "about an island far to the south\l"
	.string "where a rare POKEMON rests.\p"
	.string "I can take you there. Shall I?$"

LilycoveCity_Harbor_Text_SouthernGo:
	.string "SOUTHERN ISLAND it is.\n"
	.string "Hold on tight!$"

LilycoveCity_Harbor_Text_SouthernNo:
	.string "Just say the word when you want\n"
	.string "to go.$"
