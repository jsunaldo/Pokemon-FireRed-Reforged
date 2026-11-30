Route113_GlassWorkshop_MapScripts::
	.byte 0

Route113_GlassWorkshop_EventScript_GlassWorker::
	msgbox Hoenn_Text_NpcStub, MSGBOX_NPC
	end

Route113_GlassWorkshop_EventScript_NinjaBoy::
	msgbox Route113_GlassWorkshop_Text_FunToBlowGlassFlute, MSGBOX_NPC
	end

Route113_GlassWorkshop_Text_FunToBlowGlassFlute:
	.string "It's fun to blow a glass flute while\n"
	.string "my boss is talking.\p"
	.string "Huff-huff! Puff-puff!$"
