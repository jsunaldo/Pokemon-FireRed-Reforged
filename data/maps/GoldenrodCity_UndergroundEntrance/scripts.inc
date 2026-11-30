GoldenrodCity_UndergroundEntrance_MapScripts::
	.byte 0

@ ---- v3-npc ambient NPCs (tools_hns/npc/specs) BEGIN ----
GoldenrodCity_UndergroundEntrance_EventScript_Teacher::
	msgbox GoldenrodCity_UndergroundEntrance_Text_Teacher, MSGBOX_NPC
	end

GoldenrodCity_UndergroundEntrance_Text_Teacher:
	.string "There are some shops downstairs.\n"
	.string "But there are also trainers.\p"
	.string "I'm scared to go down there.$"

GoldenrodCity_UndergroundEntrance_EventScript_SuperNerd::
	msgbox GoldenrodCity_UndergroundEntrance_Text_SuperNerd, MSGBOX_NPC
	end

GoldenrodCity_UndergroundEntrance_Text_SuperNerd:
	.string "I was challenged to a battle\n"
	.string "downstairs.\p"
	.string "It's rough down there. You'd\n"
	.string "better be careful.$"
@ ---- v3-npc END ----
