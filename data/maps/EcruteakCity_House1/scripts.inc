EcruteakCity_House1_MapScripts::
	.byte 0

@ ---- v3-npc ambient NPCs (tools_hns/npc/specs) BEGIN ----
EcruteakCity_House1_EventScript_Gramps::
	msgbox EcruteakCity_House1_Text_Gramps, MSGBOX_NPC
	end

EcruteakCity_House1_Text_Gramps:
	.string "This happened when I was young.\p"
	.string "The sky suddenly turned black. A\n"
	.string "giant flying POKéMON was blocking\l"
	.string "out the sun.\p"
	.string "I wonder what that POKéMON was?\n"
	.string "It was like a bird and a dragon.$"

EcruteakCity_House1_EventScript_Youngster::
	msgbox EcruteakCity_House1_Text_Youngster, MSGBOX_NPC
	end

EcruteakCity_House1_Text_Youngster:
	.string "Is there really a POKéMON that big?\p"
	.string "If it exists, it must be powerful.$"
@ ---- v3-npc END ----
