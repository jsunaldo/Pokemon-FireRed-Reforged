CherrygroveCity_House1_MapScripts::
	.byte 0

@ ---- v3-npc ambient NPCs (tools_hns/npc/specs) BEGIN ----
CherrygroveCity_House1_EventScript_Baldingman::
	msgbox CherrygroveCity_House1_Text_Baldingman, MSGBOX_NPC
	end

CherrygroveCity_House1_Text_Baldingman:
	.string "Collecting BADGES all over\n"
	.string "JOHTO, are you?\p"
	.string "There are plenty of POKéMON\n"
	.string "GYMS out there for a trainer\l"
	.string "of your caliber.$"

CherrygroveCity_House1_EventScript_Kid::
	msgbox CherrygroveCity_House1_Text_Kid, MSGBOX_NPC
	end

CherrygroveCity_House1_Text_Kid:
	.string "When I get older, I'm going to\n"
	.string "be a GYM LEADER!\p"
	.string "I make my POKéMON battle with\n"
	.string "my friend's to make them\l"
	.string "tougher!$"
@ ---- v3-npc END ----
