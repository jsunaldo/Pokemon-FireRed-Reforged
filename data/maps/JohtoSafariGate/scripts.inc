@ v3 polish (branch v3-polish): the HnS gate-yard NPCs. Text rewritten for the story (the player is the Kanto Champion with a
@ Ranger Pass). The ENERGY GURU sells the same vitamins as the Celadon Dept. Store. HnS's Sea/Lax Incense clerk and the
@ Butterfree/Light Sprite decoration were left out (no FR effect / no FR sprite). No flags are used by any of these NPCs.

JohtoSafariGate_MapScripts::
	.byte 0

JohtoSafariGate_EventScript_Silent::
	msgbox JohtoSafariGate_Text_Silent, MSGBOX_NPC
	end

JohtoSafariGate_EventScript_WorkerM::
	msgbox JohtoSafariGate_Text_ForeignFeeling, MSGBOX_NPC
	end

JohtoSafariGate_EventScript_Girl::
	msgbox JohtoSafariGate_Text_FirstCatch, MSGBOX_NPC
	end

JohtoSafariGate_EventScript_SlowpokeLady::
	msgbox JohtoSafariGate_Text_SlowpokeFan, MSGBOX_NPC
	end

JohtoSafariGate_EventScript_Engineer::
	msgbox JohtoSafariGate_Text_JigglypuffTrainer, MSGBOX_NPC
	end

JohtoSafariGate_EventScript_Kangaskhan::
	lock
	faceplayer
	waitse
	playmoncry SPECIES_KANGASKHAN, CRY_MODE_NORMAL
	msgbox JohtoSafariGate_Text_Kangaskhan
	waitmoncry
	release
	end

JohtoSafariGate_EventScript_Slowpoke::
	lock
	faceplayer
	waitse
	playmoncry SPECIES_SLOWPOKE, CRY_MODE_NORMAL
	msgbox JohtoSafariGate_Text_Slowpoke
	waitmoncry
	release
	end

JohtoSafariGate_EventScript_Jigglypuff::
	lock
	faceplayer
	waitse
	playmoncry SPECIES_JIGGLYPUFF, CRY_MODE_NORMAL
	msgbox JohtoSafariGate_Text_Jigglypuff
	waitmoncry
	release
	end

JohtoSafariGate_EventScript_EnergyGuru::
	goto_if_questlog EventScript_ReleaseEnd
	lock
	faceplayer
	message JohtoSafariGate_Text_EnergyGuru
	waitmessage
	pokemart JohtoSafariGate_Mart_Vitamins
	msgbox Text_PleaseComeAgain
	release
	end

	.align 2
JohtoSafariGate_Mart_Vitamins::
	.2byte ITEM_PROTEIN
	.2byte ITEM_IRON
	.2byte ITEM_CARBOS
	.2byte ITEM_ZINC
	.2byte ITEM_CALCIUM
	.2byte ITEM_HP_UP
	.2byte ITEM_NONE
	release
	end

JohtoSafariGate_Text_Silent:
	.string "I'm not much of a talker.\p"
	.string "Go on in and see the POKéMON for\n"
	.string "yourself.$"

JohtoSafariGate_Text_ForeignFeeling:
	.string "This SAFARI ZONE makes me feel like\n"
	.string "I'm in a foreign country.\p"
	.string "Funny, the POKéMON inside are all\n"
	.string "natives of JOHTO.$"

JohtoSafariGate_Text_FirstCatch:
	.string "I have always wanted to catch my\n"
	.string "first POKéMON at the SAFARI ZONE.$"

JohtoSafariGate_Text_SlowpokeFan:
	.string "There are many POKéMON to choose\n"
	.string "from, but nothing beats the cuteness\l"
	.string "of SLOWPOKE.\p"
	.string "People often say that I look like\n"
	.string "one!$"

JohtoSafariGate_Text_JigglypuffTrainer:
	.string "This SAFARI ZONE is great!\n"
	.string "I just kept going after POKéMON!\p"
	.string "That made my JIGGLYPUFF upset\n"
	.string "though.$"

JohtoSafariGate_Text_Kangaskhan:
	.string "KANGASKHAN: Gaaah!$"

JohtoSafariGate_Text_Slowpoke:
	.string "SLOWPOKE: Yaaawn?$"

JohtoSafariGate_Text_Jigglypuff:
	.string "JIGGLYPUFF: Jiggly!$"

JohtoSafariGate_Text_EnergyGuru:
	.string "I'm the ENERGY GURU! I'll go for it\n"
	.string "and sell you what you need!$"
