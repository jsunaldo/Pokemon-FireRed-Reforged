PacifidlogTown_House3_MapScripts::
	.byte 0

PacifidlogTown_House3_EventScript_Girl::
	msgbox PacifidlogTown_House3_Text_IsThatAPokedex, MSGBOX_NPC
	end

PacifidlogTown_House3_EventScript_Trader::
	msgbox PacifidlogTown_House3_Text_Trader, MSGBOX_NPC
	end

PacifidlogTown_House3_Text_IsThatAPokedex:
	.string "Is that a POKéDEX?\p"
	.string "Did you get to meet a lot of\n"
	.string "different POKéMON?\p"
	.string "I wish I was like you.$"

PacifidlogTown_House3_Text_Trader:
	.string "Check out this sketch of a rare\n"
	.string "dragon!\p"
	.string "I caught one once to celebrate my\n"
	.string "birthday.\p"
	.string "It was priceless.$"
