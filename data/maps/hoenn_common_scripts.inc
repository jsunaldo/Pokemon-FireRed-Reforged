Hoenn_OnTransition_HideTrainerStubs::
	setflag FLAG_HIDE_HOENN_TRAINER_STUBS
	end

Hoenn_EventScript_TrainerStub::
	msgbox Hoenn_Text_NpcStub, MSGBOX_NPC
	end

Hoenn_Text_NpcStub:
	.string "It's been peaceful around HOENN\n"
	.string "lately. Nobody misses the trouble.$"

Hoenn_Text_SignStub:
	.string "There's nothing of interest here.$"

Hoenn_EventScript_PokemartSign::
	msgbox Hoenn_Text_PokemartSign, MSGBOX_SIGN
	end

Hoenn_EventScript_PokemonCenterSign::
	msgbox Hoenn_Text_PokemonCenterSign, MSGBOX_SIGN
	end

Hoenn_Text_PokemartSign:
	.string "POKéMON MART$"

Hoenn_Text_PokemonCenterSign:
	.string "POKéMON CENTER$"
