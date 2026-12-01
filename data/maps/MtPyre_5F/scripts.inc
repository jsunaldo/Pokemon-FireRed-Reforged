MtPyre_5F_MapScripts::
	.byte 0

MtPyre_5F_EventScript_Item1::
	finditem ITEM_LAX_INCENSE
	end

MtPyre_5F_EventScript_Atsushi::
	trainerbattle_single TRAINER_HR_ATSUSHI, MtPyre_5F_Text_AtsushiIntro, MtPyre_5F_Text_AtsushiDefeat
	msgbox MtPyre_5F_Text_AtsushiPostBattle, MSGBOX_AUTOCLOSE
	end

MtPyre_5F_Text_AtsushiIntro:
	.string "Teacher...\n"
	.string "Please watch over my progress!$"

MtPyre_5F_Text_AtsushiDefeat:
	.string "Teacher...\n"
	.string "Please forgive me!$"

MtPyre_5F_Text_AtsushiPostBattle:
	.string "Until I improve, my teacher, who\n"
	.string "rests here, will never find true\l"
	.string "peace...$"
