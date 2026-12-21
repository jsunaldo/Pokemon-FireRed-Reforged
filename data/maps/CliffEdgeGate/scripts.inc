CliffEdgeGate_MapScripts::
	.byte 0

@ ---- v3-npc ambient NPCs (tools_hns/npc/specs) BEGIN ----
CliffEdgeGate_EventScript_Woman::
	msgbox CliffEdgeGate_Text_IntroOpen, MSGBOX_NPC
	end

CliffEdgeGate_Text_IntroOpen:
	.string "Did you know? There's a SAFARI ZONE\n"
	.string "just around the corner.\p"
	.string "It's really fun!\n"
	.string "You will see many different kinds of\l"
	.string "POKéMON, and it's all you can catch!\p"
	.string "There is no reason not to go, right?\n"
	.string "Just around the corner.$"
@ ---- v3-npc END ----

CliffEdgeGate_EventScript_CaveSign::
	msgbox CliffEdgeGate_Text_CaveSign, MSGBOX_SIGN
	end

CliffEdgeGate_Text_CaveSign:
	.string "Everything Is Thrilling!\n"
	.string "Explore to Find Wild POKéMON!\l"
	.string "Warden BAOBA's SAFARI ZONE\l"
	.string "Up and Running!$"
