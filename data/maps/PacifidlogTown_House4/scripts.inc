PacifidlogTown_House4_MapScripts::
	.byte 0

PacifidlogTown_House4_EventScript_Woman::
	msgbox PacifidlogTown_House4_Text_PeopleSawHighFlyingPokemon, MSGBOX_NPC
	end

PacifidlogTown_House4_EventScript_LittleGirl::
	msgbox PacifidlogTown_House4_Text_SkyPokemon, MSGBOX_NPC
	end

PacifidlogTown_House4_EventScript_Boy::
	msgbox PacifidlogTown_House4_Text_Boy, MSGBOX_NPC
	end

PacifidlogTown_House4_Text_PeopleSawHighFlyingPokemon:
	.string "People were saying they saw a\n"
	.string "POKéMON flying high above HOENN.\p"
	.string "Is it flying around all the time?\n"
	.string "Doesn't it need to rest somewhere?$"

PacifidlogTown_House4_Text_SkyPokemon:
	.string "A sky POKéMON!\n"
	.string "A sky POKéMON!$"

PacifidlogTown_House4_Text_Boy:
	.string "Where did you come from?\p"
	.string "You have to come from somewhere.\p"
	.string "Don't tell me you were born at the\n"
	.string "bottom of the sea!$"
