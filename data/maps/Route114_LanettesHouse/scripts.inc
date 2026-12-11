Route114_LanettesHouse_MapScripts::
	.byte 0

Route114_LanettesHouse_EventScript_SignStub0::
	msgbox Route114_LanettesHouse_Text_SignStub0, MSGBOX_SIGN
	end

Route114_LanettesHouse_EventScript_PC::
	msgbox Route114_LanettesHouse_Text_EmailFromBill, MSGBOX_SIGN
	end

Route114_LanettesHouse_Text_EmailFromBill:
	.string "There's an e-mail from someone on\n"
	.string "the PC.\p"
	.string "“… … … … … … …\p"
	.string "“Your Storage System offers more\n"
	.string "convenience than mine.\p"
	.string "“It has a lot of user-friendly\n"
	.string "features that make it fun and\l"
	.string "useful, too.\p"
	.string "“It makes me proud that I played\n"
	.string "a part in its development.\p"
	.string "“Here's hoping that you'll continue\n"
	.string "research in Storage Systems.\p"
	.string "“From BILL\n"
	.string "… … … … … … … …”$"

Route114_LanettesHouse_Text_SignStub0:
	.string "It's LANETTE's research notes.\p"
	.string "Design BOXES to hold 30 POKéMON\n"
	.string "each.\p"
	.string "When a BOX is examined, it is\n"
	.string "automatically chosen to receive\l"
	.string "POKéMON.$"

@ ---- v3-npc ambient NPCs (tools_hns/npc/specs) BEGIN ----
@ emptysweep BEGIN

Route114_LanettesHouse_EventScript_Lanette::
	msgbox Route114_LanettesHouse_Text_Lanette, MSGBOX_NPC
	end

Route114_LanettesHouse_Text_Lanette:
	.string "LANETTE: Oh! {PLAYER}!\p"
	.string "I'm sorry everything is so\n"
	.string "cluttered. When I get engrossed in\l"
	.string "research, things end up this way.\p"
	.string "May I offer advice about my POKéMON\n"
	.string "Storage System?\p"
	.string "You should organize your BOXES so\n"
	.string "you can tell which POKéMON are in\l"
	.string "them.$"
@ emptysweep END
@ ---- v3-npc END ----
