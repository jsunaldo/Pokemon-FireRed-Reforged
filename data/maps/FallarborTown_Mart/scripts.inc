FallarborTown_Mart_MapScripts::
	.byte 0

FallarborTown_Mart_EventScript_Clerk0::
	goto_if_questlog EventScript_ReleaseEnd
	lock
	faceplayer
	message Text_MayIHelpYou
	waitmessage
	pokemart FallarborTown_Mart_Mart_Items0
	msgbox Text_PleaseComeAgain
	release
	end

	.align 2
FallarborTown_Mart_Mart_Items0::
	.2byte ITEM_GREAT_BALL
	.2byte ITEM_SUPER_POTION
	.2byte ITEM_ETHER
	.2byte ITEM_FULL_HEAL
	.2byte ITEM_ESCAPE_ROPE
	.2byte ITEM_SUPER_REPEL
	.2byte ITEM_REVIVE
	.2byte ITEM_DRAGON_FANG
	.2byte ITEM_NONE
	release
	end

FallarborTown_Mart_EventScript_Woman::
	msgbox FallarborTown_Mart_Text_DecidingSkittyEvolve, MSGBOX_NPC
	end

FallarborTown_Mart_EventScript_PokefanM::
	msgbox FallarborTown_Mart_Text_SellNuggetIFound, MSGBOX_NPC
	end

FallarborTown_Mart_Text_DecidingSkittyEvolve:
	.string "I'm having a hard time deciding if\n"
	.string "I should make my SKITTY evolve or\l"
	.string "not.\p"
	.string "I only have to use this MOON STONE,\n"
	.string "but it's so hard to decide…\p"
	.string "If I make it evolve, it will become\n"
	.string "much stronger.\p"
	.string "But it will look so different, too.$"

FallarborTown_Mart_Text_SellNuggetIFound:
	.string "This NUGGET I found here… I\n"
	.string "suppose I'll have to sell it,\l"
	.string "seeing as how it has no other use.$"

FallarborTown_Mart_Text_NpcStub4:
	.string "I came to FALLARBOR to learn from\n"
	.string "the old trainers.\p"
	.string "A move only sticks after a hundred\n"
	.string "tries.$"

FallarborTown_Mart_EventScript_MetronomeTutor::
	lock
	faceplayer
	goto_if_set FLAG_SYS_GAME_CLEAR, FallarborTown_Mart_EventScript_MetronomeUnlimited
	goto_if_set FLAG_HR2_TUTOR_METRONOME, FallarborTown_Mart_EventScript_MetronomeTaught
	msgbox MoveTutor_Text_MetronomeTeach, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, FallarborTown_Mart_EventScript_MetronomeDeclined
	call EventScript_CanOnlyBeLearnedOnce
	goto_if_eq VAR_RESULT, NO, FallarborTown_Mart_EventScript_MetronomeDeclined
	goto FallarborTown_Mart_EventScript_MetronomeChoose
	end

FallarborTown_Mart_EventScript_MetronomeUnlimited::
	msgbox MoveTutor_Text_MetronomeTeach, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, FallarborTown_Mart_EventScript_MetronomeDeclined
	goto FallarborTown_Mart_EventScript_MetronomeChoose
	end

FallarborTown_Mart_EventScript_MetronomeChoose::
	msgbox MoveTutor_Text_MetronomeWhichMon, MSGBOX_DEFAULT
	setvar VAR_0x8005, MOVETUTOR_METRONOME
	call EventScript_ChooseMoveTutorMon
	goto_if_eq VAR_RESULT, FALSE, FallarborTown_Mart_EventScript_MetronomeDeclined
	setflag FLAG_HR2_TUTOR_METRONOME
	goto FallarborTown_Mart_EventScript_MetronomeTaught
	end

FallarborTown_Mart_EventScript_MetronomeDeclined::
	msgbox MoveTutor_Text_MetronomeDeclined, MSGBOX_DEFAULT
	release
	end

FallarborTown_Mart_EventScript_MetronomeTaught::
	msgbox MoveTutor_Text_MetronomeTaught, MSGBOX_DEFAULT
	release
	end

MoveTutor_Text_MetronomeTeach:
	.string "I want all sorts of things!\n"
	.string "But I used up my allowance…\p"
	.string "Wouldn't it be nice if there were\n"
	.string "a spell that made money appear when\l"
	.string "you waggle a finger?\p"
	.string "If you want, I can teach your POKéMON\n"
	.string "the move METRONOME.\p"
	.string "Money won't appear, but your POKéMON\n"
	.string "will waggle a finger. Yes?$"

MoveTutor_Text_MetronomeDeclined:
	.string "Okay. I'll be here if you change\n"
	.string "your mind.$"

MoveTutor_Text_MetronomeWhichMon:
	.string "Okay! I'll teach it!\n"
	.string "Which POKéMON should I teach?$"

MoveTutor_Text_MetronomeTaught:
	.string "When a POKéMON waggles its finger\n"
	.string "like a METRONOME, all sorts of nice\l"
	.string "things happen.\p"
	.string "Wouldn't it be nice if we could\n"
	.string "use it, too?$"
