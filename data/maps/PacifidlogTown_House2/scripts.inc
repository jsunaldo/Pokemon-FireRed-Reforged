PacifidlogTown_House2_MapScripts::
	.byte 0

PacifidlogTown_House2_EventScript_FanClubYoungerBrother::
	lock
	faceplayer
	goto_if_set FLAG_HNPC_PACIFIDLOGTOWN_HOUSE2_FANCLUBYOUNGERBROTHER, PacifidlogTown_House2_EventScript_FanClubYoungerBrother_Done
	msgbox PacifidlogTown_House2_Text_FanClubYoungerBrotherIntro, MSGBOX_DEFAULT
	checkitemspace ITEM_TM27_RETURN, 1
	goto_if_eq VAR_RESULT, FALSE, PacifidlogTown_House2_EventScript_FanClubYoungerBrother_NoRoom
	giveitem ITEM_TM27_RETURN, 1
	setflag FLAG_HNPC_PACIFIDLOGTOWN_HOUSE2_FANCLUBYOUNGERBROTHER
	release
	end

PacifidlogTown_House2_EventScript_FanClubYoungerBrother_Done::
	msgbox PacifidlogTown_House2_Text_FanClubYoungerBrotherDone, MSGBOX_DEFAULT
	release
	end

PacifidlogTown_House2_EventScript_FanClubYoungerBrother_NoRoom::
	msgbox PacifidlogTown_House2_Text_FanClubYoungerBrotherNoRoom, MSGBOX_DEFAULT
	release
	end

PacifidlogTown_House2_Text_FanClubYoungerBrotherIntro:
	.string "It clearly likes you very much.\p"
	.string "A POKéMON that adoring and adorable\n"
	.string "deserves a TM like this, no?$"

PacifidlogTown_House2_Text_FanClubYoungerBrotherDone:
	.string "If a POKéMON likes you a lot,\n"
	.string "RETURN's\l"
	.string "power is enhanced.$"

PacifidlogTown_House2_Text_FanClubYoungerBrotherNoRoom:
	.string "Oh, your BAG is full.\p"
	.string "Come back when you have room.$"
