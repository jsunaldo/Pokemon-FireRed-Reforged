EcruteakCity_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, EcruteakCity_OnTransition
	.byte 0

@ ---- v3-npc ambient NPCs (tools_hns/npc/specs) BEGIN ----
EcruteakCity_EventScript_Lass::
	msgbox EcruteakCity_Text_Lass, MSGBOX_NPC
	end

EcruteakCity_Text_Lass:
	.string "I'm going to practice at the DANCE\n"
	.string "THEATER. Care to join me?$"

EcruteakCity_EventScript_SageRight::
	msgbox EcruteakCity_Text_SageRight, MSGBOX_NPC
	end

EcruteakCity_Text_SageRight:
	.string "Ah, young one. The KIMONO GIRLS\n"
	.string "dance in the DANCE THEATER.\p"
	.string "Their grace is a sight worth\n"
	.string "seeing, even for a CHAMPION.$"
@ ---- v3-npc END ----
