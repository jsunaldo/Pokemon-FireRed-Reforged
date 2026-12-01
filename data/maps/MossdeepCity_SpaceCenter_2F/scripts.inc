MossdeepCity_SpaceCenter_2F_MapScripts::
	.byte 0

MossdeepCity_SpaceCenter_2F_EventScript_RichBoy::
	msgbox Hoenn_Text_NpcStub, MSGBOX_NPC
	end

MossdeepCity_SpaceCenter_2F_EventScript_Gentleman::
	msgbox Hoenn_Text_NpcStub, MSGBOX_NPC
	end

MossdeepCity_SpaceCenter_2F_EventScript_Scientist::
	msgbox Hoenn_Text_NpcStub, MSGBOX_NPC
	end

MossdeepCity_SpaceCenter_2F_EventScript_Courtney::
	trainerbattle_single TRAINER_HR_COURTNEY_2, MossdeepCity_SpaceCenter_2F_Text_CourtneyIntro, MossdeepCity_SpaceCenter_2F_Text_CourtneyDefeated
	msgbox MossdeepCity_SpaceCenter_2F_Text_CourtneyPostBattle, MSGBOX_AUTOCLOSE
	end

MossdeepCity_SpaceCenter_2F_Text_CourtneyIntro:
	.string "Ahahahaha!\p"
	.string "You're going to meddle in TEAM MAGMA's\n"
	.string "affairs?\p"
	.string "You're either absolutely fearless,\n"
	.string "simply ignorant, or both!\p"
	.string "You're so cute, you're disgusting!\n"
	.string "I'll put you down, kiddy!$"

MossdeepCity_SpaceCenter_2F_Text_CourtneyDefeated:
	.string "Ahahahaha!\n"
	.string "You're disgustingly strong!$"

MossdeepCity_SpaceCenter_2F_Text_CourtneyPostBattle:
	.string "Ahahahaha!\n"
	.string "We got meddled with unexpectedly!$"
