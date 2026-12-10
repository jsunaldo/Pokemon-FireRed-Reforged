GoldenrodCity_House3_MapScripts::
	.byte 0

@ ---- v3-npc ambient NPCs (tools_hns/npc/specs) BEGIN ----
GoldenrodCity_House3_EventScript_PokefanM::
	msgbox GoldenrodCity_House3_Text_PokefanM, MSGBOX_NPC
	end

GoldenrodCity_House3_Text_PokefanM:
	.string "I keep losing in battles, and my\n"
	.string "POKéMON end up fainting.\p"
	.string "Maybe that's why my POKéMON don't\n"
	.string "like me much...$"

GoldenrodCity_House3_EventScript_Twin::
	msgbox GoldenrodCity_House3_Text_Twin, MSGBOX_NPC
	end

GoldenrodCity_House3_Text_Twin:
	.string "When I use an item on my POKéMON,\n"
	.string "it acts really glad!$"

@ pcnpc BEGIN

GoldenrodCity_House3_EventScript_Teacher::
	lock
	faceplayer
	msgbox GoldenrodCity_House3_Text_Teacher_Intro, MSGBOX_DEFAULT
	specialvar VAR_RESULT, GetLeadMonFriendship
	switch VAR_RESULT
	case 0, GoldenrodCity_House3_EventScript_Teacher_L0
	case 1, GoldenrodCity_House3_EventScript_Teacher_L1
	case 2, GoldenrodCity_House3_EventScript_Teacher_L2
	case 3, GoldenrodCity_House3_EventScript_Teacher_L3
	case 4, GoldenrodCity_House3_EventScript_Teacher_L4
	case 5, GoldenrodCity_House3_EventScript_Teacher_L5
	case 6, GoldenrodCity_House3_EventScript_Teacher_L6
	end

GoldenrodCity_House3_EventScript_Teacher_L0:
	msgbox GoldenrodCity_House3_Text_Teacher_L0, MSGBOX_DEFAULT
	release
	end

GoldenrodCity_House3_EventScript_Teacher_L1:
	msgbox GoldenrodCity_House3_Text_Teacher_L1, MSGBOX_DEFAULT
	release
	end

GoldenrodCity_House3_EventScript_Teacher_L2:
	msgbox GoldenrodCity_House3_Text_Teacher_L2, MSGBOX_DEFAULT
	release
	end

GoldenrodCity_House3_EventScript_Teacher_L3:
	msgbox GoldenrodCity_House3_Text_Teacher_L3, MSGBOX_DEFAULT
	release
	end

GoldenrodCity_House3_EventScript_Teacher_L4:
	msgbox GoldenrodCity_House3_Text_Teacher_L4, MSGBOX_DEFAULT
	release
	end

GoldenrodCity_House3_EventScript_Teacher_L5:
	msgbox GoldenrodCity_House3_Text_Teacher_L5, MSGBOX_DEFAULT
	release
	end

GoldenrodCity_House3_EventScript_Teacher_L6:
	msgbox GoldenrodCity_House3_Text_Teacher_L6, MSGBOX_DEFAULT
	release
	end

GoldenrodCity_House3_Text_Teacher_Intro:
	.string "It's quite cute. If you treat your\n"
	.string "POKéMON nicely, they will love you\l"
	.string "in return.\p"
	.string "Oh? Let me see your lead POKéMON.$"

GoldenrodCity_House3_Text_Teacher_L0:
	.string "It doesn't seem to like you at all.\n"
	.string "It looks mean.$"

GoldenrodCity_House3_Text_Teacher_L1:
	.string "You should treat it better. It's not\n"
	.string "used to you.$"

GoldenrodCity_House3_Text_Teacher_L2:
	.string "It's friendly toward you.$"

GoldenrodCity_House3_Text_Teacher_L3:
	.string "It looks sort of happy.$"

GoldenrodCity_House3_Text_Teacher_L4:
	.string "I get the feeling that it really\n"
	.string "trusts you.$"

GoldenrodCity_House3_Text_Teacher_L5:
	.string "It looks really happy!$"

GoldenrodCity_House3_Text_Teacher_L6:
	.string "It looks really happy! It must love\n"
	.string "you a lot.$"
@ pcnpc END
@ ---- v3-npc END ----

