DragonsDen_Shrine_MapScripts::
	.byte 0

@ v3: Clair's shrine test is replaced (she hands over the badge in her gym), but the Elder (the MASTER) still examines the
@ player with Crystal's five questions. Any wrong answer is asked again; passing earns his approval and the DRATINI
@ (with EXTREMESPEED only if every answer was right first time).
DragonsDen_Shrine_EventScript_Elder::
	lock
	faceplayer
	goto_if_set FLAG_DRAGON_SHRINE_GOT_DRATINI, DragonsDen_Shrine_EventScript_ElderAfter
	goto_if_set FLAG_DRAGON_SHRINE_QUIZ_PASSED, DragonsDen_Shrine_EventScript_ElderGiveDratini
	msgbox DragonsDen_Shrine_Text_ElderGreeting, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, DragonsDen_Shrine_EventScript_ElderComeAgain
	clearflag FLAG_DRAGON_SHRINE_QUIZ_WRONG
	goto DragonsDen_Shrine_EventScript_Question1
	end

DragonsDen_Shrine_EventScript_ElderComeAgain::
	msgbox DragonsDen_Shrine_Text_ElderComeAgain, MSGBOX_DEFAULT
	release
	end

DragonsDen_Shrine_EventScript_Question1::
	message DragonsDen_Shrine_Text_Question1
	waitmessage
	multichoice 18, 0, MULTICHOICE_DRAGON_Q1, TRUE
	goto_if_eq VAR_RESULT, 1, DragonsDen_Shrine_EventScript_WrongQ1
	msgbox DragonsDen_Shrine_Text_RightAnswer, MSGBOX_DEFAULT
	goto DragonsDen_Shrine_EventScript_Question2
	end

DragonsDen_Shrine_EventScript_WrongQ1::
	call DragonsDen_Shrine_EventScript_WrongAnswer
	goto DragonsDen_Shrine_EventScript_Question1
	end

DragonsDen_Shrine_EventScript_Question2::
	message DragonsDen_Shrine_Text_Question2
	waitmessage
	multichoice 18, 0, MULTICHOICE_DRAGON_Q2, TRUE
	goto_if_eq VAR_RESULT, 2, DragonsDen_Shrine_EventScript_WrongQ2
	msgbox DragonsDen_Shrine_Text_RightAnswer, MSGBOX_DEFAULT
	goto DragonsDen_Shrine_EventScript_Question3
	end

DragonsDen_Shrine_EventScript_WrongQ2::
	call DragonsDen_Shrine_EventScript_WrongAnswer
	goto DragonsDen_Shrine_EventScript_Question2
	end

DragonsDen_Shrine_EventScript_Question3::
	message DragonsDen_Shrine_Text_Question3
	waitmessage
	multichoice 16, 0, MULTICHOICE_DRAGON_Q3, TRUE
	goto_if_eq VAR_RESULT, 0, DragonsDen_Shrine_EventScript_WrongQ3
	msgbox DragonsDen_Shrine_Text_RightAnswer, MSGBOX_DEFAULT
	goto DragonsDen_Shrine_EventScript_Question4
	end

DragonsDen_Shrine_EventScript_WrongQ3::
	call DragonsDen_Shrine_EventScript_WrongAnswer
	goto DragonsDen_Shrine_EventScript_Question3
	end

DragonsDen_Shrine_EventScript_Question4::
	message DragonsDen_Shrine_Text_Question4
	waitmessage
	multichoice 18, 0, MULTICHOICE_DRAGON_Q4, TRUE
	goto_if_eq VAR_RESULT, 1, DragonsDen_Shrine_EventScript_WrongQ4
	msgbox DragonsDen_Shrine_Text_RightAnswer, MSGBOX_DEFAULT
	goto DragonsDen_Shrine_EventScript_Question5
	end

DragonsDen_Shrine_EventScript_WrongQ4::
	call DragonsDen_Shrine_EventScript_WrongAnswer
	goto DragonsDen_Shrine_EventScript_Question4
	end

DragonsDen_Shrine_EventScript_Question5::
	message DragonsDen_Shrine_Text_Question5
	waitmessage
	multichoice 18, 0, MULTICHOICE_DRAGON_Q5, TRUE
	goto_if_ne VAR_RESULT, 1, DragonsDen_Shrine_EventScript_WrongQ5
	goto DragonsDen_Shrine_EventScript_QuizPassed
	end

DragonsDen_Shrine_EventScript_WrongQ5::
	call DragonsDen_Shrine_EventScript_WrongAnswer
	goto DragonsDen_Shrine_EventScript_Question5
	end

DragonsDen_Shrine_EventScript_WrongAnswer::
	msgbox DragonsDen_Shrine_Text_WrongAnswer1, MSGBOX_DEFAULT
	msgbox DragonsDen_Shrine_Text_WrongAnswer2, MSGBOX_DEFAULT
	setflag FLAG_DRAGON_SHRINE_QUIZ_WRONG
	return

DragonsDen_Shrine_EventScript_QuizPassed::
	setflag FLAG_DRAGON_SHRINE_QUIZ_PASSED
	msgbox DragonsDen_Shrine_Text_PassedTest, MSGBOX_DEFAULT
	goto DragonsDen_Shrine_EventScript_ElderGiveDratini
	end

DragonsDen_Shrine_EventScript_ElderGiveDratini::
	msgbox DragonsDen_Shrine_Text_TakeThisDratini, MSGBOX_DEFAULT
	getpartysize
	goto_if_eq VAR_RESULT, PARTY_SIZE, DragonsDen_Shrine_EventScript_PartyFull
	givemon SPECIES_DRATINI, 15
	goto_if_ne VAR_RESULT, 0, DragonsDen_Shrine_EventScript_PartyFull
	goto_if_set FLAG_DRAGON_SHRINE_QUIZ_WRONG, DragonsDen_Shrine_EventScript_DratiniNoSpeed
	setmonmove 255, 3, MOVE_EXTREME_SPEED
DragonsDen_Shrine_EventScript_DratiniNoSpeed::
	setflag FLAG_DRAGON_SHRINE_GOT_DRATINI
	bufferspeciesname STR_VAR_1, SPECIES_DRATINI
	playfanfare MUS_LEVEL_UP
	message DragonsDen_Shrine_Text_ReceivedDratini
	waitmessage
	waitfanfare
	waitbuttonpress
	msgbox Text_GiveNicknameToThisMon, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, DragonsDen_Shrine_EventScript_DratiniDone
	call EventScript_GetGiftMonPartySlot
	call EventScript_ChangePokemonNickname
	goto DragonsDen_Shrine_EventScript_DratiniDone
	end

DragonsDen_Shrine_EventScript_DratiniDone::
	msgbox DragonsDen_Shrine_Text_SymbolicDragon, MSGBOX_DEFAULT
	release
	end

DragonsDen_Shrine_EventScript_PartyFull::
	msgbox DragonsDen_Shrine_Text_PartyFull, MSGBOX_DEFAULT
	release
	end

DragonsDen_Shrine_EventScript_ElderAfter::
	msgbox DragonsDen_Shrine_Text_SymbolicDragon, MSGBOX_DEFAULT
	release
	end

DragonsDen_Shrine_EventScript_Elder2::
	goto_if_set FLAG_DRAGON_SHRINE_QUIZ_PASSED, DragonsDen_Shrine_EventScript_Elder2Approved
	msgbox DragonsDen_Shrine_Text_Elder2Before, MSGBOX_NPC
	end

DragonsDen_Shrine_EventScript_Elder2Approved::
	msgbox DragonsDen_Shrine_Text_Elder2, MSGBOX_NPC
	end

DragonsDen_Shrine_EventScript_Elder3::
	msgbox DragonsDen_Shrine_Text_Elder3, MSGBOX_NPC
	end

DragonsDen_Shrine_Text_Elder2:
    .string "It's been quite some time since a\n"
    .string "trainer has gained our MASTER's\l"
    .string "rare approval.\p"
    .string "In fact, not since Master LANCE.$"

DragonsDen_Shrine_Text_Elder3:
    .string "You know young Master LANCE?\p"
    .string "He looks so much like our MASTER\n"
    .string "did in his youth.\p"
    .string "It's in their blood.$"

DragonsDen_Shrine_Text_Elder2Before:
    .string "Our MASTER seldom gives his approval\n"
    .string "to a trainer.\p"
    .string "Not since Master LANCE has one\n"
    .string "earned it.\p"
    .string "Speak with the MASTER and answer\n"
    .string "his questions well.$"

DragonsDen_Shrine_Text_ElderGreeting:
    .string "Hm… Good to see you here.\p"
    .string "No need to explain why you came.\p"
    .string "You have passed the trials of this\n"
    .string "cavern, but I must test you.\p"
    .string "Not to worry, you are to answer\n"
    .string "only a few questions.\p"
    .string "Ready?$"

DragonsDen_Shrine_Text_ElderComeAgain:
    .string "Come again, if you so desire.$"

DragonsDen_Shrine_Text_Question1:
    .string "What are POKéMON to you?$"

DragonsDen_Shrine_Text_Question2:
    .string "What helps you to win battles?$"

DragonsDen_Shrine_Text_Question3:
    .string "What kind of trainer do you wish\n"
    .string "to battle?$"

DragonsDen_Shrine_Text_Question4:
    .string "What is most important for raising\n"
    .string "POKéMON?$"

DragonsDen_Shrine_Text_Question5:
    .string "Strong POKéMON. Weak POKéMON.\p"
    .string "Which is more important?$"

DragonsDen_Shrine_Text_RightAnswer:
    .string "Oh, I understand…$"

DragonsDen_Shrine_Text_WrongAnswer1:
    .string "Hah? I didn't quite catch that…$"

DragonsDen_Shrine_Text_WrongAnswer2:
    .string "What was it you said?$"

DragonsDen_Shrine_Text_PassedTest:
    .string "Hm… I see…\p"
    .string "You care deeply for POKéMON.\p"
    .string "Very commendable.\p"
    .string "That conviction is what is\n"
    .string "important!\p"
    .string "{PLAYER}, don't lose that belief.\p"
    .string "It will see you through any battle\n"
    .string "that lies ahead.$"

DragonsDen_Shrine_Text_TakeThisDratini:
    .string "Your arrival is most fortunate.\p"
    .string "I have something for you.\p"
    .string "Take this DRATINI as proof that I\n"
    .string "have recognized your worth.$"

DragonsDen_Shrine_Text_ReceivedDratini:
    .string "{PLAYER} received {STR_VAR_1}!$"

DragonsDen_Shrine_Text_PartyFull:
    .string "Hm? Your POKéMON party is full.\p"
    .string "Make room, and return to me.$"

DragonsDen_Shrine_Text_SymbolicDragon:
    .string "Dragon POKéMON are symbolic of our\n"
    .string "clan.\p"
    .string "You have shown that you can be\n"
    .string "entrusted with one.$"
