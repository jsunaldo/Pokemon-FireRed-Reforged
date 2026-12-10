VioletCity_House2_MapScripts::
	.byte 0

@ ---- v3-npc ambient NPCs (tools_hns/npc/specs) BEGIN ----
VioletCity_House2_EventScript_Teacher::
	msgbox VioletCity_House2_Text_Teacher, MSGBOX_NPC
	end

VioletCity_House2_Text_Teacher:
	.string "She uses the names of her\n"
	.string "favorite things to eat.\p"
	.string "For the nicknames she gives to\n"
	.string "her POKéMON, I mean.$"

VioletCity_House2_EventScript_Lass::
	msgbox VioletCity_House2_Text_Lass, MSGBOX_NPC
	end

VioletCity_House2_Text_Lass:
	.string "I call my PIDGEY STRAWBERRY!$"

@ pcnpc BEGIN

VioletCity_House2_EventScript_Pidgey::
	lock
	faceplayer
	waitse
	playmoncry SPECIES_PIDGEY, CRY_MODE_NORMAL
	msgbox VioletCity_House2_Text_Pidgey, MSGBOX_DEFAULT
	waitmoncry
	release
	end

VioletCity_House2_Text_Pidgey:
	.string "STRAWBERRY: Pijji!$"
@ pcnpc END
@ ---- v3-npc END ----

