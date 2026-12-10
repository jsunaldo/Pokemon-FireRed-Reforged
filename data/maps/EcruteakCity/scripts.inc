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

EcruteakCity_EventScript_GymSign::
	lock
	msgbox EcruteakCity_Text_GymSign, MSGBOX_SIGN
	closemessage
	release
	end

EcruteakCity_Text_GymSign:
	.string "ECRUTEAK CITY POKéMON GYM\n"
	.string "LEADER: MORTY\p"
	.string "The Mystic Seer of the Future$"

EcruteakCity_EventScript_TheaterSign::
	lock
	msgbox EcruteakCity_Text_DanceTheaterSign, MSGBOX_SIGN
	closemessage
	release
	end	

EcruteakCity_Text_DanceTheaterSign:
	.string "ECRUTEAK DANCE THEATER$"

EcruteakCity_EventScript_OfficeSign::
	lock
	msgbox EcruteakCity_Text_OfficeSign, MSGBOX_SIGN
	closemessage
	release
	end	

EcruteakCity_Text_OfficeSign:
	.string "Barrier Station to TIN TOWER\p"
	.string "No Trespassing by the Unworthy.$"

EcruteakCity_EventScript_BurnedSign::
	lock
	msgbox EcruteakCity_Text_BurnedTowerSign, MSGBOX_SIGN
	closemessage
	release
	end	

EcruteakCity_Text_BurnedTowerSign:
	.string "BURNED TOWER\p"
	.string "It was destroyed by a mysterious\n"
	.string "fire.\p"
	.string "Please stay away, as it is unsafe.$"

EcruteakCity_EventScript_CitySign::
	lock
	msgbox EcruteakCity_Text_Sign, MSGBOX_SIGN
	closemessage
	release
	end	

EcruteakCity_Text_Sign:
	.string "ECRUTEAK CITY\n"
	.string "A Historical City\p"
	.string "Where the Past Meets the Present$"
