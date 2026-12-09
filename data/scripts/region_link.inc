@ v3.0 region link: JOHTO TICKET (Celio), HOENN TICKET (hook for Elite Four round 2).

@ Gives the JOHTO TICKET once. Called by Celio after the Sapphire is handed over, and again
@ whenever the player talks to Celio without having received it (bag full).
EventScript_GiveJohtoTicket::
	goto_if_set FLAG_GOT_JOHTO_TICKET, EventScript_GiveJohtoTicketDone
	checkitemspace ITEM_JOHTO_TICKET
	goto_if_eq VAR_RESULT, FALSE, EventScript_JohtoTicketNoRoom
	msgbox Text_CelioJohtoTicket
	giveitem ITEM_JOHTO_TICKET
	setflag FLAG_GOT_JOHTO_TICKET
	msgbox Text_CelioJohtoTicketExplain
EventScript_GiveJohtoTicketDone::
	return

EventScript_JohtoTicketNoRoom::
	msgbox Text_CelioJohtoTicketNoRoom
	return

@ Celio's CERULEAN KEY (opens the sealed CERULEAN CAVE door). Skipped if already used (unsealed) or already in the bag.
@ If the BAG is full the line is held back and Celio retries on the next talk (see CelioCheckJohtoTicket).
EventScript_GiveCeruleanKey::
	goto_if_set FLAG_CERULEAN_CAVE_UNSEALED, EventScript_GiveCeruleanKeyDone
	checkitem ITEM_CERULEAN_KEY
	goto_if_eq VAR_RESULT, TRUE, EventScript_GiveCeruleanKeyDone
	checkitemspace ITEM_CERULEAN_KEY
	goto_if_eq VAR_RESULT, FALSE, EventScript_CeruleanKeyNoRoom
	msgbox Text_CelioCeruleanKey
	giveitem ITEM_CERULEAN_KEY
EventScript_GiveCeruleanKeyDone::
	return

EventScript_CeruleanKeyNoRoom::
	msgbox Text_CelioCeruleanKeyNoRoom
	return

@ Called when the player beats Champion Lance (E4 round 2). The Hoenn ship (Vermilion <-> Slateport) uses the same
@ DoSeagallopFerryScene as the S.S. AQUA; the Vermilion sailor lists SLATEPORT CITY once the HOENN TICKET is in the bag.
EventScript_GiveHoennTicket::
	goto_if_set FLAG_GOT_HOENN_TICKET, EventScript_GiveHoennTicketDone
	checkitemspace ITEM_HOENN_TICKET
	goto_if_eq VAR_RESULT, FALSE, EventScript_HoennTicketNoRoom
	giveitem ITEM_HOENN_TICKET
	setflag FLAG_GOT_HOENN_TICKET
	msgbox Text_HoennTicketGiven
EventScript_GiveHoennTicketDone::
	return

EventScript_HoennTicketNoRoom::
	msgbox Text_HoennTicketNoRoom
	return

@ S.S. AQUA, Olivine side. VAR_0x8004 = origin, VAR_0x8006 = destination.
OlivineCity_PortOutside_EventScript_Sailor::
	lock
	faceplayer
	goto_if_questlog EventScript_ReleaseEnd
	checkitem ITEM_JOHTO_TICKET
	goto_if_eq VAR_RESULT, FALSE, OlivineCity_PortOutside_EventScript_NoTicket
	msgbox OlivineCity_PortOutside_Text_BackToVermilion, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, OlivineCity_PortOutside_EventScript_StayInOlivine
	setvar VAR_0x8004, SEAGALLOP_OLIVINE_CITY
	goto EventScript_SailToVermilionFromOlivine
	end

OlivineCity_PortOutside_EventScript_NoTicket::
	msgbox OlivineCity_PortOutside_Text_NeedTicket
	release
	end

OlivineCity_PortOutside_EventScript_StayInOlivine::
	msgbox OlivineCity_PortOutside_Text_StayAWhile
	release
	end

EventScript_SailToVermilionFromOlivine::
	setvar VAR_0x8006, SEAGALLOP_VERMILION_CITY
	msgbox Text_SSAquaDeparting
	goto EventScript_SetSail
	end

@ Vermilion side: VAR_0x8004 = SEAGALLOP_VERMILION_CITY.
EventScript_SailToOlivine::
	setvar VAR_0x8006, SEAGALLOP_OLIVINE_CITY
	msgbox Text_SSAquaDeparting
	goto EventScript_SetSail
	end

@ Hoenn ship, Slateport side. VAR_0x8004 = origin, VAR_0x8006 = destination.
SlateportCity_Harbor_EventScript_Sailor::
	lock
	faceplayer
	goto_if_questlog EventScript_ReleaseEnd
	checkitem ITEM_HOENN_TICKET
	goto_if_eq VAR_RESULT, FALSE, SlateportCity_Harbor_EventScript_NoTicket
	msgbox SlateportCity_Harbor_Text_BackToVermilion, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, SlateportCity_Harbor_EventScript_StayInHoenn
	setvar VAR_0x8004, SEAGALLOP_SLATEPORT_CITY
	goto EventScript_SailToVermilionFromSlateport
	end

SlateportCity_Harbor_EventScript_NoTicket::
	msgbox SlateportCity_Harbor_Text_NeedTicket
	release
	end

SlateportCity_Harbor_EventScript_StayInHoenn::
	msgbox SlateportCity_Harbor_Text_StayAWhile
	release
	end

EventScript_SailToVermilionFromSlateport::
	setvar VAR_0x8006, SEAGALLOP_VERMILION_CITY
	msgbox Text_SSTidalDeparting
	goto EventScript_SetSail
	end

@ Vermilion side: VAR_0x8004 = SEAGALLOP_VERMILION_CITY.
EventScript_SailToSlateport::
	setvar VAR_0x8006, SEAGALLOP_SLATEPORT_CITY
	msgbox Text_SSTidalDeparting
	goto EventScript_SetSail
	end

@ Vermilion sailor, player holds the JOHTO or HOENN TICKET: one menu with OLIVINE CITY / SLATEPORT CITY + every port the passes allow.
VermilionCity_EventScript_ChooseSeagallopDestJohto::
	goto_if_questlog EventScript_ReleaseEnd
	special QuestLog_CutRecording
	message Text_WhereDoYouWantToSail
	waitmessage
	goto EventScript_SeagallopListMenu
	end

Text_CelioJohtoTicket::
	.string "I couldn't have linked up with\n"
	.string "HOENN without you.\p"
	.string "Please take this as thanks.\n"
	.string "It's a ticket for the S.S. AQUA!$"

Text_CelioJohtoTicketExplain::
	.string "The S.S. AQUA sails from\n"
	.string "VERMILION CITY to OLIVINE CITY\l"
	.string "in the JOHTO region.\p"
	.string "Show the JOHTO TICKET to the sailor\n"
	.string "at the VERMILION CITY pier.$"

Text_CelioJohtoTicketNoRoom::
	.string "I have a JOHTO TICKET for you,\n"
	.string "but your BAG is full.\p"
	.string "Make some room, then come see me.$"

Text_CelioCeruleanKey::
	.string "Oh, one more thing!\p"
	.string "BILL and I built a lock for a cave\n"
	.string "near CERULEAN CITY.\p"
	.string "It keeps everyone out until a\n"
	.string "TRAINER strong enough comes along.\p"
	.string "I'd say that's you.\n"
	.string "Here, take the key.$"

Text_CelioCeruleanKeyNoRoom::
	.string "I have a key for you,\n"
	.string "but your BAG is full.\p"
	.string "Make some room, then come see me.$"

Text_HoennTicketGiven::
	.string "You received a HOENN TICKET!\p"
	.string "Keep it safe. It's your pass for\n"
	.string "the S.S. TIDAL to HOENN.\p"
	.string "Show it to the sailor at the\n"
	.string "VERMILION CITY pier.$"

Text_HoennTicketNoRoom::
	.string "Your BAG is full. Make some room\n"
	.string "so you can receive the HOENN\l"
	.string "TICKET.$"

Text_SSAquaDeparting::
	.string "Ticket checked!\p"
	.string "All aboard the S.S. AQUA!$"

Text_SSTidalDeparting::
	.string "Ticket checked!\p"
	.string "All aboard the S.S. TIDAL!\n"
	.string "Next stop, SLATEPORT CITY!$"

SlateportCity_Harbor_Text_BackToVermilion::
	.string "Welcome aboard the S.S. TIDAL!\p"
	.string "Shall I take you back to\n"
	.string "VERMILION CITY in KANTO?$"

SlateportCity_Harbor_Text_NeedTicket::
	.string "Sorry, but you can't board the\n"
	.string "S.S. TIDAL without a HOENN TICKET.$"

SlateportCity_Harbor_Text_StayAWhile::
	.string "Take your time. The S.S. TIDAL\n"
	.string "sails whenever you're ready.$"

Text_SSAquaNeedTicketVermilion::
	.string "Sorry, but you can't board the\n"
	.string "S.S. AQUA without a JOHTO TICKET.$"

OlivineCity_PortOutside_Text_BackToVermilion::
	.string "Welcome aboard the S.S. AQUA!\p"
	.string "Shall I take you back to\n"
	.string "VERMILION CITY?$"

OlivineCity_PortOutside_Text_NeedTicket::
	.string "Sorry, but you can't board the\n"
	.string "S.S. AQUA without a JOHTO TICKET.$"

OlivineCity_PortOutside_Text_StayAWhile::
	.string "Take your time. The S.S. AQUA\n"
	.string "sails whenever you're ready.$"

@ Shared: a Ranger stamp flag is set before the RANGER PASS is given, so an interrupted gift would lose the pass for good.
EventScript_RegiveRangerPass::
	checkitem ITEM_RANGER_PASS
	goto_if_eq VAR_RESULT, TRUE, EventScript_RegiveRangerPassDone
	giveitem ITEM_RANGER_PASS
EventScript_RegiveRangerPassDone::
	return
