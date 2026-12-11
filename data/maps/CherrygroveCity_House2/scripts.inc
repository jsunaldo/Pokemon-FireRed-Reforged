CherrygroveCity_House2_MapScripts::
	.byte 0

@ ---- v3-npc ambient NPCs (tools_hns/npc/specs) BEGIN ----
CherrygroveCity_House2_EventScript_GuideGent::
	msgbox CherrygroveCity_House2_Text_GuideGent, MSGBOX_NPC
	end

CherrygroveCity_House2_Text_GuideGent:
	.string "When I was a wee lad, I was a\n"
	.string "hotshot trainer!\p"
	.string "Here's a word of advice:\n"
	.string "Catch lots of POKéMON!\p"
	.string "Treat them all with kindness!$"

@ emptysweep BEGIN

CherrygroveCity_House2_EventScript_Lass::
	msgbox CherrygroveCity_House2_Text_Lass, MSGBOX_NPC
	end

CherrygroveCity_House2_Text_Lass:
	.string "POKéMON change?\p"
	.string "I would be shocked if one did that!$"

CherrygroveCity_House2_EventScript_Youngster::
	msgbox CherrygroveCity_House2_Text_Youngster, MSGBOX_NPC
	end

CherrygroveCity_House2_Text_Youngster:
	.string "POKéMON gain experience in battle\n"
	.string "and change their form.$"
@ emptysweep END
@ ---- v3-npc END ----

