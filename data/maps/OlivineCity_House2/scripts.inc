OlivineCity_House2_MapScripts::
	.byte 0

@ ---- v3-npc ambient NPCs (tools_hns/npc/specs) BEGIN ----
OlivineCity_House2_EventScript_PunisherBoy::
	msgbox OlivineCity_House2_Text_PunisherBoy, MSGBOX_NPC
	end

OlivineCity_House2_Text_PunisherBoy:
	.string "Whenever I get in trouble,\n"
	.string "big bro always scares me.$"

OlivineCity_House2_EventScript_Punisher::
	msgbox OlivineCity_House2_Text_Punisher, MSGBOX_NPC
	end

OlivineCity_House2_Text_Punisher:
	.string "Bad kids get sent up the whole\n"
	.string "LIGHTHOUSE staircase at night!\p"
	.string "That's how I keep my little\n"
	.string "brother in line. Heh heh!$"
@ ---- v3-npc END ----
