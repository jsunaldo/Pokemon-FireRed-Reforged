Route108_MapScripts::
	.byte 0

Route108_EventScript_Item6::
	finditem ITEM_STAR_PIECE
	end

Route108_EventScript_Item7::
	finditem ITEM_BLUE_SHARD
	end

Route108_EventScript_Jerome::
	trainerbattle_single TRAINER_HR_JEROME, Route108_Text_JeromeIntro, Route108_Text_JeromeDefeated
	msgbox Route108_Text_JeromePostBattle, MSGBOX_AUTOCLOSE
	end

Route108_EventScript_Tara::
	trainerbattle_single TRAINER_HR_TARA, Route108_Text_TaraIntro, Route108_Text_TaraDefeated
	msgbox Route108_Text_TaraPostBattle, MSGBOX_AUTOCLOSE
	end

Route108_EventScript_Matthew::
	trainerbattle_single TRAINER_HR_MATTHEW, Route108_Text_MatthewIntro, Route108_Text_MatthewDefeated
	msgbox Route108_Text_MatthewPostBattle, MSGBOX_AUTOCLOSE
	end

Route108_EventScript_Missy::
	trainerbattle_single TRAINER_HR_MISSY, Route108_Text_MissyIntro, Route108_Text_MissyDefeated
	msgbox Route108_Text_MissyPostBattle, MSGBOX_AUTOCLOSE
	end

Route108_EventScript_Carolina::
	trainerbattle_single TRAINER_HR_CAROLINA, Route108_Text_CarolinaIntro, Route108_Text_CarolinaDefeated
	msgbox Route108_Text_CarolinaPostBattle, MSGBOX_AUTOCLOSE
	end

Route108_EventScript_Cory::
	trainerbattle_single TRAINER_HR_CORY_1, Route108_Text_CoryIntro, Route108_Text_CoryDefeated
	msgbox Route108_Text_CoryPostBattle, MSGBOX_AUTOCLOSE
	end

Route108_Text_JeromeIntro:
	.string "My dream is to swim the world's\n"
	.string "seven seas!$"

Route108_Text_JeromeDefeated:
	.string "I won't be able to swim the seven\n"
	.string "seas like this...$"

Route108_Text_JeromePostBattle:
	.string "Playing with marine POKéMON is one of\n"
	.string "the pleasures of swimming!$"

Route108_Text_TaraIntro:
	.string "My liar of a boyfriend told me that\n"
	.string "I look great in a bikini...$"

Route108_Text_TaraDefeated:
	.string "Oh, boo!$"

Route108_Text_TaraPostBattle:
	.string "Even if it's a lie, I love being told\n"
	.string "I look great...\l"
	.string "We girls are so complex...$"

Route108_Text_MatthewIntro:
	.string "Ahoy, there! Are you going out to\n"
	.string "the ABANDONED SHIP, too?$"

Route108_Text_MatthewDefeated:
	.string "I'm sinking!\n"
	.string "Glub... Glub...$"

Route108_Text_MatthewPostBattle:
	.string "Some people even go inside that\n"
	.string "ABANDONED SHIP.$"

Route108_Text_MissyIntro:
	.string "I love the sea!\n"
	.string "I forget all my worries when I swim!$"

Route108_Text_MissyDefeated:
	.string "When I lose a battle, I get all\n"
	.string "stressed out!$"

Route108_Text_MissyPostBattle:
	.string "Work off your stress by swimming!\n"
	.string "It's so healthy!$"

Route108_Text_CarolinaIntro:
	.string "I take huge pride in my POKéMON.\n"
	.string "We'll show you one speedy battle!$"

Route108_Text_CarolinaDefeated:
	.string "That wasn't cute at all.$"

Route108_Text_CarolinaPostBattle:
	.string "Since I'm at sea like this, I\n"
	.string "wouldn't mind putting on a pink,\l"
	.string "frilly swimsuit...$"

Route108_Text_CoryIntro:
	.string "I love WATER-type POKéMON.\n"
	.string "I love other POKéMON, too!$"

Route108_Text_CoryDefeated:
	.string "Waaah! I lost!\n"
	.string "Waaah! Waaah!$"

Route108_Text_CoryPostBattle:
	.string "Shouting is good for me!\n"
	.string "It uplifts me!$"
