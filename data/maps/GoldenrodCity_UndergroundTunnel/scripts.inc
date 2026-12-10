GoldenrodCity_UndergroundTunnel_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, GoldenrodCity_UndergroundTunnel_OnTransition
	.byte 0

@ One haircut per visit (stands in for Crystal's "one haircut a day": the game has no clock).
GoldenrodCity_UndergroundTunnel_OnTransition::
	clearflag FLAG_HAIRCUT_DONE_THIS_VISIT
	call Rocket2_EventScript_FledRocketsTransition
	end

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

GoldenrodCity_UndergroundTunnel_EventScript_OlderBrother::
	lock
	faceplayer
	goto_if_set FLAG_HAIRCUT_DONE_THIS_VISIT, GoldenrodCity_UndergroundTunnel_EventScript_OlderOnce
	showmoneybox 0, 0
	msgbox GoldenrodUnderground_Text_OlderOffer, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, GoldenrodCity_UndergroundTunnel_EventScript_OlderRefused
	checkmoney 500
	goto_if_eq VAR_RESULT, FALSE, GoldenrodCity_UndergroundTunnel_EventScript_OlderNoMoney
	msgbox GoldenrodUnderground_Text_OlderWhich, MSGBOX_DEFAULT
	special ChoosePartyMon
	waitstate
	lock
	goto_if_ge VAR_0x8004, PARTY_SIZE, GoldenrodCity_UndergroundTunnel_EventScript_OlderRefused
	specialvar VAR_RESULT, GetPartyMonSpecies
	goto_if_eq VAR_RESULT, SPECIES_EGG, GoldenrodCity_UndergroundTunnel_EventScript_HaircutEgg
	setflag FLAG_HAIRCUT_DONE_THIS_VISIT
	removemoney 500
	updatemoneybox
	playse SE_SHOP
	waitse
	msgbox GoldenrodUnderground_Text_OlderDoing, MSGBOX_DEFAULT
	closemessage
	hidemoneybox
	fadescreen FADE_TO_WHITE
	playfanfare MUS_HEAL
	waitfanfare
	setvar VAR_0x8005, 0
	special HaircutBrotherCut
	fadescreen FADE_FROM_WHITE
	special BufferMonNickname
	msgbox GoldenrodUnderground_Text_OlderDone, MSGBOX_DEFAULT
	goto GoldenrodCity_UndergroundTunnel_EventScript_HaircutResult
	end

GoldenrodCity_UndergroundTunnel_EventScript_OlderRefused::
	hidemoneybox
	msgbox GoldenrodUnderground_Text_OlderRefused, MSGBOX_DEFAULT
	release
	end

GoldenrodCity_UndergroundTunnel_EventScript_OlderNoMoney::
	msgbox GoldenrodUnderground_Text_OlderNoMoney, MSGBOX_DEFAULT
	hidemoneybox
	release
	end

GoldenrodCity_UndergroundTunnel_EventScript_OlderOnce::
	msgbox GoldenrodUnderground_Text_OlderOnce, MSGBOX_DEFAULT
	release
	end

GoldenrodCity_UndergroundTunnel_EventScript_YoungerBrother::
	lock
	faceplayer
	goto_if_set FLAG_HAIRCUT_DONE_THIS_VISIT, GoldenrodCity_UndergroundTunnel_EventScript_YoungerOnce
	showmoneybox 0, 0
	msgbox GoldenrodUnderground_Text_YoungerOffer, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, GoldenrodCity_UndergroundTunnel_EventScript_YoungerRefused
	checkmoney 300
	goto_if_eq VAR_RESULT, FALSE, GoldenrodCity_UndergroundTunnel_EventScript_YoungerNoMoney
	msgbox GoldenrodUnderground_Text_YoungerWhich, MSGBOX_DEFAULT
	special ChoosePartyMon
	waitstate
	lock
	goto_if_ge VAR_0x8004, PARTY_SIZE, GoldenrodCity_UndergroundTunnel_EventScript_YoungerRefused
	specialvar VAR_RESULT, GetPartyMonSpecies
	goto_if_eq VAR_RESULT, SPECIES_EGG, GoldenrodCity_UndergroundTunnel_EventScript_HaircutEgg
	setflag FLAG_HAIRCUT_DONE_THIS_VISIT
	removemoney 300
	updatemoneybox
	playse SE_SHOP
	waitse
	msgbox GoldenrodUnderground_Text_YoungerDoing, MSGBOX_DEFAULT
	closemessage
	hidemoneybox
	fadescreen FADE_TO_WHITE
	playfanfare MUS_HEAL
	waitfanfare
	setvar VAR_0x8005, 1
	special HaircutBrotherCut
	fadescreen FADE_FROM_WHITE
	special BufferMonNickname
	msgbox GoldenrodUnderground_Text_YoungerDone, MSGBOX_DEFAULT
	goto GoldenrodCity_UndergroundTunnel_EventScript_HaircutResult
	end

GoldenrodCity_UndergroundTunnel_EventScript_YoungerRefused::
	hidemoneybox
	msgbox GoldenrodUnderground_Text_YoungerRefused, MSGBOX_DEFAULT
	release
	end

GoldenrodCity_UndergroundTunnel_EventScript_YoungerNoMoney::
	msgbox GoldenrodUnderground_Text_YoungerNoMoney, MSGBOX_DEFAULT
	hidemoneybox
	release
	end

GoldenrodCity_UndergroundTunnel_EventScript_YoungerOnce::
	msgbox GoldenrodUnderground_Text_YoungerOnce, MSGBOX_DEFAULT
	release
	end

GoldenrodCity_UndergroundTunnel_EventScript_HaircutEgg::
	hidemoneybox
	msgbox GoldenrodUnderground_Text_HaircutEgg, MSGBOX_DEFAULT
	release
	end

@ VAR_RESULT = 0 / 1 / 2 from HaircutBrotherCut
GoldenrodCity_UndergroundTunnel_EventScript_HaircutResult::
	copyvar VAR_0x8006, VAR_RESULT
	specialvar VAR_RESULT, GetPartyMonSpecies
	copyvar VAR_0x8007, VAR_RESULT
	goto_if_eq VAR_0x8006, 0, GoldenrodCity_UndergroundTunnel_EventScript_HaircutLittle
	goto_if_eq VAR_0x8006, 1, GoldenrodCity_UndergroundTunnel_EventScript_HaircutHappy
	msgbox GoldenrodUnderground_Text_HaircutDelighted, MSGBOX_DEFAULT
	goto GoldenrodCity_UndergroundTunnel_EventScript_HaircutCry
	end

GoldenrodCity_UndergroundTunnel_EventScript_HaircutLittle::
	msgbox GoldenrodUnderground_Text_HaircutLittleHappier, MSGBOX_DEFAULT
	goto GoldenrodCity_UndergroundTunnel_EventScript_HaircutCry
	end

GoldenrodCity_UndergroundTunnel_EventScript_HaircutHappy::
	msgbox GoldenrodUnderground_Text_HaircutHappy, MSGBOX_DEFAULT
	goto GoldenrodCity_UndergroundTunnel_EventScript_HaircutCry
	end

GoldenrodCity_UndergroundTunnel_EventScript_HaircutCry::
	playmoncry VAR_0x8007, CRY_MODE_NORMAL
	waitmoncry
	release
	end

GoldenrodUnderground_Text_OlderOffer:
	.string "Welcome!\p"
	.string "I run the POKéMON SALON!\p"
	.string "I'm the older and better of the two\n"
	.string "HAIRCUT BROTHERS.\p"
	.string "I can make your POKéMON beautiful\n"
	.string "for just ¥500.\p"
	.string "Would you like me to do that?$"

GoldenrodUnderground_Text_OlderWhich:
	.string "Which POKéMON should I work on?$"

GoldenrodUnderground_Text_OlderDoing:
	.string "OK! Watch it become beautiful!$"

GoldenrodUnderground_Text_OlderDone:
	.string "There! All done!$"

GoldenrodUnderground_Text_OlderRefused:
	.string "Is that right?\n"
	.string "That's a shame!$"

GoldenrodUnderground_Text_OlderNoMoney:
	.string "You'll need more money than that.$"

GoldenrodUnderground_Text_OlderOnce:
	.string "I do only one haircut per visit.\n"
	.string "I'm done until you come back.$"

GoldenrodUnderground_Text_YoungerOffer:
	.string "Welcome to the POKéMON SALON!\p"
	.string "I'm the younger and less expensive\n"
	.string "of the two HAIRCUT BROTHERS.\p"
	.string "I'll spiff up your POKéMON for\n"
	.string "just ¥300.\p"
	.string "So? How about it?$"

GoldenrodUnderground_Text_YoungerWhich:
	.string "OK, which POKéMON should I do?$"

GoldenrodUnderground_Text_YoungerDoing:
	.string "OK! I'll make it look cool!$"

GoldenrodUnderground_Text_YoungerDone:
	.string "There we go!\n"
	.string "All done!$"

GoldenrodUnderground_Text_YoungerRefused:
	.string "No?\n"
	.string "How disappointing!$"

GoldenrodUnderground_Text_YoungerNoMoney:
	.string "You're a little short on funds.$"

GoldenrodUnderground_Text_YoungerOnce:
	.string "I can do only one haircut per visit.\p"
	.string "Sorry, but I'm all done for now.$"

GoldenrodUnderground_Text_HaircutEgg:
	.string "Hunh? That's an EGG.\n"
	.string "There's nothing to cut!$"

GoldenrodUnderground_Text_HaircutLittleHappier:
	.string "{STR_VAR_1} looks a little\n"
	.string "happier.$"

GoldenrodUnderground_Text_HaircutHappy:
	.string "{STR_VAR_1} looks happy.$"

GoldenrodUnderground_Text_HaircutDelighted:
	.string "{STR_VAR_1} looks delighted!$"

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
