JohtoSafariGate_PokemonCenter_MapScripts::
	.byte 0

JohtoSafariGate_PokemonCenter_EventScript_Nurse::
	lock
	faceplayer
	call EventScript_PkmnCenterNurse
	release
	end

@ v3 pcnpc: Safari-gate tips (no Crystal counterpart). The Hiker knows about the RANGER PASS stamp (Baoba hid it in the Embedded Tower).
JohtoSafariGate_PokemonCenter_EventScript_Woman::
	msgbox JohtoSafariGate_PokemonCenter_Text_Woman, MSGBOX_NPC
	end

JohtoSafariGate_PokemonCenter_EventScript_Hiker::
	lock
	faceplayer
	goto_if_set FLAG_RANGER_STAMP_JOHTO, JohtoSafariGate_PokemonCenter_EventScript_HikerStamped
	msgbox JohtoSafariGate_PokemonCenter_Text_Hiker, MSGBOX_DEFAULT
	release
	end

JohtoSafariGate_PokemonCenter_EventScript_HikerStamped::
	msgbox JohtoSafariGate_PokemonCenter_Text_HikerStamped, MSGBOX_DEFAULT
	release
	end

JohtoSafariGate_PokemonCenter_EventScript_Boy::
	msgbox JohtoSafariGate_PokemonCenter_Text_SafariSong, MSGBOX_NPC
	end

JohtoSafariGate_PokemonCenter_Text_Woman:
	.string "The JOHTO SAFARI ZONE is split\n"
	.string "into six areas: meadow, forest,\l"
	.string "lake, hills, desert and rocky\l"
	.string "shore.\p"
	.string "Each area has its own POKéMON, and\n"
	.string "only JOHTO's own kinds live here.\l"
	.string "Try every area!$"

JohtoSafariGate_PokemonCenter_Text_Hiker:
	.string "I want to FREE ROAM the SAFARI\n"
	.string "ZONE with my own POKé BALLS.\p"
	.string "But you need the JOHTO stamp on\n"
	.string "your RANGER PASS first.\p"
	.string "BAOBA hid it in the EMBEDDED TOWER\n"
	.string "on ROUTE 47. Be careful out there!$"

JohtoSafariGate_PokemonCenter_Text_HikerStamped:
	.string "You have the JOHTO stamp on your\n"
	.string "RANGER PASS? Lucky you!\p"
	.string "With FREE ROAM there's no step\n"
	.string "limit, and you can use your own\l"
	.string "POKé BALLS in every area.$"

JohtoSafariGate_PokemonCenter_Text_SafariSong:
	.string "Safari, safari, it is so much fun.\n"
	.string "Safari, safari, so interesting, huh!\p"
	.string "So many POKéMON are waiting for us!\p"
	.string "That's a song I made up.\n"
	.string "I sing it when I am in the SAFARI\l"
	.string "ZONE.$"
