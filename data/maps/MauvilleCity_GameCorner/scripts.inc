@ Game Corner prices (Emerald Legacy)
.set TM_DOUBLE_TEAM_COINS, 1500
.set TM_PSYCHIC_COINS, 3500
.set TM_FLAMETHROWER_COINS, 4000
.set TM_THUNDERBOLT_COINS, 4000
.set TM_ICE_BEAM_COINS, 4000
.set PORYGON_COINS, 9999
.set COINS_PRICE_50, 1000
.set COINS_PRICE_500, 10000

MauvilleCity_GameCorner_MapScripts::
	.byte 0

MauvilleCity_GameCorner_EventScript_Woman2::
	msgbox MauvilleCity_GameCorner_Text_CoinsAreNeededToPlay, MSGBOX_NPC
	end

MauvilleCity_GameCorner_EventScript_Gentleman::
	msgbox MauvilleCity_GameCorner_Text_RouletteOnlyLuck, MSGBOX_NPC
	end

MauvilleCity_GameCorner_EventScript_CoinsClerk::
	lock
	faceplayer
	msgbox MauvilleCity_GameCorner_Text_ThisIsMauvilleGameCorner, MSGBOX_DEFAULT
	checkitem ITEM_COIN_CASE
	goto_if_eq VAR_RESULT, FALSE, MauvilleCity_GameCorner_EventScript_NeedCoinCase
	message MauvilleCity_GameCorner_Text_WereYouLookingForCoins
	waitmessage
	showmoneybox 0, 0
	showcoinsbox 1, 6
	goto MauvilleCity_GameCorner_EventScript_ChooseCoinsDefault50

MauvilleCity_GameCorner_EventScript_PrizeCornerDolls::
	msgbox MauvilleCity_GameCorner_Text_PrizeCornerDolls, MSGBOX_NPC
	end

MauvilleCity_GameCorner_EventScript_Girl::
	msgbox MauvilleCity_GameCorner_Text_Girl, MSGBOX_NPC
	end

MauvilleCity_GameCorner_EventScript_PokefanM::
	msgbox MauvilleCity_GameCorner_Text_PokefanM, MSGBOX_NPC
	end

MauvilleCity_GameCorner_EventScript_OldMan::
	msgbox MauvilleCity_GameCorner_Text_OldMan, MSGBOX_NPC
	end

MauvilleCity_GameCorner_EventScript_Cook::
	msgbox MauvilleCity_GameCorner_Text_Cook, MSGBOX_NPC
	end

MauvilleCity_GameCorner_EventScript_PrizeCornerTMs::
	lock
	faceplayer
	msgbox MauvilleCity_GameCorner_Text_ExchangeCoinsForPrizes, MSGBOX_DEFAULT
	checkitem ITEM_COIN_CASE
	goto_if_eq VAR_RESULT, TRUE, MauvilleCity_GameCorner_EventScript_ChooseTMPrizeMessage
	release
	end

MauvilleCity_GameCorner_EventScript_Man::
	msgbox MauvilleCity_GameCorner_Text_Man, MSGBOX_NPC
	end

MauvilleCity_GameCorner_EventScript_Maniac::
	msgbox MauvilleCity_GameCorner_Text_Maniac, MSGBOX_NPC
	end

MauvilleCity_GameCorner_EventScript_Woman::
	msgbox MauvilleCity_GameCorner_Text_Woman, MSGBOX_NPC
	end

MauvilleCity_GameCorner_EventScript_SignStub12::
	msgbox MauvilleCity_GameCorner_Text_SignStub12, MSGBOX_SIGN
	end

MauvilleCity_GameCorner_EventScript_SignStub13::
	msgbox MauvilleCity_GameCorner_Text_SignStub13, MSGBOX_SIGN
	end

MauvilleCity_GameCorner_EventScript_SignStub14::
	msgbox MauvilleCity_GameCorner_Text_SignStub14, MSGBOX_SIGN
	end

MauvilleCity_GameCorner_EventScript_SignStub15::
	msgbox MauvilleCity_GameCorner_Text_SignStub15, MSGBOX_SIGN
	end

MauvilleCity_GameCorner_EventScript_SignStub16::
	msgbox MauvilleCity_GameCorner_Text_SignStub16, MSGBOX_SIGN
	end

MauvilleCity_GameCorner_EventScript_SignStub17::
	msgbox MauvilleCity_GameCorner_Text_SignStub17, MSGBOX_SIGN
	end

MauvilleCity_GameCorner_EventScript_SignStub18::
	msgbox MauvilleCity_GameCorner_Text_SignStub18, MSGBOX_SIGN
	end

MauvilleCity_GameCorner_EventScript_SignStub19::
	msgbox MauvilleCity_GameCorner_Text_SignStub19, MSGBOX_SIGN
	end

MauvilleCity_GameCorner_EventScript_SignStub20::
	msgbox MauvilleCity_GameCorner_Text_SignStub20, MSGBOX_SIGN
	end

MauvilleCity_GameCorner_EventScript_SignStub21::
	msgbox MauvilleCity_GameCorner_Text_SignStub21, MSGBOX_SIGN
	end

MauvilleCity_GameCorner_EventScript_SignStub22::
	msgbox MauvilleCity_GameCorner_Text_SignStub22, MSGBOX_SIGN
	end

MauvilleCity_GameCorner_EventScript_SignStub23::
	msgbox MauvilleCity_GameCorner_Text_SignStub23, MSGBOX_SIGN
	end

MauvilleCity_GameCorner_Text_CoinsAreNeededToPlay:
	.string "COINS are needed to play here\n"
	.string "in the GAME CORNER.$"

MauvilleCity_GameCorner_Text_RouletteOnlyLuck:
	.string "This ROULETTE thing…\n"
	.string "It's rather demanding.\p"
	.string "Win or lose, it's only by luck.$"

MauvilleCity_GameCorner_Text_CoinsClerk:
	.string "Welcome to MAUVILLE GAME CORNER.\p"
	.string "We're closed for now. The coin\n"
	.string "machine needs a new part.$"

MauvilleCity_GameCorner_Text_PrizeCornerDolls:
	.string "The prize counter is closed.\p"
	.string "The DOLLS are boxed up and waiting.$"

MauvilleCity_GameCorner_Text_Girl:
	.string "I won two of the same DOLL here\n"
	.string "once.\p"
	.string "I kept both. They're on my bed now.$"

MauvilleCity_GameCorner_Text_PokefanM:
	.string "MAUVILLE has something for\n"
	.string "everyone.\p"
	.string "For me, it's the GAME CORNER.$"

MauvilleCity_GameCorner_Text_OldMan:
	.string "The tables are covered up for now.\p"
	.string "I used to love the spin of the\n"
	.string "wheel.\p"
	.string "Now I just love the quiet.$"

MauvilleCity_GameCorner_Text_Cook:
	.string "It's easy to lose track of time in\n"
	.string "here.  I should get back to work.$"

MauvilleCity_GameCorner_Text_PrizeCornerTMs:
	.string "The prize counter is closed.\p"
	.string "Come back when the CORNER reopens.$"

MauvilleCity_GameCorner_Text_Man:
	.string "The machines are all switched off.\p"
	.string "I'll just sit here a while and\n"
	.string "remember my lucky streak.$"

MauvilleCity_GameCorner_Text_Maniac:
	.string "I miss the sound of the reels.\p"
	.string "Hurry up and reopen, will you?$"

MauvilleCity_GameCorner_Text_Woman:
	.string "I picked up a few tips here once.\p"
	.string "Now the GAME CORNER is quiet, and so\n"
	.string "is my wallet.$"

MauvilleCity_GameCorner_Text_SignStub0:
	.string "The machine is switched off.$"

MauvilleCity_GameCorner_Text_SignStub1:
	.string "The GAME CORNER is quiet for now.$"

MauvilleCity_GameCorner_Text_SignStub2:
	.string "The reels are not moving.$"

MauvilleCity_GameCorner_Text_SignStub3:
	.string "A sign reads: Out of order.$"

MauvilleCity_GameCorner_Text_SignStub4:
	.string "The machine is covered with a cloth.$"

MauvilleCity_GameCorner_Text_SignStub5:
	.string "The lights on this machine are off.$"

MauvilleCity_GameCorner_Text_SignStub6:
	.string "A note taped here reads: Closed for\n"
	.string "repairs.$"

MauvilleCity_GameCorner_Text_SignStub7:
	.string "The GAME CORNER is quiet for now.\p"
	.string "Nobody is playing today.$"

MauvilleCity_GameCorner_Text_SignStub8:
	.string "This machine is switched off.$"

MauvilleCity_GameCorner_Text_SignStub9:
	.string "The reels are still.\p"
	.string "The machine is out of order.$"

MauvilleCity_GameCorner_Text_SignStub10:
	.string "The lights are out on this machine.$"

MauvilleCity_GameCorner_Text_SignStub11:
	.string "A sign reads: CLOSED FOR NOW.$"

MauvilleCity_GameCorner_Text_SignStub12:
	.string "The roulette table is covered up.$"

MauvilleCity_GameCorner_Text_SignStub13:
	.string "The ROULETTE table is closed.$"

MauvilleCity_GameCorner_Text_SignStub14:
	.string "No one is at this table.$"

MauvilleCity_GameCorner_Text_SignStub15:
	.string "The wheel is covered with a cloth.$"

MauvilleCity_GameCorner_Text_SignStub16:
	.string "The table is closed for now.$"

MauvilleCity_GameCorner_Text_SignStub17:
	.string "A cloth covers the roulette wheel.$"

MauvilleCity_GameCorner_Text_SignStub18:
	.string "The ball sits still in the roulette\n"
	.string "wheel.$"

MauvilleCity_GameCorner_Text_SignStub19:
	.string "The ROULETTE table is closed.\p"
	.string "A velvet rope blocks it off.$"

MauvilleCity_GameCorner_Text_SignStub20:
	.string "No dealer is at this table.$"

MauvilleCity_GameCorner_Text_SignStub21:
	.string "The wheel is covered with a cloth.$"

MauvilleCity_GameCorner_Text_SignStub22:
	.string "The table is closed for now.$"

MauvilleCity_GameCorner_Text_SignStub23:
	.string "A cloth covers the roulette wheel.$"

MauvilleCity_GameCorner_EventScript_ChooseTMPrizeMessage::
	message MauvilleCity_GameCorner_Text_WhichPrize
	waitmessage
	setvar VAR_TEMP_1, 0
	showcoinsbox 1, 1
	goto MauvilleCity_GameCorner_EventScript_ChooseTMPrize

MauvilleCity_GameCorner_Text_WhichPrize:
	.string "Which prize would you like?$"

MauvilleCity_GameCorner_EventScript_ChooseTMPrize::
	multichoice 12, 0, MULTICHOICE_MAUVILLE_TM_PRIZES, FALSE
	switch VAR_RESULT
	case 0, MauvilleCity_GameCorner_EventScript_TMDoubleTeam
	case 1, MauvilleCity_GameCorner_EventScript_TMPsychic
	case 2, MauvilleCity_GameCorner_EventScript_TMFlamethrower
	case 3, MauvilleCity_GameCorner_EventScript_TMThunderbolt
	case 4, MauvilleCity_GameCorner_EventScript_TMIceBeam
	case 5, MauvilleCity_GameCorner_EventScript_CancelTMSelect
	goto MauvilleCity_GameCorner_EventScript_CancelTMSelect
	end

MauvilleCity_GameCorner_EventScript_TMFlamethrower::
	setvar VAR_TEMP_1, 3
	bufferitemname STR_VAR_2, ITEM_TM35_FLAMETHROWER
	setvar VAR_0x8004, ITEM_TM35_FLAMETHROWER
	goto MauvilleCity_GameCorner_EventScript_ConfirmTMPrize

MauvilleCity_GameCorner_EventScript_ConfirmTMPrize::
	special BufferTMHMMoveName
	msgbox MauvilleCity_GameCorner_Text_SoYourChoiceIsTheTMX, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, MauvilleCity_GameCorner_EventScript_CancelTMSelect
	switch VAR_TEMP_1
	case 1, MauvilleCity_GameCorner_EventScript_BuyTMDoubleTeam
	case 2, MauvilleCity_GameCorner_EventScript_BuyTMPsychic
	case 3, MauvilleCity_GameCorner_EventScript_BuyTMFlamethrower
	case 4, MauvilleCity_GameCorner_EventScript_BuyTMThunderbolt
	case 5, MauvilleCity_GameCorner_EventScript_BuyTMIceBeam
	end

MauvilleCity_GameCorner_EventScript_CancelTMSelect::
	msgbox MauvilleCity_GameCorner_Text_OhIsThatSo, MSGBOX_DEFAULT
	hidecoinsbox 0, 0
	release
	end

MauvilleCity_GameCorner_Text_OhIsThatSo:
	.string "Oh, is that so? \n"
	.string "You need to save some COINS before\l"
	.string "coming back here.$"

MauvilleCity_GameCorner_Text_SoYourChoiceIsTheTMX:
	.string "So your choice is\n"
	.string "the {STR_VAR_2} {STR_VAR_1}?$"

MauvilleCity_GameCorner_EventScript_BuyTMThunderbolt::
	checkcoins VAR_TEMP_2
	goto_if_lt VAR_TEMP_2, TM_THUNDERBOLT_COINS, MauvilleCity_GameCorner_EventScript_NotEnoughCoinsForTM
	checkitemspace ITEM_TM24_THUNDERBOLT
	goto_if_eq VAR_RESULT, FALSE, MauvilleCity_GameCorner_EventScript_NoRoomForTM
	removecoins TM_THUNDERBOLT_COINS
	additem ITEM_TM24_THUNDERBOLT
	updatecoinsbox 1, 1
	playse SE_SHOP
	msgbox MauvilleCity_GameCorner_Text_HereYouGo, MSGBOX_DEFAULT
	goto MauvilleCity_GameCorner_EventScript_ReturnToChooseTMPrize
	end

MauvilleCity_GameCorner_EventScript_ReturnToChooseTMPrize::
	message MauvilleCity_GameCorner_Text_WhichPrize
	waitmessage
	goto MauvilleCity_GameCorner_EventScript_ChooseTMPrize

MauvilleCity_GameCorner_EventScript_NoRoomForTM::
	call EventScript_BagIsFull
	goto MauvilleCity_GameCorner_EventScript_ReturnToChooseTMPrize
	end

MauvilleCity_GameCorner_Text_HereYouGo:
	.string "Here you go!$"

@ Unused

MauvilleCity_GameCorner_EventScript_NotEnoughCoinsForTM::
	msgbox MauvilleCity_GameCorner_Text_NotEnoughCoins, MSGBOX_DEFAULT
	goto MauvilleCity_GameCorner_EventScript_ReturnToChooseTMPrize
	end

MauvilleCity_GameCorner_Text_NotEnoughCoins:
	.string "You don't have enough COINS.$"

@ Unused

MauvilleCity_GameCorner_EventScript_BuyTMPsychic::
	checkcoins VAR_TEMP_2
	goto_if_lt VAR_TEMP_2, TM_PSYCHIC_COINS, MauvilleCity_GameCorner_EventScript_NotEnoughCoinsForTM
	checkitemspace ITEM_TM29_PSYCHIC
	goto_if_eq VAR_RESULT, FALSE, MauvilleCity_GameCorner_EventScript_NoRoomForTM
	removecoins TM_PSYCHIC_COINS
	additem ITEM_TM29_PSYCHIC
	updatecoinsbox 1, 1
	playse SE_SHOP
	msgbox MauvilleCity_GameCorner_Text_HereYouGo, MSGBOX_DEFAULT
	goto MauvilleCity_GameCorner_EventScript_ReturnToChooseTMPrize
	end

MauvilleCity_GameCorner_EventScript_BuyTMFlamethrower::
	checkcoins VAR_TEMP_2
	goto_if_lt VAR_TEMP_2, TM_FLAMETHROWER_COINS, MauvilleCity_GameCorner_EventScript_NotEnoughCoinsForTM
	checkitemspace ITEM_TM35_FLAMETHROWER
	goto_if_eq VAR_RESULT, FALSE, MauvilleCity_GameCorner_EventScript_NoRoomForTM
	removecoins TM_FLAMETHROWER_COINS
	additem ITEM_TM35_FLAMETHROWER
	updatecoinsbox 1, 1
	playse SE_SHOP
	msgbox MauvilleCity_GameCorner_Text_HereYouGo, MSGBOX_DEFAULT
	goto MauvilleCity_GameCorner_EventScript_ReturnToChooseTMPrize
	end

MauvilleCity_GameCorner_EventScript_BuyTMIceBeam::
	checkcoins VAR_TEMP_2
	goto_if_lt VAR_TEMP_2, TM_ICE_BEAM_COINS, MauvilleCity_GameCorner_EventScript_NotEnoughCoinsForTM
	checkitemspace ITEM_TM13_ICE_BEAM
	goto_if_eq VAR_RESULT, FALSE, MauvilleCity_GameCorner_EventScript_NoRoomForTM
	removecoins TM_ICE_BEAM_COINS
	additem ITEM_TM13_ICE_BEAM
	updatecoinsbox 1, 1
	playse SE_SHOP
	msgbox MauvilleCity_GameCorner_Text_HereYouGo, MSGBOX_DEFAULT
	goto MauvilleCity_GameCorner_EventScript_ReturnToChooseTMPrize
	end

MauvilleCity_GameCorner_EventScript_BuyTMDoubleTeam::
	checkcoins VAR_TEMP_2
	goto_if_lt VAR_TEMP_2, TM_DOUBLE_TEAM_COINS, MauvilleCity_GameCorner_EventScript_NotEnoughCoinsForTM
	checkitemspace ITEM_TM32_DOUBLE_TEAM
	goto_if_eq VAR_RESULT, FALSE, MauvilleCity_GameCorner_EventScript_NoRoomForTM
	removecoins TM_DOUBLE_TEAM_COINS
	additem ITEM_TM32_DOUBLE_TEAM
	updatecoinsbox 1, 1
	playse SE_SHOP
	msgbox MauvilleCity_GameCorner_Text_HereYouGo, MSGBOX_DEFAULT
	goto MauvilleCity_GameCorner_EventScript_ReturnToChooseTMPrize
	end

MauvilleCity_GameCorner_EventScript_TMThunderbolt::
	setvar VAR_TEMP_1, 4
	bufferitemname STR_VAR_2, ITEM_TM24_THUNDERBOLT
	setvar VAR_0x8004, ITEM_TM24_THUNDERBOLT
	goto MauvilleCity_GameCorner_EventScript_ConfirmTMPrize

MauvilleCity_GameCorner_EventScript_TMPsychic::
	setvar VAR_TEMP_1, 2
	bufferitemname STR_VAR_2, ITEM_TM29_PSYCHIC
	setvar VAR_0x8004, ITEM_TM29_PSYCHIC
	goto MauvilleCity_GameCorner_EventScript_ConfirmTMPrize

MauvilleCity_GameCorner_EventScript_TMIceBeam::
	setvar VAR_TEMP_1, 5
	bufferitemname STR_VAR_2, ITEM_TM13_ICE_BEAM
	setvar VAR_0x8004, ITEM_TM13_ICE_BEAM
	goto MauvilleCity_GameCorner_EventScript_ConfirmTMPrize

MauvilleCity_GameCorner_EventScript_TMDoubleTeam::
	setvar VAR_TEMP_1, 1
	bufferitemname STR_VAR_2, ITEM_TM32_DOUBLE_TEAM
	setvar VAR_0x8004, ITEM_TM32_DOUBLE_TEAM
	goto MauvilleCity_GameCorner_EventScript_ConfirmTMPrize

MauvilleCity_GameCorner_Text_ExchangeCoinsForPrizes:
	.string "Welcome.\p"
	.string "You can exchange your COINS for\n"
	.string "prizes here.$"

MauvilleCity_GameCorner_EventScript_PrizeCornerPorygon::
	lock
	faceplayer
	goto_if_set FLAG_HR2_GOT_GC_PORYGON, MauvilleCity_GameCorner_EventScript_GotPorygonPrize
	msgbox MauvilleCity_GameCorner_Text_ExchangeCoinsForPrizes, MSGBOX_DEFAULT
	checkitem ITEM_COIN_CASE
	goto_if_eq VAR_RESULT, TRUE, MauvilleCity_GameCorner_EventScript_ChoosePokemonPrizeMessage
	release
	end

MauvilleCity_GameCorner_EventScript_ChoosePokemonPrizeMessage::
	msgbox MauvilleCity_GameCorner_Text_SecretPrize, MSGBOX_DEFAULT
	waitmessage
	checkcoins VAR_TEMP_2
	goto_if_lt VAR_TEMP_2, PORYGON_COINS, MauvilleCity_GameCorner_EventScript_NotEnoughCoinsForPorygon
	msgbox MauvilleCity_GameCorner_Text_GotEnoughCoins, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, MauvilleCity_GameCorner_EventScript_CancelPokemonSelect
	call MauvilleCity_GameCorner_EventScript_GivePorygon
	setflag FLAG_HR2_GOT_GC_PORYGON
	removecoins PORYGON_COINS
	msgbox MauvilleCity_GameCorner_Text_ClaimedPorygon, MSGBOX_DEFAULT
	closemessage
	release
	end

MauvilleCity_GameCorner_EventScript_CancelPokemonSelect::
	msgbox MauvilleCity_GameCorner_Text_OhIsThatSo, MSGBOX_DEFAULT
	closemessage
	release
	end

MauvilleCity_GameCorner_Text_ClaimedPorygon:
	.string "Congratulations!\p"
	.string "PORYGON is now yours!$"

MauvilleCity_GameCorner_Text_SecretPrize:
	.string "I've got a special prize imported\n"
	.string "from a far-off region, just waiting\l"
	.string "for the first to reach 9999 COINS.\p"
	.string "Are you up for the challenge?$"

MauvilleCity_GameCorner_EventScript_NotEnoughCoinsForPorygon::
	release
	end

MauvilleCity_GameCorner_EventScript_GivePorygon::
	setvar VAR_TEMP_1, SPECIES_PORYGON
	givemon SPECIES_PORYGON, 25
	goto_if_eq VAR_RESULT, MON_GIVEN_TO_PARTY, MauvilleCity_GameCorner_EventScript_ReceivePorygonParty
	goto_if_eq VAR_RESULT, MON_GIVEN_TO_PC, MauvilleCity_GameCorner_EventScript_ReceivePorygonPC
	goto EventScript_NoMoreRoomForPokemon

MauvilleCity_GameCorner_EventScript_ReceivePorygonPC::
	call MauvilleCity_GameCorner_EventScript_ReceivedPorygonFanfare
	msgbox Text_GiveNicknameToThisMon, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, MauvilleCity_GameCorner_EventScript_SendPorygonToPC
	call EventScript_NameReceivedBoxMon
	goto MauvilleCity_GameCorner_EventScript_SendPorygonToPC
	end

MauvilleCity_GameCorner_EventScript_ReceivedPorygonFanfare::
	playfanfare MUS_OBTAIN_ITEM
	message MauvilleCity_GameCorner_Text_PlayerReceivedPorygon
	waitmessage
	waitfanfare
	waitbuttonpress
	bufferspeciesname STR_VAR_1, SPECIES_PORYGON
	return

MauvilleCity_GameCorner_Text_PlayerReceivedPorygon:
	.string "{PLAYER} received PORYGON!$"

MauvilleCity_GameCorner_EventScript_SendPorygonToPC::
	call EventScript_TransferredToPC
	goto MauvilleCity_GameCorner_EventScript_Return
	end

MauvilleCity_GameCorner_EventScript_Return::
	setflag FLAG_HR2_GOT_GC_PORYGON
	return

MauvilleCity_GameCorner_EventScript_ReceivePorygonParty::
	call MauvilleCity_GameCorner_EventScript_ReceivedPorygonFanfare
	msgbox Text_GiveNicknameToThisMon, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, MauvilleCity_GameCorner_EventScript_Return
	call EventScript_GetGiftMonPartySlot
	call EventScript_ChangePokemonNickname
	goto MauvilleCity_GameCorner_EventScript_Return
	end

MauvilleCity_GameCorner_Text_GotEnoughCoins:
	.string "Wait… You've actually gathered\n"
	.string "9999 COINS?\p"
	.string "Incredible! Would you like to claim\n"
	.string "this rare and unique PORYGON?$"

MauvilleCity_GameCorner_EventScript_GotPorygonPrize::
	goto_if_set FLAG_TIER_HOENN_3_G123, MauvilleCity_Gym_EventScript_PorygonUpgradePrize
	msgbox MauvilleCity_GameCorner_Text_ClaimedPorygon, MSGBOX_DEFAULT
	closemessage
	release
	end

MauvilleCity_Gym_EventScript_PorygonUpgradePrize::
	msgbox MauvilleCity_GameCorner_Text_UpgradePrize, MSGBOX_DEFAULT
	waitmessage
	checkcoins VAR_TEMP_2
	goto_if_lt VAR_TEMP_2, PORYGON_COINS, MauvilleCity_GameCorner_EventScript_NotEnoughCoinsForPorygon
	msgbox MauvilleCity_GameCorner_Text_GotEnoughCoinsForUpgrade, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, MauvilleCity_GameCorner_EventScript_CancelPokemonSelect
	call MauvilleCity_GameCorner_EventScript_GiveUpgrade
	removecoins PORYGON_COINS
	msgbox MauvilleCity_GameCorner_Text_ClaimedUpgrade, MSGBOX_DEFAULT
	closemessage
	release
	end

MauvilleCity_GameCorner_Text_GotEnoughCoinsForUpgrade:
	.string "Another 9999 COINS, huh?\p"
	.string "I… I can hardly believe it.\n"
	.string "How did you even pull that off?\p"
	.string "Well, would you like to claim your\n"
	.string "UPGRADE?$"

MauvilleCity_GameCorner_Text_UpgradePrize:
	.string "Oh, it's you again!\p"
	.string "I see you've already claimed your\n"
	.string "special PORYGON.\p"
	.string "While you can't have another,\n"
	.string "there's an exclusive UPGRADE\l"
	.string "waiting if you can muster another\l"
	.string "9999 COINS.\p"
	.string "Though, between us, I doubt you'll\n"
	.string "ever hit that mark again…$"

MauvilleCity_GameCorner_EventScript_GiveUpgrade::
	playfanfare MUS_OBTAIN_ITEM
	giveitem ITEM_UP_GRADE, 1
	waitfanfare
	goto_if_eq VAR_RESULT, FALSE, MauvilleCity_GameCorner_EventScript_NoRoom
	return

MauvilleCity_GameCorner_EventScript_NoRoom::
	msgbox MauvilleCity_GameCorner_Text_NoRoomForReward, MSGBOX_DEFAULT
	closemessage
	release
	end

MauvilleCity_GameCorner_Text_NoRoomForReward:
	.string "Oh no! It seems your BAG is full!$"

MauvilleCity_GameCorner_Text_ClaimedUpgrade:
	.string "Congratulations!\p"
	.string "The UPGRADE is now yours!$"

MauvilleCity_GameCorner_Text_ThisIsMauvilleGameCorner:
	.string "This is MAUVILLE GAME CORNER.$"

MauvilleCity_GameCorner_EventScript_NeedCoinCase::
	msgbox MauvilleCity_GameCorner_Text_NeedCoinCaseForCoins, MSGBOX_DEFAULT
	release
	end

MauvilleCity_GameCorner_Text_NeedCoinCaseForCoins:
	.string "Okay, you wanted some COINS for\n"
	.string "the games?\p"
	.string "But you don't have a COIN CASE\n"
	.string "for stowing the COINS.$"

MauvilleCity_GameCorner_Text_WereYouLookingForCoins:
	.string "Were you looking for COINS?\p"
	.string "It's ¥1000 for 50 COINS.\n"
	.string "Would you like some?$"

MauvilleCity_GameCorner_EventScript_ChooseCoinsDefault50::
	multichoicedefault 15, 0, MULTICHOICE_GAME_CORNER_COIN_PURCHASE_COUNTER, 0, FALSE
	switch VAR_RESULT
	case 0, MauvilleCity_GameCorner_EventScript_Buy50Coins
	case 1, MauvilleCity_GameCorner_EventScript_Buy500Coins
	case 2, MauvilleCity_GameCorner_EventScript_Buy5000Coins
	goto MauvilleCity_GameCorner_EventScript_CancelBuyCoins
	end

@ Unused

MauvilleCity_GameCorner_EventScript_Buy500Coins::
	checkcoins VAR_TEMP_1
	goto_if_ge VAR_TEMP_1, (MAX_COINS + 1 - 500), MauvilleCity_GameCorner_EventScript_NoRoomForCoins
	checkmoney COINS_PRICE_500
	goto_if_eq VAR_RESULT, FALSE, MauvilleCity_GameCorner_EventScript_NotEnoughMoney
	addcoins 500
	removemoney COINS_PRICE_500
	updatemoneybox
	updatecoinsbox 1, 6
	playse SE_SHOP
	msgbox MauvilleCity_GameCorner_Text_ThankYouHereAreYourCoins, MSGBOX_DEFAULT
	hidemoneybox
	hidecoinsbox 0, 5
	release
	end

MauvilleCity_GameCorner_EventScript_Buy5000Coins::
	checkcoins VAR_TEMP_1
	goto_if_ge VAR_TEMP_1, (MAX_COINS + 1 - 5000), MauvilleCity_GameCorner_EventScript_NoRoomForCoins
	checkmoney 100000
	goto_if_eq VAR_RESULT, FALSE, MauvilleCity_GameCorner_EventScript_NotEnoughMoney
	addcoins 5000
	removemoney 100000
	updatemoneybox
	updatecoinsbox 1, 6
	playse SE_SHOP
	msgbox MauvilleCity_GameCorner_Text_ThankYouHereAreYourCoins, MSGBOX_DEFAULT
	hidemoneybox
	hidecoinsbox 0, 5
	release
	end

MauvilleCity_GameCorner_EventScript_NoRoomForCoins::
	msgbox MauvilleCity_GameCorner_Text_CoinCaseIsFull, MSGBOX_DEFAULT
	hidemoneybox
	hidecoinsbox 0, 5
	release
	end

MauvilleCity_GameCorner_Text_CoinCaseIsFull:
	.string "Oh?\n"
	.string "Your COIN CASE is full.$"

MauvilleCity_GameCorner_Text_ThankYouHereAreYourCoins:
	.string "Thank you very much!\n"
	.string "Here are your COINS!$"

MauvilleCity_GameCorner_EventScript_NotEnoughMoney::
	msgbox MauvilleCity_GameCorner_Text_DontHaveEnoughMoney, MSGBOX_DEFAULT
	hidemoneybox
	hidecoinsbox 0, 5
	release
	end

MauvilleCity_GameCorner_Text_DontHaveEnoughMoney:
	.string "Um… You don't appear to have\n"
	.string "enough money…$"

MauvilleCity_GameCorner_EventScript_CancelBuyCoins::
	msgbox MauvilleCity_GameCorner_Text_DontNeedCoinsThen, MSGBOX_DEFAULT
	hidemoneybox
	hidecoinsbox 0, 5
	release
	end

MauvilleCity_GameCorner_Text_DontNeedCoinsThen:
	.string "Oh… You don't need COINS, then?\n"
	.string "Good luck on your adventure!$"

MauvilleCity_GameCorner_EventScript_Buy50Coins::
	checkcoins VAR_TEMP_1
	goto_if_ge VAR_TEMP_1, (MAX_COINS + 1 - 50), MauvilleCity_GameCorner_EventScript_NoRoomForCoins
	checkmoney COINS_PRICE_50
	goto_if_eq VAR_RESULT, FALSE, MauvilleCity_GameCorner_EventScript_NotEnoughMoney
	addcoins 50
	removemoney COINS_PRICE_50
	updatemoneybox
	updatecoinsbox 1, 6
	playse SE_SHOP
	msgbox MauvilleCity_GameCorner_Text_ThankYouHereAreYourCoins, MSGBOX_DEFAULT
	hidemoneybox
	hidecoinsbox 0, 5
	release
	end

MauvilleCity_GameCorner_EventScript_SlotMachine::
	checkitem ITEM_COIN_CASE
	goto_if_eq VAR_RESULT, FALSE, MauvilleCity_GameCorner_EventScript_SlotMachineNoCoinCase
	msgbox MauvilleCity_GameCorner_Text_SlotMachineWantToPlay, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, MauvilleCity_GameCorner_EventScript_DontPlaySlotMachine
	setfieldeffectargument 0, LOCALID_PLAYER
	setfieldeffectargument 1, MAP_GROUP(MAP_MAUVILLE_CITY_GAME_CORNER)
	setfieldeffectargument 2, MAP_NUM(MAP_MAUVILLE_CITY_GAME_CORNER)
	dofieldeffect FLDEFF_SMILEY_FACE_ICON
	waitfieldeffect FLDEFF_SMILEY_FACE_ICON
	specialvar VAR_RESULT, GetRandomSlotMachineId
	playslotmachine VAR_RESULT
	releaseall
	end

MauvilleCity_GameCorner_EventScript_DontPlaySlotMachine::
	releaseall
	end

MauvilleCity_GameCorner_EventScript_SlotMachineNoCoinCase::
	msgbox MauvilleCity_GameCorner_Text_SlotMachineNeedCoinCase, MSGBOX_DEFAULT
	releaseall
	end

MauvilleCity_GameCorner_EventScript_SlotMachine0::
	lockall
	setvar VAR_0x8004, 0
	goto MauvilleCity_GameCorner_EventScript_SlotMachine
	end

MauvilleCity_GameCorner_EventScript_SlotMachine1::
	lockall
	setvar VAR_0x8004, 1
	goto MauvilleCity_GameCorner_EventScript_SlotMachine
	end

MauvilleCity_GameCorner_EventScript_SlotMachine2::
	lockall
	setvar VAR_0x8004, 2
	goto MauvilleCity_GameCorner_EventScript_SlotMachine
	end

MauvilleCity_GameCorner_EventScript_SlotMachine3::
	lockall
	setvar VAR_0x8004, 3
	goto MauvilleCity_GameCorner_EventScript_SlotMachine
	end

MauvilleCity_GameCorner_EventScript_SlotMachine4::
	lockall
	setvar VAR_0x8004, 4
	goto MauvilleCity_GameCorner_EventScript_SlotMachine
	end

MauvilleCity_GameCorner_EventScript_SlotMachine5::
	lockall
	setvar VAR_0x8004, 5
	goto MauvilleCity_GameCorner_EventScript_SlotMachine
	end

MauvilleCity_GameCorner_EventScript_SlotMachine6::
	lockall
	setvar VAR_0x8004, 6
	goto MauvilleCity_GameCorner_EventScript_SlotMachine
	end

MauvilleCity_GameCorner_EventScript_SlotMachine7::
	lockall
	setvar VAR_0x8004, 7
	goto MauvilleCity_GameCorner_EventScript_SlotMachine
	end

MauvilleCity_GameCorner_EventScript_SlotMachine8::
	lockall
	setvar VAR_0x8004, 8
	goto MauvilleCity_GameCorner_EventScript_SlotMachine
	end

MauvilleCity_GameCorner_EventScript_SlotMachine9::
	lockall
	setvar VAR_0x8004, 9
	goto MauvilleCity_GameCorner_EventScript_SlotMachine
	end

MauvilleCity_GameCorner_EventScript_SlotMachine10::
	lockall
	setvar VAR_0x8004, 10
	goto MauvilleCity_GameCorner_EventScript_SlotMachine
	end

MauvilleCity_GameCorner_EventScript_SlotMachine11::
	lockall
	setvar VAR_0x8004, 11
	goto MauvilleCity_GameCorner_EventScript_SlotMachine
	end

MauvilleCity_GameCorner_EventScript_SlotMachineExtra0::
	lockall
	setvar VAR_0x8004, 12
	goto MauvilleCity_GameCorner_EventScript_SlotMachine
	end

MauvilleCity_GameCorner_EventScript_SlotMachineExtra1::
	lockall
	setvar VAR_0x8004, 13
	goto MauvilleCity_GameCorner_EventScript_SlotMachine
	end

MauvilleCity_GameCorner_EventScript_SlotMachineExtra2::
	lockall
	setvar VAR_0x8004, 14
	goto MauvilleCity_GameCorner_EventScript_SlotMachine
	end

MauvilleCity_GameCorner_EventScript_SlotMachineExtra3::
	lockall
	setvar VAR_0x8004, 15
	goto MauvilleCity_GameCorner_EventScript_SlotMachine
	end

MauvilleCity_GameCorner_Text_SlotMachineWantToPlay:
	.string "Want to play the slot machine?$"

MauvilleCity_GameCorner_Text_SlotMachineNeedCoinCase:
	.string "You need a COIN CASE to play the\n"
	.string "slot machine.$"
