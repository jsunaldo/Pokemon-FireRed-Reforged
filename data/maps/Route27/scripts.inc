Route27_MapScripts::
	.byte 0

Route27_EventScript_Fatman::
	msgbox Route27_Text_FisherMessage, MSGBOX_NPC
	end

Route27_EventScript_TohjoFallsSign::
	msgbox TohjoFalls_Text_Sign, MSGBOX_SIGN
	end

Route27_Text_FisherMessage:
    .string "Do you know what you just did?\p"
    .string "You've taken your first step into\n"
    .string "KANTO.\p"
    .string "Check your POKéGEAR MAP and see.$"

TohjoFalls_Text_Sign:
    .string "TOHJO FALLS\p"
    .string "THE LINK BETWEEN KANTO AND JOHTO$"
