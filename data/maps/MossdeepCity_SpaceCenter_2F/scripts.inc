MossdeepCity_SpaceCenter_2F_MapScripts::
	.byte 0

MossdeepCity_SpaceCenter_2F_EventScript_RichBoy::
	msgbox MossdeepCity_SpaceCenter_2F_Text_RichBoy, MSGBOX_NPC
	end

MossdeepCity_SpaceCenter_2F_EventScript_Gentleman::
	lock
	faceplayer
	message MossdeepCity_SpaceCenter_2F_EventScript_GentlemanMartText
	waitmessage
	pokemart MossdeepCity_SpaceCenter_2F_Pokemart_EvoStoneMart
	msgbox Text_PleaseComeAgain, MSGBOX_DEFAULT
	release
	end

	.align 2
MossdeepCity_SpaceCenter_2F_Pokemart_EvoStoneMart:
	.2byte ITEM_MOON_STONE
	.2byte ITEM_SUN_STONE
	.2byte ITEM_NONE

MossdeepCity_SpaceCenter_2F_EventScript_Scientist::
	msgbox MossdeepCity_SpaceCenter_2F_Text_Scientist, MSGBOX_NPC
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

MossdeepCity_SpaceCenter_2F_Text_RichBoy:
	.string "I wish ordinary people could go into\n"
	.string "space one day...$"

MossdeepCity_SpaceCenter_2F_Text_Gentleman:
	.string "If only I was a little younger, I\n"
	.string "would have liked being an\l"
	.string "astronaut...\p"
	.string "No... It's not too late!\n"
	.string "I can and will try!$"

MossdeepCity_SpaceCenter_2F_Text_Scientist:
	.string "MOSSDEEP has mainly sunny weather,\n"
	.string "and its winds are stable.\p"
	.string "It's an ideal location for launching\n"
	.string "rockets.$"

MossdeepCity_SpaceCenter_2F_EventScript_GentlemanMartText::
	.string "Harness the power of the stars and\n"
	.string "watch your POKéMON evolve in ways\l"
	.string "you've never imagined!$"
