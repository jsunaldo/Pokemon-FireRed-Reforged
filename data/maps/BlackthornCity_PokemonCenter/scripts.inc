BlackthornCity_PokemonCenter_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, BlackthornCity_PokemonCenter_OnTransition
	.byte 0

BlackthornCity_PokemonCenter_OnTransition::
	setrespawn HEAL_LOCATION_JOHTO_BLACKTHORN
	end

BlackthornCity_PokemonCenter_EventScript_Nurse::
	lock
	faceplayer
	call EventScript_PkmnCenterNurse
	release
	end

BlackthornCity_PokemonCenter_EventScript_Gent::
	msgbox BlackthornCity_PokemonCenter1FGentlemanText, MSGBOX_NPC
	end

BlackthornCity_PokemonCenter_EventScript_Twin::
	msgbox BlackthornCity_PokemonCenter1FTwinText, MSGBOX_NPC
	end

BlackthornCity_PokemonCenter1FGentlemanText:
	.string "Deep inside far-off INDIGO\n"
	.string "PLATEAU is the POKéMON LEAGUE.\p"
	.string "I hear the best trainers gather\n"
	.string "there from around the country.$"

BlackthornCity_PokemonCenter1FTwinText:
	.string "There was this move I just had\n"
	.string "to teach my POKéMON.\p"
	.string "So I got the MOVE DELETER to make\n"
	.string "it forget an old move.$"

@ ---- v3-npc ambient NPCs (tools_hns/npc/specs) BEGIN ----
@ pcnpc BEGIN

BlackthornCity_PokemonCenter_EventScript_CooltrainerM::
	lock
	faceplayer
	specialvar VAR_RESULT, GetLeadMonFriendship
	goto_if_lt VAR_RESULT, 2, BlackthornCity_PokemonCenter_EventScript_CooltrainerM_Low
	goto_if_lt VAR_RESULT, 4, BlackthornCity_PokemonCenter_EventScript_CooltrainerM_Mid
	msgbox BlackthornCity_PokemonCenter_Text_CooltrainerM_High, MSGBOX_DEFAULT
	release
	end

BlackthornCity_PokemonCenter_EventScript_CooltrainerM_Low:
	msgbox BlackthornCity_PokemonCenter_Text_CooltrainerM_Low, MSGBOX_DEFAULT
	release
	end

BlackthornCity_PokemonCenter_EventScript_CooltrainerM_Mid:
	msgbox BlackthornCity_PokemonCenter_Text_CooltrainerM_Mid, MSGBOX_DEFAULT
	release
	end

BlackthornCity_PokemonCenter_Text_CooltrainerM_Low:
	.string "Your POKéMON still seems wary\n"
	.string "of you.\p"
	.string "Treat it kindly and that will\n"
	.string "change.$"

BlackthornCity_PokemonCenter_Text_CooltrainerM_Mid:
	.string "Your POKéMON is warming up to you.\n"
	.string "Keep battling side by side.$"

BlackthornCity_PokemonCenter_Text_CooltrainerM_High:
	.string "That POKéMON would follow you\n"
	.string "anywhere. Anyone can see it!$"
@ pcnpc END
@ ---- v3-npc END ----
