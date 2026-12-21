AzaleaTown_KurtsHouse_MapScripts::
	.byte 0

@ The GS BALL event (data/scripts/johto_legends.inc) takes over his talk while it is active.
AzaleaTown_KurtsHouse_EventScript_Kurt::
	goto_if_questlog EventScript_ReleaseEnd
	lock
	faceplayer
	call Legends_Kurt_GSBall
	goto_if_eq VAR_RESULT, TRUE, AzaleaTown_KurtsHouse_EventScript_KurtDone
	goto_if_set FLAG_KURT_THANKED_WELL, AzaleaTown_KurtsHouse_EventScript_KurtOld
	goto_if_defeated TRAINER_ROCKET2_WELL_LEADER, AzaleaTown_KurtsHouse_EventScript_KurtWellCleared
AzaleaTown_KurtsHouse_EventScript_KurtOld::
	goto_if_set FLAG_KURT_TOLD_STORY, AzaleaTown_KurtsHouse_EventScript_KurtShopAgain
	goto_if_set FLAG_DEFEATED_ROCKETS_IN_WAREHOUSE, AzaleaTown_KurtsHouse_EventScript_KurtStoryLate
	msgbox AzaleaTown_KurtsHouse_Text_Kurt, MSGBOX_DEFAULT
AzaleaTown_KurtsHouse_EventScript_KurtStoryDone::
	setflag FLAG_KURT_TOLD_STORY
	message AzaleaTown_KurtsHouse_Text_KurtFirstShop
	goto AzaleaTown_KurtsHouse_EventScript_KurtShop
AzaleaTown_KurtsHouse_EventScript_KurtStoryLate::
	msgbox AzaleaTown_KurtsHouse_Text_KurtLate, MSGBOX_DEFAULT
	goto AzaleaTown_KurtsHouse_EventScript_KurtStoryDone

@ the fled Rockets were cleared out of the WELL: KURT thanks the player once (told-story players hear the short thanks, first-timers the whole story)
AzaleaTown_KurtsHouse_EventScript_KurtWellCleared::
	setflag FLAG_KURT_THANKED_WELL
	goto_if_set FLAG_KURT_TOLD_STORY, AzaleaTown_KurtsHouse_EventScript_KurtThanks
	msgbox AzaleaTown_KurtsHouse_Text_KurtClearedStory, MSGBOX_DEFAULT
	goto AzaleaTown_KurtsHouse_EventScript_KurtStoryDone

AzaleaTown_KurtsHouse_EventScript_KurtThanks::
	msgbox AzaleaTown_KurtsHouse_Text_KurtThanks, MSGBOX_DEFAULT
	message AzaleaTown_KurtsHouse_Text_KurtAgain
	goto AzaleaTown_KurtsHouse_EventScript_KurtShop

AzaleaTown_KurtsHouse_EventScript_KurtShopAgain::
	message AzaleaTown_KurtsHouse_Text_KurtAgain
AzaleaTown_KurtsHouse_EventScript_KurtShop::
	waitmessage
	pokemart AzaleaTown_KurtsHouse_BallShop
	msgbox AzaleaTown_KurtsHouse_Text_KurtBye, MSGBOX_DEFAULT
AzaleaTown_KurtsHouse_EventScript_KurtDone::
	release
	end

	.align 2
AzaleaTown_KurtsHouse_BallShop::
	.2byte ITEM_NET_BALL
	.2byte ITEM_DIVE_BALL
	.2byte ITEM_NEST_BALL
	.2byte ITEM_REPEAT_BALL
	.2byte ITEM_TIMER_BALL
	.2byte ITEM_LUXURY_BALL
	.2byte ITEM_NONE
	release
	end

AzaleaTown_KurtsHouse_EventScript_Girl::
	lock
	faceplayer
	goto_if_defeated TRAINER_ROCKET2_WELL_LEADER, AzaleaTown_KurtsHouse_EventScript_GirlCleared
	goto_if_set FLAG_DEFEATED_ROCKETS_IN_WAREHOUSE, AzaleaTown_KurtsHouse_EventScript_GirlLate
	msgbox AzaleaTown_KurtsHouse_Text_Girl, MSGBOX_DEFAULT
	release
	end

AzaleaTown_KurtsHouse_EventScript_GirlCleared::
	msgbox AzaleaTown_KurtsHouse_Text_GirlCleared, MSGBOX_DEFAULT
	release
	end

AzaleaTown_KurtsHouse_EventScript_GirlLate::
	msgbox AzaleaTown_KurtsHouse_Text_GirlLate, MSGBOX_DEFAULT
	release
	end

AzaleaTown_KurtsHouse_Text_KurtThanks:
	.string "KURT: Ah, it's you. I heard the\n"
	.string "SLOWPOKE WELL is empty at last.\p"
	.string "Not a ROCKET left down there, and\n"
	.string "the SLOWPOKE are napping again.\p"
	.string "That was your doing. You have\n"
	.string "my thanks.$"

AzaleaTown_KurtsHouse_Text_KurtClearedStory:
	.string "KURT: Hm? A customer? Business\n"
	.string "has been slow lately.\p"
	.string "TEAM ROCKET stormed into the\n"
	.string "SLOWPOKE WELL and started cutting\l"
	.string "off SLOWPOKE tails.\p"
	.string "A young trainer named GOLD drove\n"
	.string "them out. A few crept back down,\l"
	.string "but now they are gone for good.\p"
	.string "The WELL is quiet. You have my\n"
	.string "thanks. I still owe GOLD a BALL.$"

AzaleaTown_KurtsHouse_Text_KurtLate:
	.string "KURT: Hm? A customer? Business\n"
	.string "has been slow lately.\p"
	.string "TEAM ROCKET stormed into the\n"
	.string "SLOWPOKE WELL and started cutting\l"
	.string "off SLOWPOKE tails.\p"
	.string "A young trainer named GOLD drove\n"
	.string "them out, but I hear a few have\l"
	.string "crept back down there.\p"
	.string "The WELL is not safe yet. Good lad,\n"
	.string "that GOLD. I still owe him a BALL.$"

AzaleaTown_KurtsHouse_Text_Kurt:
	.string "KURT: Hm? A customer? Business\n"
	.string "has been slow lately.\p"
	.string "I lost days of work. TEAM ROCKET\n"
	.string "stormed into the SLOWPOKE WELL and\l"
	.string "started cutting off SLOWPOKE tails.\p"
	.string "It was not that long ago. They had\n"
	.string "only just broken up, and there they\l"
	.string "were again!\p"
	.string "A young trainer named GOLD went\n"
	.string "down there and drove every one of\l"
	.string "them out. The WELL is quiet again.\p"
	.string "Good lad. I still owe him a BALL.$"

AzaleaTown_KurtsHouse_Text_KurtFirstShop:
	.string "Now then. I make special BALLs by\n"
	.string "hand. Have a look.$"

AzaleaTown_KurtsHouse_Text_KurtAgain:
	.string "KURT: Back for more BALLs?\n"
	.string "Have a look.$"

AzaleaTown_KurtsHouse_Text_KurtBye:
	.string "KURT: Use them well.$"

AzaleaTown_KurtsHouse_Text_GirlCleared:
	.string "The ROCKETs are all gone from the\n"
	.string "WELL now. Grandpa is smiling again!\p"
	.string "The SLOWPOKE are safe. Thank you!$"

AzaleaTown_KurtsHouse_Text_GirlLate:
	.string "Grandpa has been grumpy since the\n"
	.string "ROCKETs came to town.\p"
	.string "GOLD chased them away once, but I\n"
	.string "hear some are hiding in the WELL\l"
	.string "again. Poor SLOWPOKE!$"

AzaleaTown_KurtsHouse_Text_Girl:
	.string "Grandpa has been grumpy since the\n"
	.string "ROCKETs came to town.\p"
	.string "But GOLD chased them away and the\n"
	.string "SLOWPOKE are safe again!$"

AzaleaTown_KurtsHouse_EventScript_Radio::
	msgbox AzaleaTown_KurtsHouse_Text_Radio, MSGBOX_SIGN
	end

AzaleaTown_KurtsHouse_Text_Radio:
	.string "It's KURT's old radio.\n"
	.string "It's playing a quiet tune.$"

AzaleaTown_KurtsHouse_EventScript_CelebiStatue::
	msgbox AzaleaTown_KurtsHouse_Text_CelebiStatue, MSGBOX_SIGN
	end

AzaleaTown_KurtsHouse_Text_CelebiStatue:
	.string "It's a statue of the forest's\n"
	.string "protector.$"

AzaleaTown_KurtsHouse_EventScript_OakPhoto::
	msgbox AzaleaTown_KurtsHouse_Text_OakPhoto, MSGBOX_SIGN
	end

AzaleaTown_KurtsHouse_Text_OakPhoto:
	.string "…A young PROF. OAK?$"
