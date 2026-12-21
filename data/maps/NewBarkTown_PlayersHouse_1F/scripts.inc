NewBarkTown_PlayersHouse_1F_MapScripts::
	.byte 0

@ ---- v3-npc ambient NPCs (tools_hns/npc/specs) BEGIN ----
@ emptysweep BEGIN

NewBarkTown_PlayersHouse_1F_EventScript_MotherOfGold::
	goto_if_set FLAG_CAST_GOLD_MET, NewBarkTown_PlayersHouse_1F_EventScript_MotherOfGoldAway
	msgbox NewBarkTown_PlayersHouse_1F_Text_MotherOfGoldHome, MSGBOX_NPC
	end

NewBarkTown_PlayersHouse_1F_EventScript_MotherOfGoldAway::
	msgbox NewBarkTown_PlayersHouse_1F_Text_MotherOfGold, MSGBOX_NPC
	end

NewBarkTown_PlayersHouse_1F_Text_MotherOfGoldHome:
	.string "My son GOLD is just outside.\n"
	.string "He's been itching for a battle.\p"
	.string "You're the champion from KANTO,\n"
	.string "aren't you? Go easy on him!$"

NewBarkTown_PlayersHouse_1F_Text_MotherOfGold:
	.string "My son GOLD went to MT. SILVER\n"
	.string "to train. He never writes home.\p"
	.string "You're the champion from KANTO,\n"
	.string "aren't you? I'm glad he has such\l"
	.string "strong trainers to look up to.\p"
	.string "Please, make yourself at home.$"
@ emptysweep END
@ ---- v3-npc END ----

NewBarkTown_PlayersHouse_1F_EventScript_Sink::
	msgbox NewBarkTown_PlayersHouse_1F_Text_Sink, MSGBOX_SIGN
	end

NewBarkTown_PlayersHouse_1F_Text_Sink:
	.string "The sink is spotless.$"

NewBarkTown_PlayersHouse_1F_EventScript_Stove::
	msgbox NewBarkTown_PlayersHouse_1F_Text_Stove, MSGBOX_SIGN
	end

NewBarkTown_PlayersHouse_1F_Text_Stove:
	.string "Something smells good on\n"
	.string "the stove.$"

NewBarkTown_PlayersHouse_1F_EventScript_Fridge::
	msgbox NewBarkTown_PlayersHouse_1F_Text_Fridge, MSGBOX_SIGN
	end

NewBarkTown_PlayersHouse_1F_Text_Fridge:
	.string "The fridge is full of food\n"
	.string "for a growing TRAINER.$"
