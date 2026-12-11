Route26North_MapScripts::
	.byte 0

Route26North_EventScript_Beth::
	trainerbattle_single TRAINER_JR_BETH, Route26_Text_CooltrainerfBethSeen, Route26_Text_CooltrainerfBethBeaten
	msgbox Route26_Text_CooltrainerfBethAfter, MSGBOX_AUTOCLOSE
	end

Route26North_EventScript_Jake::
	trainerbattle_single TRAINER_JR_JAKE, Route26_Text_CooltrainermJakeSeen, Route26_Text_CooltrainermJakeBeaten
	msgbox Route26_Text_CooltrainermJakeAfter, MSGBOX_AUTOCLOSE
	end

Route26North_EventScript_Joyce::
	trainerbattle_single TRAINER_JR_JOYCE, Route26_Text_CooltrainerfJoyceSeen, Route26_Text_CooltrainerfJoyceBeaten
	msgbox Route26_Text_CooltrainerfJoyceAfter, MSGBOX_AUTOCLOSE
	end

Route26_Text_CooltrainerfBethSeen:
	.string "I lost to a trainer named SILVER.\p"
	.string "He was really strong, but...\p"
	.string "It was as if he absolutely had to\n"
	.string "win at any cost.\p"
	.string "I felt sorry for his POKéMON.$"

Route26_Text_CooltrainerfBethBeaten:
	.string "POKéMON aren't tools of war.$"

Route26_Text_CooltrainerfBethAfter:
	.string "POKéMON are in-valuable, lifelong\n"
	.string "partners.$"

Route26_Text_CooltrainermJakeSeen:
	.string "I'm making my final preparations\n"
	.string "for the POKéMON LEAGUE.$"

Route26_Text_CooltrainermJakeBeaten:
	.string "I blew it!$"

Route26_Text_CooltrainermJakeAfter:
	.string "It's going to be tough to win at\n"
	.string "the LEAGUE.\p"
	.string "I need to do some more training.\p"
	.string "I hear that the LEAGUE's ELITE\n"
	.string "FOUR are tougher than GYM LEADERS.$"

Route26_Text_CooltrainerfJoyceSeen:
	.string "Since you've come this far,\n"
	.string "you must be good.\p"
	.string "I'm going to give this battle\n"
	.string "everything I've got!$"

Route26_Text_CooltrainerfJoyceBeaten:
	.string "No! I don't believe this!$"

Route26_Text_CooltrainerfJoyceAfter:
	.string "I've defeated eight GYM LEADERS,\n"
	.string "so I was feeling confident.\p"
	.string "I'll have to try harder next time.$"

@ Crystal's Route 26 sign by the League reception gate (Jason 2026-12-11)
Route26North_EventScript_Sign::
	msgbox Route26North_Text_Sign, MSGBOX_SIGN
	end

Route26North_Text_Sign:
	.string "ROUTE 26\p"
	.string "POKéMON LEAGUE\n"
	.string "RECEPTION GATE$"
