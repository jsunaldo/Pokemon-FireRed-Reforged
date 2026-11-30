@ v3 babies + canon gifts (branch v3-babies).
@ Tyrogue (Karate King Kiyo), Eevee (Bill), Porygon (Goldenrod Game Corner prize), Route 36 Sudowoodo tree
@ with the Goldenrod flower shop's watering can (ITEM_WAILMER_PAIL stands in for the Squirtbottle).
@ Every gift goes through Randomizer_PreviewGift + givemon, the same pattern as the Dojo and the Celadon prize room.

@ call JohtoGift_GiveMon with VAR_TEMP_1 = vanilla species, VAR_TEMP_2 = level.
@ Returns VAR_RESULT = TRUE when the mon was given (party or PC), FALSE when there was no room.
JohtoGift_GiveMon::
	copyvar VAR_0x8004, VAR_TEMP_1
	special Randomizer_PreviewGift
	givemon VAR_TEMP_1, VAR_TEMP_2
	copyvar VAR_0x8005, VAR_RESULT
	goto_if_eq VAR_0x8005, 2, JohtoGift_NoRoom
	copyvar VAR_TEMP_1, VAR_0x8004
	bufferspeciesname STR_VAR_1, VAR_TEMP_1
	playfanfare MUS_LEVEL_UP
	message Text_PlayerObtainedTheMon
	waitmessage
	waitfanfare
	msgbox Text_GiveNicknameToThisMon, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, JohtoGift_Finish
	goto_if_eq VAR_0x8005, 1, JohtoGift_NamePCMon
	call EventScript_GetGiftMonPartySlot
	call EventScript_ChangePokemonNickname
	goto JohtoGift_Finish

JohtoGift_NamePCMon::
	call EventScript_NameReceivedBoxMon
	goto JohtoGift_Finish

JohtoGift_Finish::
	goto_if_eq VAR_0x8005, 1, JohtoGift_SentToPC
	setvar VAR_RESULT, TRUE
	return

JohtoGift_SentToPC::
	call EventScript_TransferredToPC
	setvar VAR_RESULT, TRUE
	return

JohtoGift_NoRoom::
	msgbox Text_NoMoreRoomForPokemon, MSGBOX_DEFAULT
	setvar VAR_RESULT, FALSE
	return

@ ---------------------------------------------------------------- Mt. Mortar B1F: Karate King Kiyo -> Tyrogue
MtMortar_B1F_EventScript_KarateKing::
	lock
	faceplayer
	goto_if_set FLAG_JOHTO_GOT_TYROGUE, MtMortar_B1F_EventScript_KarateKingAfter
	goto_if_defeated TRAINER_KARATE_KING_KIYO, MtMortar_B1F_EventScript_KarateKingReward
	msgbox MtMortar_B1F_Text_KarateKingIntro, MSGBOX_DEFAULT
	trainerbattle_no_intro TRAINER_KARATE_KING_KIYO, MtMortar_B1F_Text_KarateKingDefeat
MtMortar_B1F_EventScript_KarateKingReward::
	msgbox MtMortar_B1F_Text_KarateKingReward, MSGBOX_DEFAULT
	setvar VAR_TEMP_1, SPECIES_TYROGUE
	setvar VAR_TEMP_2, 10
	call JohtoGift_GiveMon
	goto_if_eq VAR_RESULT, FALSE, MtMortar_B1F_EventScript_KarateKingEnd
	setflag FLAG_JOHTO_GOT_TYROGUE
MtMortar_B1F_EventScript_KarateKingAfter::
	msgbox MtMortar_B1F_Text_KarateKingAfter, MSGBOX_DEFAULT
MtMortar_B1F_EventScript_KarateKingEnd::
	release
	end

MtMortar_B1F_Text_KarateKingIntro:
	.string "Hey!\p"
	.string "I am the KARATE KING!\n"
	.string "I train alone here in the dark!\p"
	.string "You! Battle with me!\n"
	.string "Hwaaarggh!$"

MtMortar_B1F_Text_KarateKingDefeat:
	.string "Waaaarggh!\n"
	.string "I'm beaten!$"

MtMortar_B1F_Text_KarateKingReward:
	.string "I... I'm crushed...\p"
	.string "My training is still not enough.\n"
	.string "But a loss is a loss. I admit it.\p"
	.string "As proof that you defeated me,\n"
	.string "I'll give you this fighting\l"
	.string "POKéMON. Raise it well!$"

MtMortar_B1F_Text_KarateKingAfter:
	.string "I'll train harder in the dark.\p"
	.string "TYROGUE will grow into a fine\n"
	.string "fighter if you train it right.$"

@ ---------------------------------------------------------------- Goldenrod: Bill's house -> Eevee
GoldenrodCity_BillsHouse_EventScript_Bill::
	lock
	faceplayer
	goto_if_set FLAG_JOHTO_GOT_EEVEE, GoldenrodCity_BillsHouse_EventScript_BillAfter
	msgbox GoldenrodCity_BillsHouse_Text_TakeThisEevee, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, GoldenrodCity_BillsHouse_EventScript_BillRefused
	msgbox GoldenrodCity_BillsHouse_Text_CountingOnYou, MSGBOX_DEFAULT
	setvar VAR_TEMP_1, SPECIES_EEVEE
	setvar VAR_TEMP_2, 20
	call JohtoGift_GiveMon
	goto_if_eq VAR_RESULT, FALSE, GoldenrodCity_BillsHouse_EventScript_BillEnd
	setflag FLAG_JOHTO_GOT_EEVEE
	msgbox GoldenrodCity_BillsHouse_Text_EeveeMayEvolve, MSGBOX_DEFAULT
	goto GoldenrodCity_BillsHouse_EventScript_BillEnd

GoldenrodCity_BillsHouse_EventScript_BillRefused::
	msgbox GoldenrodCity_BillsHouse_Text_NoEevee, MSGBOX_DEFAULT
	goto GoldenrodCity_BillsHouse_EventScript_BillEnd

GoldenrodCity_BillsHouse_EventScript_BillAfter::
	msgbox GoldenrodCity_BillsHouse_Text_BillAfter, MSGBOX_DEFAULT
GoldenrodCity_BillsHouse_EventScript_BillEnd::
	release
	end

GoldenrodCity_BillsHouse_Text_TakeThisEevee:
	.string "BILL: Hi, {PLAYER}! Do us a favor and\n"
	.string "take this EEVEE.\p"
	.string "It was left in our care while\n"
	.string "I was away working on my system.\p"
	.string "Someone has to take care of it,\n"
	.string "but I don't like being outside.\p"
	.string "Can I count on you to play with it,\n"
	.string "{PLAYER}?$"

GoldenrodCity_BillsHouse_Text_CountingOnYou:
	.string "BILL: I knew you'd come through!\p"
	.string "OK, I'm counting on you.\n"
	.string "Take good care of it!$"

GoldenrodCity_BillsHouse_Text_EeveeMayEvolve:
	.string "BILL: PROF. ELM claims EEVEE may\n"
	.string "evolve in new and unknown ways.$"

GoldenrodCity_BillsHouse_Text_NoEevee:
	.string "Oh... Now what to do?$"

GoldenrodCity_BillsHouse_Text_BillAfter:
	.string "BILL: Pop won't work. All he does\n"
	.string "is goof off all day long.$"

@ ---------------------------------------------------------------- Goldenrod Game Corner: Porygon prize
GoldenrodCity_GameCorner_EventScript_PrizeClerk::
	lock
	faceplayer
	goto_if_unset FLAG_GOT_COIN_CASE, GoldenrodCity_GameCorner_EventScript_NeedCoinCase
	showcoinsbox 0, 0
	msgbox GoldenrodCity_GameCorner_Text_PrizeOffer, MSGBOX_DEFAULT
	setvar VAR_0x8004, SPECIES_PORYGON
	special Randomizer_PreviewGift
	msgbox GoldenrodCity_GameCorner_Text_ConfirmPrize, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, GoldenrodCity_GameCorner_EventScript_PrizeDone
	checkcoins VAR_RESULT
	goto_if_lt VAR_RESULT, 800, GoldenrodCity_GameCorner_EventScript_NotEnoughCoins
	setvar VAR_TEMP_1, SPECIES_PORYGON
	setvar VAR_TEMP_2, 25
	call JohtoGift_GiveMon
	goto_if_eq VAR_RESULT, FALSE, GoldenrodCity_GameCorner_EventScript_PrizeDone
	removecoins 800
	updatecoinsbox 0, 5
GoldenrodCity_GameCorner_EventScript_PrizeDone::
	hidecoinsbox 0, 0
	release
	end

GoldenrodCity_GameCorner_EventScript_NotEnoughCoins::
	msgbox GoldenrodCity_GameCorner_Text_NeedMoreCoins, MSGBOX_DEFAULT
	goto GoldenrodCity_GameCorner_EventScript_PrizeDone

GoldenrodCity_GameCorner_EventScript_NeedCoinCase::
	msgbox GoldenrodCity_GameCorner_Text_NeedCoinCase, MSGBOX_DEFAULT
	release
	end

GoldenrodCity_GameCorner_Text_PrizeOffer:
	.string "We exchange your coins for prizes.$"

GoldenrodCity_GameCorner_Text_ConfirmPrize:
	.string "Would you like the {STR_VAR_1}\n"
	.string "for 800 Coins?$"

GoldenrodCity_GameCorner_Text_NeedMoreCoins:
	.string "You don't have enough Coins.$"

GoldenrodCity_GameCorner_Text_NeedCoinCase:
	.string "You need a COIN CASE to get\n"
	.string "prizes here.$"

@ ---------------------------------------------------------------- Goldenrod flower shop: watering can
GoldenrodCity_FlowerShop_EventScript_Owner::
	lock
	faceplayer
	goto_if_set FLAG_JOHTO_SUDOWOODO_GONE, GoldenrodCity_FlowerShop_EventScript_OwnerAfter
	goto_if_set FLAG_JOHTO_GOT_WATERING_CAN, GoldenrodCity_FlowerShop_EventScript_OwnerHasCan
	goto_if_unset FLAG_BADGE_JOHTO_PLAIN, GoldenrodCity_FlowerShop_EventScript_OwnerNoBadge
	msgbox GoldenrodCity_FlowerShop_Text_GiveCan, MSGBOX_DEFAULT
	giveitem ITEM_WAILMER_PAIL
	goto_if_eq VAR_RESULT, FALSE, GoldenrodCity_FlowerShop_EventScript_OwnerEnd
	setflag FLAG_JOHTO_GOT_WATERING_CAN
	goto GoldenrodCity_FlowerShop_EventScript_OwnerEnd

GoldenrodCity_FlowerShop_EventScript_OwnerNoBadge::
	msgbox GoldenrodCity_FlowerShop_Text_NoBadge, MSGBOX_DEFAULT
	goto GoldenrodCity_FlowerShop_EventScript_OwnerEnd

GoldenrodCity_FlowerShop_EventScript_OwnerHasCan::
	msgbox GoldenrodCity_FlowerShop_Text_HasCan, MSGBOX_DEFAULT
	goto GoldenrodCity_FlowerShop_EventScript_OwnerEnd

GoldenrodCity_FlowerShop_EventScript_OwnerAfter::
	msgbox GoldenrodCity_FlowerShop_Text_After, MSGBOX_DEFAULT
GoldenrodCity_FlowerShop_EventScript_OwnerEnd::
	release
	end

GoldenrodCity_FlowerShop_Text_NoBadge:
	.string "Apparently, there is an odd tree\n"
	.string "on ROUTE 36.\p"
	.string "They say it dances when you water\n"
	.string "it...\p"
	.string "This is a flower shop, so we do\n"
	.string "have watering cans.\p"
	.string "But I cannot let you have one!\n"
	.string "It's too dangerous!\p"
	.string "Well, maybe if you manage to\n"
	.string "defeat gym leader WHITNEY, it\l"
	.string "might be okay.$"

GoldenrodCity_FlowerShop_Text_GiveCan:
	.string "You beat WHITNEY? Then it should\n"
	.string "be fine.\p"
	.string "Take this SQUIRTBOTTLE, our best\n"
	.string "watering can.\p"
	.string "Use it on the odd tree on\n"
	.string "ROUTE 36. Be careful!$"

GoldenrodCity_FlowerShop_Text_HasCan:
	.string "The odd tree on ROUTE 36 is\n"
	.string "still there. Please be careful.$"

GoldenrodCity_FlowerShop_Text_After:
	.string "That odd tree was really a\n"
	.string "POKéMON? How scary!$"

@ ---------------------------------------------------------------- Route 36: the odd tree (Sudowoodo)
Route36_EventScript_OddTree::
	lock
	msgbox Route36_Text_OddTree, MSGBOX_DEFAULT
	checkitem ITEM_WAILMER_PAIL
	goto_if_eq VAR_RESULT, TRUE, Route36_EventScript_OddTreeChoice
	release
	end

Route36_EventScript_OddTreeChoice::
	msgbox Route36_Text_UseCan, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, YES, Route36_EventScript_OddTreeWater
	release
	end

Route36_EventScript_OddTreeWater::
	msgbox Route36_Text_UsedCan, MSGBOX_DEFAULT
	playse SE_DOWNPOUR
	waitse
	playse SE_M_STRENGTH
	applymovement LOCALID_ROUTE36_SUDOWOODO, Route36_Movement_TreeShake
	waitmovement 0
	msgbox Route36_Text_TreeAttacked, MSGBOX_DEFAULT
	closemessage
	playmoncry SPECIES_SUDOWOODO, CRY_MODE_ENCOUNTER
	delay 40
	waitmoncry
	setwildbattle SPECIES_SUDOWOODO, 20
	dowildbattle
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_eq VAR_RESULT, B_OUTCOME_RAN, Route36_EventScript_OddTreeStays
	goto_if_eq VAR_RESULT, B_OUTCOME_PLAYER_TELEPORTED, Route36_EventScript_OddTreeStays
	goto_if_eq VAR_RESULT, B_OUTCOME_LOST, Route36_EventScript_OddTreeStays
	setflag FLAG_JOHTO_SUDOWOODO_GONE
	removeobject LOCALID_ROUTE36_SUDOWOODO
	release
	end

Route36_EventScript_OddTreeStays::
	release
	end

Route36_Movement_TreeShake:
	walk_in_place_faster_right
	walk_in_place_faster_left
	walk_in_place_faster_right
	walk_in_place_faster_left
	walk_in_place_faster_right
	walk_in_place_faster_left
	step_end

Route36_Text_OddTree:
	.string "A weird tree is blocking the way.$"

Route36_Text_UseCan:
	.string "Use the SQUIRTBOTTLE?$"

Route36_Text_UsedCan:
	.string "{PLAYER} used the SQUIRTBOTTLE.$"

Route36_Text_TreeAttacked:
	.string "The weird tree doesn't like the\n"
	.string "watering!\p"
	.string "The weird tree attacked!$"
