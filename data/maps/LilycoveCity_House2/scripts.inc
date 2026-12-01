LilycoveCity_House2_MapScripts::
	.byte 0

LilycoveCity_House2_EventScript_FatMan::
	lock
	faceplayer
	goto_if_set FLAG_HNPC_LILYCOVECITY_HOUSE2_FATMAN, LilycoveCity_House2_EventScript_FatMan_Done
	msgbox LilycoveCity_House2_Text_FatManIntro, MSGBOX_DEFAULT
	checkitemspace ITEM_TM44_REST, 1
	goto_if_eq VAR_RESULT, FALSE, LilycoveCity_House2_EventScript_FatMan_NoRoom
	giveitem ITEM_TM44_REST, 1
	setflag FLAG_HNPC_LILYCOVECITY_HOUSE2_FATMAN
	release
	end

LilycoveCity_House2_EventScript_FatMan_Done::
	msgbox LilycoveCity_House2_Text_FatManDone, MSGBOX_DEFAULT
	release
	end

LilycoveCity_House2_EventScript_FatMan_NoRoom::
	msgbox LilycoveCity_House2_Text_FatManNoRoom, MSGBOX_DEFAULT
	release
	end

LilycoveCity_House2_Text_FatManIntro:
	.string "Huh? What? What's that?\p"
	.string "I'm not near awake yet...\n"
	.string "You can have this...$"

LilycoveCity_House2_Text_FatManDone:
	.string "Yawn...\p"
	.string "Sleep is essential for good\n"
	.string "health... Sleep and regain health...$"

LilycoveCity_House2_Text_FatManNoRoom:
	.string "Oh, your BAG is full.\p"
	.string "Come back when you have room.$"
