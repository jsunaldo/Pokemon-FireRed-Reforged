GoldenrodCity_UndergroundTunnel_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Rocket2_OnTransition
	.byte 0

GoldenrodCity_UndergroundTunnel_EventScript_Issac::
	trainerbattle_single TRAINER_JR_ISSAC, GoldenrodUnderground_Text_PokemaniacIssacSeen, GoldenrodUnderground_Text_PokemaniacIssacBeaten
	msgbox GoldenrodUnderground_Text_PokemaniacIssacAfterBattle, MSGBOX_AUTOCLOSE
	end

GoldenrodCity_UndergroundTunnel_EventScript_Teru::
	trainerbattle_single TRAINER_JR_TERU, GoldenrodUnderground_Text_SupernerdTeruSeen, GoldenrodUnderground_Text_SupernerdTeruBeaten
	msgbox GoldenrodUnderground_Text_SupernerdTeruAfterBattle, MSGBOX_AUTOCLOSE
	end

GoldenrodCity_UndergroundTunnel_EventScript_Eric::
	trainerbattle_single TRAINER_JR_ERIC, GoldenrodUnderground_Text_SupernerdEricSeen, GoldenrodUnderground_Text_SupernerdEricBeaten
	msgbox GoldenrodUnderground_Text_SupernerdEricAfterBattle, MSGBOX_AUTOCLOSE
	end

GoldenrodCity_UndergroundTunnel_EventScript_Donald::
	trainerbattle_single TRAINER_JR_DONALD, GoldenrodUnderground_Text_PokemaniacDonaldSeen, GoldenrodUnderground_Text_PokemaniacDonaldBeaten
	msgbox GoldenrodUnderground_Text_PokemaniacDonaldAfterBattle, MSGBOX_AUTOCLOSE
	end

GoldenrodUnderground_Text_PokemaniacIssacSeen:
	.string "My POKéMON just got a haircut!\p"
	.string "I'll show you how strong it is!$"

GoldenrodUnderground_Text_PokemaniacIssacBeaten:
	.string "Aiyeeee!$"

GoldenrodUnderground_Text_PokemaniacIssacAfterBattle:
	.string "Your POKéMON will like you more if\n"
	.string "you give them haircuts.$"

GoldenrodUnderground_Text_SupernerdTeruSeen:
	.string "Do you consider type alignments in\n"
	.string "battle?\p"
	.string "If you know your type advantages,\n"
	.string "you'll do better in battle.$"

GoldenrodUnderground_Text_SupernerdTeruBeaten:
	.string "Ow, ow, ow!$"

GoldenrodUnderground_Text_SupernerdTeruAfterBattle:
	.string "I know my POKéMON type alignments.\p"
	.string "But I still lost. I need more\n"
	.string "training.$"

GoldenrodUnderground_Text_SupernerdEricSeen:
	.string "I got booted out of the GAME\n"
	.string "CORNER.\p"
	.string "I was trying to cheat using my\n"
	.string "POKéMON...$"

GoldenrodUnderground_Text_SupernerdEricBeaten:
	.string "...Grumble...$"

GoldenrodUnderground_Text_SupernerdEricAfterBattle:
	.string "I guess I have to do things fair and\n"
	.string "square...$"

GoldenrodUnderground_Text_PokemaniacDonaldSeen:
	.string "I think you have some rare POKéMON\n"
	.string "with you.\p"
	.string "Let me see them!$"

GoldenrodUnderground_Text_PokemaniacDonaldBeaten:
	.string "Gaah! I lost! That makes me mad!$"

GoldenrodUnderground_Text_PokemaniacDonaldAfterBattle:
	.string "When I was walking near the BIKE\n"
	.string "SHOP last night, I felt like I was\l"
	.string "being watched from the rooftops...$"
