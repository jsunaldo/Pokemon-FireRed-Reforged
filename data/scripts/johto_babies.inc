@ v3 babies + canon gifts (branch v3-babies).
@ Tyrogue (Karate King Kiyo), Eevee (Bill), Porygon (Goldenrod Game Corner prize), Route 36 Sudowoodo tree
@ with the Goldenrod flower shop's SQUIRTBOTTLE (ITEM_WAILMER_PAIL stands in; no badge needed).
@ Every gift goes through Randomizer_PreviewGift + givemon, the same pattern as the Dojo and the Celadon prize room.

@ call JohtoGift_GiveMon with VAR_TEMP_1 = vanilla species, VAR_TEMP_2 = level (10 or 25 only; add a branch for any new level).
@ Returns VAR_RESULT = TRUE when the mon was given (party or PC), FALSE when there was no room.
JohtoGift_GiveMon::
	copyvar VAR_0x8004, VAR_TEMP_1
	special Randomizer_PreviewGift
	@ givemon's level is a literal byte (passing VAR_TEMP_2 gave every gift Lv 2), so branch per level.
	goto_if_eq VAR_TEMP_2, 25, JohtoGift_GiveLv25
	goto_if_eq VAR_TEMP_2, 15, JohtoGift_GiveLv15
	givemon VAR_TEMP_1, 10
	goto JohtoGift_Given
JohtoGift_GiveLv25::
	givemon VAR_TEMP_1, 25
	goto JohtoGift_Given
JohtoGift_GiveLv15::
	givemon VAR_TEMP_1, 15
JohtoGift_Given::
	copyvar VAR_0x8005, VAR_RESULT
	goto_if_eq VAR_0x8005, 2, JohtoGift_NoRoom
	copyvar VAR_TEMP_1, VAR_0x8004
	bufferspeciesname STR_VAR_1, VAR_TEMP_1
	playfanfare MUS_LEVEL_UP
	message Text_PlayerObtainedTheMon
	waitmessage
	waitfanfare
	waitbuttonpress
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

@ ---------------------------------------------------------------- Goldenrod: Bill's house (v3: no gift, just news)
@ Bill no longer gives an EEVEE (FLAG_JOHTO_GOT_EEVEE stays defined, unused); wild EEVEE live on Route 37.
GoldenrodCity_BillsHouse_EventScript_Bill::
	lock
	faceplayer
	msgbox GoldenrodCity_BillsHouse_Text_BillNews, MSGBOX_DEFAULT
	release
	end

GoldenrodCity_BillsHouse_Text_BillNews:
	.string "BILL: Well, if it isn't {PLAYER}!\n"
	.string "Long way from CERULEAN, huh?\p"
	.string "I'm home in GOLDENROD visiting\n"
	.string "my family. Thanks again for the\l"
	.string "help with that SEVII network job.\p"
	.string "Oh, and I linked the PC STORAGE\n"
	.string "SYSTEM between KANTO and JOHTO.\p"
	.string "Your BOXES work in both regions\n"
	.string "now. Pretty neat, huh?\p"
	.string "Here's a tip, too. Wild EEVEE\n"
	.string "have been seen around ROUTE 37,\l"
	.string "up near ECRUTEAK CITY.\p"
	.string "That's the KIMONO GIRLS' town.\n"
	.string "Keep an eye on the tall grass!$"

@ ---------------------------------------------------------------- Goldenrod Game Corner: Porygon prize
GoldenrodCity_GameCorner_EventScript_PrizeClerk::
	lock
	faceplayer
	checkitem ITEM_COIN_CASE
	goto_if_eq VAR_RESULT, FALSE, GoldenrodCity_GameCorner_EventScript_NeedCoinCase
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
	msgbox GoldenrodCity_FlowerShop_Text_GiveCan, MSGBOX_DEFAULT
	giveitem ITEM_WAILMER_PAIL
	goto_if_eq VAR_RESULT, FALSE, GoldenrodCity_FlowerShop_EventScript_OwnerEnd
	setflag FLAG_JOHTO_GOT_WATERING_CAN
	goto GoldenrodCity_FlowerShop_EventScript_OwnerEnd

GoldenrodCity_FlowerShop_EventScript_OwnerHasCan::
	msgbox GoldenrodCity_FlowerShop_Text_HasCan, MSGBOX_DEFAULT
	goto GoldenrodCity_FlowerShop_EventScript_OwnerEnd

GoldenrodCity_FlowerShop_EventScript_OwnerAfter::
	msgbox GoldenrodCity_FlowerShop_Text_After, MSGBOX_DEFAULT
GoldenrodCity_FlowerShop_EventScript_OwnerEnd::
	release
	end

GoldenrodCity_FlowerShop_Text_GiveCan:
	.string "Apparently, there is an odd tree\n"
	.string "on ROUTE 36. They say it dances\l"
	.string "when you water it.\p"
	.string "This is a flower shop, so we do\n"
	.string "have watering cans.\p"
	.string "You look like a capable trainer.\n"
	.string "Take this SQUIRTBOTTLE, our best\l"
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

@ ---------------------------------------------------------------- Route 34: Day-Care Man -> one-time Togepi egg, then the shared Day Care flow
@ giveegg already runs through the randomizer's gift mapping (ScriptGiveEgg). Needs a free party slot.
@ After the gift (or a "no" / full party) he behaves as the normal old man: egg pickup and "how are they
@ doing" come from the Four Island script (FourIsland_EventScript_DaycareMan), the same shared daycare data.
Route34_EventScript_DayCareMan::
	lock
	faceplayer
	goto_if_set FLAG_JOHTO_GOT_TOGEPI_EGG, Route34_EventScript_DayCareManNormal
	msgbox Route34_Text_DayCareManIntro, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Route34_EventScript_DayCareManNo
	getpartysize
	goto_if_eq VAR_RESULT, PARTY_SIZE, Route34_EventScript_DayCareManFull
	giveegg SPECIES_TOGEPI
	setflag FLAG_JOHTO_GOT_TOGEPI_EGG
	textcolor NPC_TEXT_COLOR_NEUTRAL
	playfanfare MUS_LEVEL_UP
	message Route34_Text_ReceivedEgg
	waitmessage
	waitfanfare
	waitbuttonpress
	call EventScript_RestorePrevTextColor
	msgbox Route34_Text_DayCareManGave, MSGBOX_DEFAULT
	goto Route34_EventScript_DayCareManCheckEgg

Route34_EventScript_DayCareManNo::
	msgbox Route34_Text_DayCareManNo, MSGBOX_DEFAULT
	goto Route34_EventScript_DayCareManCheckEgg

Route34_EventScript_DayCareManFull::
	msgbox Route34_Text_DayCareManFull, MSGBOX_DEFAULT
	goto Route34_EventScript_DayCareManCheckEgg

@ Never let the gift talk swallow a waiting Day Care egg: if one is waiting, go straight to the shared flow.
Route34_EventScript_DayCareManCheckEgg::
	specialvar VAR_RESULT, GetDaycareState
	goto_if_eq VAR_RESULT, DAYCARE_EGG_WAITING, Route34_EventScript_DayCareManNormal
	release
	end

Route34_EventScript_DayCareManNormal::
	goto FourIsland_EventScript_DaycareMan
	end

Route34_Text_DayCareManIntro:
	.string "Welcome to the DAY-CARE!\n"
	.string "My wife and I raise POKéMON for\l"
	.string "TRAINERS.\p"
	.string "We ended up with a spare EGG that\n"
	.string "nobody ever came back for.\p"
	.string "You look like you'd raise one\n"
	.string "right.\p"
	.string "Would you take a TOGEPI EGG?$"

Route34_Text_ReceivedEgg:
	.string "{PLAYER} received an EGG\n"
	.string "from the DAY-CARE MAN!$"

Route34_Text_DayCareManGave:
	.string "Keep it with you and keep\n"
	.string "walking. It'll hatch in time.\p"
	.string "It's brought us a lot of joy.\n"
	.string "Take good care of it!$"

Route34_Text_DayCareManNo:
	.string "Oh, that's a shame. Come find\n"
	.string "me if you change your mind.$"

Route34_Text_DayCareManFull:
	.string "Your party is full. Come back\n"
	.string "when there's room for an EGG.$"
