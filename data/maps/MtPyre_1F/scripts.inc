MtPyre_1F_MapScripts::
	.byte 0

MtPyre_1F_EventScript_CleanseTagWoman::
	lock
	faceplayer
	goto_if_set FLAG_HNPC_MTPYRE_1F_CLEANSETAGWOMAN, MtPyre_1F_EventScript_CleanseTagWoman_Done
	msgbox MtPyre_1F_Text_CleanseTagWomanIntro, MSGBOX_DEFAULT
	checkitemspace ITEM_CLEANSE_TAG, 1
	goto_if_eq VAR_RESULT, FALSE, MtPyre_1F_EventScript_CleanseTagWoman_NoRoom
	giveitem ITEM_CLEANSE_TAG, 1
	setflag FLAG_HNPC_MTPYRE_1F_CLEANSETAGWOMAN
	release
	end

MtPyre_1F_EventScript_CleanseTagWoman_Done::
	msgbox MtPyre_1F_Text_CleanseTagWomanDone, MSGBOX_DEFAULT
	release
	end

MtPyre_1F_EventScript_CleanseTagWoman_NoRoom::
	msgbox MtPyre_1F_Text_CleanseTagWomanNoRoom, MSGBOX_DEFAULT
	release
	end

MtPyre_1F_EventScript_PokefanF::
	msgbox MtPyre_1F_Text_ComeToPayRespects, MSGBOX_NPC
	end

MtPyre_1F_EventScript_Man::
	msgbox MtPyre_1F_Text_RestingPlaceOfZigzagoon, MSGBOX_NPC
	end

MtPyre_1F_Text_ComeToPayRespects:
	.string "Did you come to pay your respect\n"
	.string "to the spirits of departed POKéMON?\p"
	.string "You must care for your POKéMON a\n"
	.string "lot.$"

MtPyre_1F_Text_RestingPlaceOfZigzagoon:
	.string "This is the final resting place of my\n"
	.string "ZIGZAGOON. I cherished it…$"

MtPyre_1F_Text_CleanseTagWomanIntro:
	.string "All sorts of beings wander the\n"
	.string "slopes of MT. PYRE...\p"
	.string "There is no telling what may happen.\n"
	.string "Take this. It's for your own good.$"

MtPyre_1F_Text_CleanseTagWomanDone:
	.string "Keep that charm close. MT. PYRE is\n"
	.string "full of spirits.$"

MtPyre_1F_Text_CleanseTagWomanNoRoom:
	.string "Oh, your BAG is full.\p"
	.string "Come back when you have room.$"
