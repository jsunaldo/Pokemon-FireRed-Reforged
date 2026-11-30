CherrygroveCity_House3_MapScripts::
	.byte 0

@ ---- v3-npc ambient NPCs (tools_hns/npc/specs) BEGIN ----
CherrygroveCity_House3_EventScript_Boy::
	msgbox CherrygroveCity_House3_Text_Boy, MSGBOX_NPC
	end

CherrygroveCity_House3_Text_Boy:
	.string "POKéMON gain experience in\n"
	.string "battle and change their form.$"

CherrygroveCity_House3_EventScript_Girl::
	msgbox CherrygroveCity_House3_Text_Girl, MSGBOX_NPC
	end

CherrygroveCity_House3_Text_Girl:
	.string "POKéMON change?\p"
	.string "I would be shocked if one did\n"
	.string "that!$"
@ ---- v3-npc END ----
