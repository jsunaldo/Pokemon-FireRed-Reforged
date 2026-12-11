Route33_MapScripts::
	.byte 0

Route33_EventScript_HikerAnthony::
	trainerbattle_single TRAINER_JR_ANTHONY, Route33_Text_HikerAnthony2Seen, Route33_Text_HikerAnthony2Beaten
	msgbox Route33_Text_HikerAnthony2After, MSGBOX_AUTOCLOSE
	end

Route33_Text_HikerAnthony2Seen:
	.string "I came through the tunnel,\n"
	.string "but I still have plenty\l"
	.string "of energy left.$"

Route33_Text_HikerAnthony2Beaten:
	.string "Whoa! You've got more zip\n"
	.string "than me!$"

Route33_Text_HikerAnthony2After:
	.string "We HIKERS are at our best\n"
	.string "in the mountains.$"

@ ---- v3-npc ambient NPCs (tools_hns/npc/specs) BEGIN ----
Route33_EventScript_Lass::
	msgbox Route33_Text_Lass, MSGBOX_NPC
	end

Route33_Text_Lass:
	.string "Pant, pant...\p"
	.string "That cave was bigger than\n"
	.string "I'd expected.\p"
	.string "I got too tired exploring\n"
	.string "for MARILL, so I came outside.$"
@ ---- v3-npc END ----

Route33_EventScript_Sign::
	msgbox Route33_Text_Sign, MSGBOX_SIGN
	end

Route33_Text_Sign:
	.string "ROUTE 33$"
