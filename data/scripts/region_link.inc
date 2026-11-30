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

@ HOOK for the later Elite Four round 2 work: call this when the player beats E4 round 2
@ (`call EventScript_GiveHoennTicket`, or `callnative`-free `goto` from a script that releases afterwards).
@ TODO(v3 Hoenn): the Hoenn ship (Vermilion <-> Slateport, same DoSeagallopFerryScene as the S.S. AQUA)
@ arrives with the Hoenn maps. Needed then: SEAGALLOP_SLATEPORT in constants/seagallop.h, a row in sSeag and
@ sTravelDirectionMatrix (src/seagallop.c), a Slateport entry in IsSeagallopPortAllowed (needs ITEM_HOENN_TICKET),
@ a sailor in the Slateport port map, and EventScript_SailToSlateport (copy EventScript_SailToOlivine).
EventScript_GiveHoennTicket::
	goto_if_set FLAG_GOT_HOENN_TICKET, EventScript_GiveHoennTicketDone
	checkitemspace ITEM_HOENN_TICKET
	goto_if_eq VAR_RESULT, FALSE, EventScript_HoennTicketNoRoom
	giveitem ITEM_HOENN_TICKET
	setflag FLAG_GOT_HOENN_TICKET
	msgbox Text_HoennTicketGiven
	call EventScript_HoennNotSailingYet @ BETA GATE: delete this line when the Hoenn ship is wired
EventScript_GiveHoennTicketDone::
	return

@ BETA GATE (Johto playtest): Hoenn is not playable yet. No ship, warp or connection leads there, and the Hoenn
@ Fly page only flies to visited towns, so this line is the whole gate. Remove it, and the call above, with the ship.
EventScript_HoennNotSailingYet::
	msgbox Text_HoennNotSailingYet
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

@ Vermilion sailor, player holds the JOHTO TICKET: one menu with OLIVINE CITY + every port the passes allow.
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

Text_HoennTicketGiven::
	.string "You received a HOENN TICKET!\p"
	.string "Keep it safe. It will get you\n"
	.string "aboard the ship to HOENN.$"

Text_HoennNotSailingYet::
	.string "The ship to HOENN isn't sailing yet.\n"
	.string "Hold on to the ticket for now!$"

Text_HoennTicketNoRoom::
	.string "Your BAG is full. Make some room\n"
	.string "so you can receive the HOENN TICKET.$"

Text_SSAquaDeparting::
	.string "Ticket checked!\p"
	.string "All aboard the S.S. AQUA!$"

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
