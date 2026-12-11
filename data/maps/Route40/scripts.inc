Route40_MapScripts::
	.byte 0

Route40_EventScript_Elaine::
	trainerbattle_single TRAINER_JR_ELAINE, Route40_Text_SwimmerfElaineSeen, Route40_Text_SwimmerfElaineBeaten
	msgbox Route40_Text_SwimmerfElaineAfter, MSGBOX_AUTOCLOSE
	end

Route40_EventScript_Simon::
	trainerbattle_single TRAINER_JR_SIMON, Route40_Text_SwimmermSimonSeen, Route40_Text_SwimmermSimonBeaten
	msgbox Route40_Text_SwimmermSimonAfter, MSGBOX_AUTOCLOSE
	end

Route40_EventScript_Paula::
	trainerbattle_single TRAINER_JR_PAULA, Route40_Text_SwimmerfPaulaSeen, Route40_Text_SwimmerfPaulaBeaten
	msgbox Route40_Text_SwimmerfPaulaAfter, MSGBOX_AUTOCLOSE
	end

Route40_EventScript_Randall::
	trainerbattle_single TRAINER_JR_RANDALL, Route40_Text_SwimmermRandallSeen, Route40_Text_SwimmermRandallBeaten
	msgbox Route40_Text_SwimmermRandallAfter, MSGBOX_AUTOCLOSE
	end

Route40_Text_SwimmerfElaineSeen:
	.string "Are you going to CIANWOOD?\p"
	.string "How about a quick battle\n"
	.string "first?$"

Route40_Text_SwimmerfElaineBeaten:
	.string "I lost that one!$"

Route40_Text_SwimmerfElaineAfter:
	.string "I'd say I'm a better swimmer\n"
	.string "than you. Yeah!$"

Route40_Text_SwimmermSimonSeen:
	.string "You have to warm up before\n"
	.string "going into the water.\p"
	.string "That's basic.$"

Route40_Text_SwimmermSimonBeaten:
	.string "OK! Uncle! I give!$"

Route40_Text_SwimmermSimonAfter:
	.string "CIANWOOD CITY is a good\n"
	.string "distance away from here.$"

Route40_Text_SwimmerfPaulaSeen:
	.string "No inner tube for me.\p"
	.string "I'm hanging on to a sea\n"
	.string "POKéMON!$"

Route40_Text_SwimmerfPaulaBeaten:
	.string "Ooh, I'm feeling dizzy!$"

Route40_Text_SwimmerfPaulaAfter:
	.string "While I float like this,\n"
	.string "the waves carry me along.$"

Route40_Text_SwimmermRandallSeen:
	.string "Hey, you're young and fit!\p"
	.string "Don't ride your POKéMON!\n"
	.string "Swim!$"

Route40_Text_SwimmermRandallBeaten:
	.string "Uh-oh. I lost...$"

Route40_Text_SwimmermRandallAfter:
	.string "Swimming exercises your\n"
	.string "entire body. It's healthy.$"

@ ---- v3-npc ambient NPCs (tools_hns/npc/specs) BEGIN ----
Route40_EventScript_Youngster::
	msgbox Route40_Text_Youngster, MSGBOX_NPC
	end

Route40_Text_Youngster:
	.string "Have you gone to the TRAINER\n"
	.string "HILL?\p"
	.string "I think a lot of tough trainers\n"
	.string "have gathered there already.\p"
	.string "But since you're KANTO's CHAMPION\n"
	.string "you shouldn't do badly at all.$"

Route40_EventScript_Woman1::
	msgbox Route40_Text_Woman1, MSGBOX_NPC
	end

Route40_Text_Woman1:
	.string "Although you can't see it from here,\n"
	.string "CIANWOOD is across the sea.$"
@ ---- v3-npc END ----

Route40_EventScript_Sign::
	msgbox Route40_Text_Sign, MSGBOX_SIGN
	end

Route40_Text_Sign:
	.string "ROUTE 40\p"
	.string "CIANWOOD CITY -\n"
	.string "OLIVINE CITY$"
