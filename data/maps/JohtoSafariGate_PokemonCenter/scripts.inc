JohtoSafariGate_PokemonCenter_MapScripts::
	.byte 0

JohtoSafariGate_PokemonCenter_EventScript_Nurse::
	lock
	faceplayer
	call EventScript_PkmnCenterNurse
	release
	end

@ v3 polish: the HnS Pokemon Center NPCs (plain chatter, no flags)
JohtoSafariGate_PokemonCenter_EventScript_Woman::
	msgbox JohtoSafariGate_PokemonCenter_Text_Woman, MSGBOX_NPC
	end

JohtoSafariGate_PokemonCenter_EventScript_Hiker::
	msgbox JohtoSafariGate_PokemonCenter_Text_Hiker, MSGBOX_NPC
	end

JohtoSafariGate_PokemonCenter_EventScript_Boy::
	msgbox JohtoSafariGate_PokemonCenter_Text_SafariSong, MSGBOX_NPC
	end

JohtoSafariGate_PokemonCenter_Text_Woman:
	.string "Those who come to a POKéMON CENTER\n"
	.string "often take good care of their\l"
	.string "POKéMON.\p"
	.string "Wouldn't you agree?$"

JohtoSafariGate_PokemonCenter_Text_Hiker:
	.string "After a long walk to find a POKéMON\n"
	.string "CENTER, when you're just about to\l"
	.string "fall flat.\p"
	.string "Then it feels like you are in\n"
	.string "paradise!$"

JohtoSafariGate_PokemonCenter_Text_SafariSong:
	.string "Safari, safari, it is so much fun.\n"
	.string "Safari, safari, so interesting, huh!\p"
	.string "So many POKéMON are waiting for us!\p"
	.string "That's a song I made up.\n"
	.string "I sing it when I am in the SAFARI\l"
	.string "ZONE.$"
