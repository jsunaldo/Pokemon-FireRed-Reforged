Route32_MapScripts::
	.byte 0

Route32_EventScript_YoungsterAlbert::
	trainerbattle_single TRAINER_JR_ALBERT, Route32_Text_YoungsterAlbert_Seen, Route32_Text_YoungsterAlbert_Beaten
	msgbox Route32_Text_YoungsterAlbert_After, MSGBOX_AUTOCLOSE
	end

Route32_EventScript_PicnickerLiz::
	trainerbattle_single TRAINER_JR_LIZ, Route32_Text_PicnickerLiz1_Seen, Route32_Text_PicnickerLiz1_Beaten
	msgbox Route32_Text_PicnickerLiz1_After, MSGBOX_AUTOCLOSE
	end

Route32_EventScript_CamperRoland::
	trainerbattle_single TRAINER_JR_ROLAND, Route32_Text_CamperRoland_Seen, Route32_Text_CamperRoland_Beaten
	msgbox Route32_Text_CamperRoland_After, MSGBOX_AUTOCLOSE
	end

Route32_EventScript_FisherRalph::
	trainerbattle_single TRAINER_JR_RALPH, Route32_Text_FisherRalph1_Seen, Route32_Text_FisherRalph1_Beaten
	msgbox Route32_Text_FisherRalph1_After, MSGBOX_AUTOCLOSE
	end

Route32_EventScript_FisherHenry::
	trainerbattle_single TRAINER_JR_HENRY, Route32_Text_FisherHenry_Seen, Route32_Text_FisherHenry_Beaten
	msgbox Route32_Text_FisherHenry_After, MSGBOX_AUTOCLOSE
	end

Route32_EventScript_FisherJustin::
	trainerbattle_single TRAINER_JR_JUSTIN, Route32_Text_FisherJustin_Seen, Route32_Text_FisherJustin_Beaten
	msgbox Route32_Text_FisherJustin_After, MSGBOX_AUTOCLOSE
	end

Route32_EventScript_YoungsterGordon::
	trainerbattle_single TRAINER_JR_GORDON, Route32_Text_YoungsterGordon_Seen, Route32_Text_YoungsterGordon_Beaten
	msgbox Route32_Text_YoungsterGordon_After, MSGBOX_AUTOCLOSE
	end

Route32_EventScript_BirdkeeperPeter::
	trainerbattle_single TRAINER_JR_PETER, Route32_Text_BirdKeeperPeter_Seen, Route32_Text_BirdKeeperPeter_Beaten
	msgbox Route32_Text_BirdKeeperPeter_After, MSGBOX_AUTOCLOSE
	end

Route32_Text_YoungsterAlbert_Seen:
	.string "I haven't seen you around before.\n"
	.string "So you think you are pretty tough?$"

Route32_Text_YoungsterAlbert_Beaten:
	.string "You're strong!$"

Route32_Text_YoungsterAlbert_After:
	.string "I'm going to try to be the\n"
	.string "best with my favorites.\p"
	.string "I'm not using the same tough\n"
	.string "POKéMON as everyone else.$"

Route32_Text_PicnickerLiz1_Seen:
	.string "Uh-huh. Yeah, and you know...\p"
	.string "Pardon? Battle? I'm on the phone.\n"
	.string "Oh, all right. But make it fast.$"

Route32_Text_PicnickerLiz1_Beaten:
	.string "Oh! I've got to relieve\n"
	.string "my anger!$"

Route32_Text_PicnickerLiz1_After:
	.string "I was having a nice chat too.$"

Route32_Text_CamperRoland_Seen:
	.string "That glance... It's intriguing.$"

Route32_Text_CamperRoland_Beaten:
	.string "Hmmm. This is disappointing.$"

Route32_Text_CamperRoland_After:
	.string "If you don't want to battle,\n"
	.string "just avoid eye contact.$"

Route32_Text_FisherRalph1_Seen:
	.string "I'm really good at both\n"
	.string "fishing and POKéMON.\p"
	.string "I'm not about to lose to any kid!$"

Route32_Text_FisherRalph1_Beaten:
	.string "Tch! I tried to rush\n"
	.string "things...$"

Route32_Text_FisherRalph1_After:
	.string "Fishing is a lifelong\n"
	.string "passion.\p"
	.string "POKéMON are lifelong friends!$"

Route32_Text_FisherHenry_Seen:
	.string "My POKéMON? Freshly caught!$"

Route32_Text_FisherHenry_Beaten:
	.string "SPLASH?$"

Route32_Text_FisherHenry_After:
	.string "Freshly caught POKéMON are\n"
	.string "no match for properly raised ones.$"

Route32_Text_FisherJustin_Seen:
	.string "Whoa!\p"
	.string "You made me lose that fish!$"

Route32_Text_FisherJustin_Beaten:
	.string "Sploosh!$"

Route32_Text_FisherJustin_After:
	.string "Calm, collected... The essence of\n"
	.string "fishing and POKéMON is the same.$"

Route32_Text_YoungsterGordon_Seen:
	.string "I found some good POKéMON\n"
	.string "in the grass!\p"
	.string "I think they'll do it for me!$"

Route32_Text_YoungsterGordon_Beaten:
	.string "Darn. I thought I could win.$"

Route32_Text_YoungsterGordon_After:
	.string "The grass is full of\n"
	.string "clingy things.$"

Route32_Text_BirdKeeperPeter_Seen:
	.string "That BADGE! It's from VIOLET CITY!\n"
	.string "You beat FALKNER?$"

Route32_Text_BirdKeeperPeter_Beaten:
	.string "I know what my weaknesses are.$"

Route32_Text_BirdKeeperPeter_After:
	.string "I should train again at the\n"
	.string "GYM in VIOLET CITY.$"

@ ---- v3-npc ambient NPCs (tools_hns/npc/specs) BEGIN ----
Route32_EventScript_BaldingMan::
	msgbox Route32_Text_BaldingMan, MSGBOX_NPC
	end

Route32_Text_BaldingMan:
	.string "Your experiences in VIOLET CITY\n"
	.string "should be useful for your journey.$"

Route32_EventScript_Roar::
	lock
	faceplayer
	goto_if_set FLAG_JNPC_ROUTE32_ROAR, Route32_EventScript_Roar_Done
	msgbox Route32_Text_Roar_Intro, MSGBOX_DEFAULT
	checkitemspace ITEM_TM05_ROAR, 1
	goto_if_eq VAR_RESULT, FALSE, Route32_EventScript_Roar_NoRoom
	giveitem ITEM_TM05_ROAR, 1
	setflag FLAG_JNPC_ROUTE32_ROAR
	release
	end

Route32_EventScript_Roar_NoRoom:
	msgbox Route32_Text_Roar_NoRoomText, MSGBOX_DEFAULT
	release
	end

Route32_EventScript_Roar_Done:
	msgbox Route32_Text_Roar_After, MSGBOX_DEFAULT
	release
	end

Route32_Text_Roar_Intro:
	.string "WROOOOAR! PEOPLE RUN WHEN I\n"
	.string "ROAR! BUT YOU CAME LOOKING!\p"
	.string "THAT PLEASES ME! THEN TAKE THIS!$"

Route32_Text_Roar_NoRoomText:
	.string "Oh, your BAG is full.\p"
	.string "Come back when you've made\n"
	.string "room and I'll give it to you.$"

Route32_Text_Roar_After:
	.string "WROOOOAR! IT'S ROAR!\p"
	.string "EVEN POKéMON RUN FROM A GOOD\n"
	.string "ROAR!$"

Route32_EventScript_SlowpokeTail::
	msgbox Route32_Text_SlowpokeTail, MSGBOX_NPC
	end

Route32_Text_SlowpokeTail:
	.string "How would you like this tasty,\n"
	.string "nutritious SLOWPOKETAIL?\p"
	.string "For you right now, just\n"
	.string "¥1,000,000!\p"
	.string "No? Tch! I thought trainers\n"
	.string "these days were loaded.$"
@ ---- v3-npc END ----

Route32_EventScript_Sign1::
	lock
	msgbox Route32_Text_Sign1, MSGBOX_SIGN
	closemessage
	release
	end

Route32_Text_Sign1:
	.string "ROUTE 32\p"
	.string "VIOLET CITY - AZALEA TOWN$"

Route32_EventScript_Sign2::
	lock
	msgbox Route32_Text_Sign2, MSGBOX_SIGN
	closemessage
	release
	end

Route32_Text_Sign2:
	.string "RUINS OF ALPH\n"
	.string "EAST ENTRANCE$"

Route32_EventScript_Sign3::
	lock
	msgbox Route32_Text_Sign3, MSGBOX_SIGN
	closemessage
	release
	end

Route32_Text_Sign3:
	.string "UNION CAVE\n"
	.string "AHEAD$"
