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
	.string "TEAM MAGMA may be gone, but I still\n"
	.string "love a good fight.\p"
	.string "You're so cute, you're disgusting!\n"
	.string "Let's see what you've got, kiddy!$"

MossdeepCity_SpaceCenter_2F_Text_CourtneyDefeated:
	.string "Ahahahaha!\n"
	.string "You're disgustingly strong!$"

MossdeepCity_SpaceCenter_2F_Text_CourtneyPostBattle:
	.string "Ahahahaha!\p"
	.string "MAXIE disbanded us, so I landed\n"
	.string "here. Not a bad retirement.$"
