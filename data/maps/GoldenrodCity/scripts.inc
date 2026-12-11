GoldenrodCity_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, GoldenrodCity_OnTransition
	.byte 0

@ v3 Johto move tutor (Crystal Legacy): needs 7 JOHTO badges and the COIN CASE (else hidden via FLAG_TEMP_5); 1000 coins a lesson.
@ Crystal's once-a-day limit is dropped (no clock); the coin price is the limiter.
GoldenrodCity_OnTransition::
	specialvar VAR_RESULT, JohtoBadgeCountSpecial
	goto_if_lt VAR_RESULT, 7, GoldenrodCity_EventScript_HideMoveTutor
	checkitem ITEM_COIN_CASE
	goto_if_eq VAR_RESULT, FALSE, GoldenrodCity_EventScript_HideMoveTutor
	end

GoldenrodCity_EventScript_HideMoveTutor::
	setflag FLAG_TEMP_5
	end

GoldenrodCity_EventScript_MoveTutor::
	lock
	faceplayer
	msgbox GoldenrodCity_Text_MoveTutorIntro, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, GoldenrodCity_EventScript_MoveTutorRefused
	checkcoins VAR_RESULT
	goto_if_lt VAR_RESULT, 1000, GoldenrodCity_EventScript_MoveTutorNoCoins
	message GoldenrodCity_Text_MoveTutorWhich
	waitmessage
	multichoice 0, 0, MULTICHOICE_JOHTO_TUTOR, FALSE
	switch VAR_RESULT
	case 0, GoldenrodCity_EventScript_MoveTutorFlamethrower
	case 1, GoldenrodCity_EventScript_MoveTutorThunderbolt
	case 2, GoldenrodCity_EventScript_MoveTutorIceBeam
	goto GoldenrodCity_EventScript_MoveTutorRefused
	end

GoldenrodCity_EventScript_MoveTutorFlamethrower::
	setvar VAR_0x8005, MOVETUTOR_FLAMETHROWER
	goto GoldenrodCity_EventScript_MoveTutorTeach
	end

GoldenrodCity_EventScript_MoveTutorThunderbolt::
	setvar VAR_0x8005, MOVETUTOR_THUNDERBOLT
	goto GoldenrodCity_EventScript_MoveTutorTeach
	end

GoldenrodCity_EventScript_MoveTutorIceBeam::
	setvar VAR_0x8005, MOVETUTOR_ICE_BEAM
	goto GoldenrodCity_EventScript_MoveTutorTeach
	end

GoldenrodCity_EventScript_MoveTutorTeach::
	call EventScript_ChooseMoveTutorMon
	goto_if_eq VAR_RESULT, FALSE, GoldenrodCity_EventScript_MoveTutorNoLesson
	removecoins 1000
	playse SE_SHOP
	msgbox GoldenrodCity_Text_MoveTutorTaught, MSGBOX_DEFAULT
	release
	end

GoldenrodCity_EventScript_MoveTutorNoLesson::
	msgbox GoldenrodCity_Text_MoveTutorNoLesson, MSGBOX_DEFAULT
	release
	end

GoldenrodCity_EventScript_MoveTutorRefused::
	msgbox GoldenrodCity_Text_MoveTutorRefused, MSGBOX_DEFAULT
	release
	end

GoldenrodCity_EventScript_MoveTutorNoCoins::
	msgbox GoldenrodCity_Text_MoveTutorNoCoins, MSGBOX_DEFAULT
	release
	end

GoldenrodCity_Text_MoveTutorIntro:
	.string "Wahahah! I teach amazing moves,\n"
	.string "1,000 coins a lesson.\p"
	.string "Care to learn one?$"

GoldenrodCity_Text_MoveTutorWhich:
	.string "Which move should I teach?$"

GoldenrodCity_Text_MoveTutorTaught:
	.string "That's a move worth every coin.\n"
	.string "Use it well, kid!$"

GoldenrodCity_Text_MoveTutorNoLesson:
	.string "No lesson, no charge.$"

GoldenrodCity_Text_MoveTutorRefused:
	.string "Aww… But they're amazing.$"

GoldenrodCity_Text_MoveTutorNoCoins:
	.string "…You don't have 1,000 coins\n"
	.string "on you.$"

GoldenrodCity_EventScript_NameRaterSign::
	msgbox GoldenrodCity_Text_NameRaterSign, MSGBOX_SIGN
	end

GoldenrodCity_Text_NameRaterSign:
	.string "NAME RATER\p"
	.string "Get Your POKéMON Nicknames Rated$"

@ ---- v3-npc ambient NPCs (tools_hns/npc/specs) BEGIN ----
GoldenrodCity_EventScript_Lass::
	msgbox GoldenrodCity_Text_Lass, MSGBOX_NPC
	end

GoldenrodCity_Text_Lass:
	.string "That man inside rates your\n"
	.string "POKéMON nicknames.\p"
	.string "He can even rename them.$"

GoldenrodCity_EventScript_Hiker::
	msgbox GoldenrodCity_Text_Hiker, MSGBOX_NPC
	end

GoldenrodCity_Text_Hiker:
	.string "I went into the GAME CORNER with\n"
	.string "50 COINS. That was hours ago!\p"
	.string "How long was I in there?!$"

GoldenrodCity_EventScript_Gramps::
	msgbox GoldenrodCity_Text_Gramps, MSGBOX_NPC
	end

GoldenrodCity_Text_Gramps:
	.string "Whew! This town is so big,\n"
	.string "I can't find anything at all.$"

GoldenrodCity_EventScript_Youngster::
	msgbox GoldenrodCity_Text_Youngster, MSGBOX_NPC
	end

GoldenrodCity_Text_Youngster:
	.string "I know there's a new BIKE SHOP,\n"
	.string "but I can't find it anywhere.$"

GoldenrodCity_EventScript_Youngster2::
	msgbox GoldenrodCity_Text_Youngster2, MSGBOX_NPC
	end

GoldenrodCity_Text_Youngster2:
	.string "E-he-he-he...\p"
	.string "I got in trouble for playing in\n"
	.string "the DEPT.STORE basement.$"

GoldenrodCity_EventScript_CooltrainerF::
	lock
	faceplayer
	goto_if_ge VAR_ROCKET_ARC, ROCKET_ARC_DISBANDED, GoldenrodCity_EventScript_CooltrainerF_Post
	msgbox GoldenrodCity_Text_CooltrainerF_Pre, MSGBOX_DEFAULT
	release
	end

GoldenrodCity_EventScript_CooltrainerF_Post::
	msgbox GoldenrodCity_Text_CooltrainerF, MSGBOX_DEFAULT
	release
	end

GoldenrodCity_Text_CooltrainerF:
	.string "I heard TEAM ROCKET really did\n"
	.string "disband.\p"
	.string "I can hardly believe it!$"

GoldenrodCity_Text_CooltrainerF_Pre:
	.string "GOLDENROD's RADIO TOWER has so\n"
	.string "many programs. I listen every day.$"

GoldenrodCity_EventScript_PokefanM::
	msgbox GoldenrodCity_Text_PokefanM, MSGBOX_NPC
	end

GoldenrodCity_Text_PokefanM:
	.string "They built the new RADIO TOWER\n"
	.string "to replace the old creaky one.$"

GoldenrodCity_EventScript_Woman::
	lock
	faceplayer
	goto_if_set FLAG_BADGE_JOHTO_PLAIN, GoldenrodCity_EventScript_Woman_Post
	msgbox GoldenrodCity_Text_Woman_Pre, MSGBOX_DEFAULT
	release
	end

GoldenrodCity_EventScript_Woman_Post::
	msgbox GoldenrodCity_Text_Woman, MSGBOX_DEFAULT
	release
	end

GoldenrodCity_Text_Woman:
	.string "I used to train in WHITNEY's GYM,\n"
	.string "but her crying gave me a headache.$"

GoldenrodCity_Text_Woman_Pre:
	.string "WHITNEY is the GYM LEADER here.\n"
	.string "They say her MILTANK is a handful.$"
@ ---- v3-npc END ----

GoldenrodCity_EventScript_SignRadio::
	lock
	msgbox GoldenrodCity_Text_RadioTowerSign, MSGBOX_SIGN
	closemessage
	release
	end

GoldenrodCity_Text_RadioTowerSign:
	.string "GOLDENROD CITY RADIO TOWER$"

GoldenrodCity_EventScript_SignGameCorner::
	lock
	msgbox GoldenrodCity_Text_GameCornerSign, MSGBOX_SIGN
	closemessage
	release
	end

GoldenrodCity_Text_GameCornerSign:
	.string "Your Playground!\p"
	.string "GOLDENROD CITY GAME CORNER$"

GoldenrodCity_EventScript_SignTrain::
	lock
	msgbox GoldenrodCity_Text_StationSign, MSGBOX_SIGN
	closemessage
	release
	end

GoldenrodCity_Text_StationSign:
	.string "GOLDENROD CITY STATION$"

GoldenrodCity_EventScript_SignUnderground::
	lock
	msgbox GoldenrodCity_Text_UndergroundSouthSign, MSGBOX_SIGN
	closemessage
	release
	end

GoldenrodCity_Text_UndergroundSouthSign:
	.string "UNDERGROUND ENTRANCE$"

GoldenrodCity_EventScript_SignBike::
	lock
	msgbox GoldenrodCity_Text_BikeShopSign, MSGBOX_SIGN
	closemessage
	release
	end

GoldenrodCity_Text_BikeShopSign:
	.string "The World is a Cycle Path!\n"
	.string "BIKE SHOP$"

GoldenrodCity_EventScript_SignGym::
	lock
	msgbox GoldenrodCity_Text_GymSign, MSGBOX_SIGN
	closemessage
	release
	end

GoldenrodCity_Text_GymSign:
	.string "GOLDENROD CITY POKéMON GYM\n"
	.string "LEADER: WHITNEY\p"
	.string "The Incredibly Pretty Girl!$"

GoldenrodCity_EventScript_SignFlower::
	lock
	msgbox GoldenrodCity_Text_FlowerShopSign, MSGBOX_SIGN
	closemessage
	release
	end

GoldenrodCity_Text_FlowerShopSign:
	.string "Blooming Beautiful FLOWER SHOP$"

GoldenrodCity_EventScript_SignDept::
	lock
	msgbox GoldenrodCity_Text_DeptStoreSign, MSGBOX_SIGN
	closemessage
	release
	end

GoldenrodCity_Text_DeptStoreSign:
	.string "Full Selection of POKéMON Goods!\p"
	.string "GOLDENROD CITY DEPT.STORE$"

GoldenrodCity_EventScript_CitySign::
	msgbox GoldenrodCity_Text_CitySign, MSGBOX_SIGN
	end

GoldenrodCity_Text_CitySign:
	.string "GOLDENROD CITY\p"
	.string "The Festive City\n"
	.string "of Opulent Charm$"
