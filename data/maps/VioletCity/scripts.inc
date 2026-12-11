VioletCity_MapScripts::
	.byte 0

VioletCity_EventScript_GymSign::
	msgbox VioletCity_Text_GymSign, MSGBOX_SIGN
	end

VioletCity_Text_GymSign:
	.string "VIOLET CITY\n"
	.string "POKéMON GYM\l"
	.string "LEADER: FALKNER\p"
	.string "The Elegant Master of Flying\n"
	.string "POKéMON$"

@ ---- v3-npc ambient NPCs (tools_hns/npc/specs) BEGIN ----
VioletCity_EventScript_Lass::
	msgbox VioletCity_Text_Lass, MSGBOX_NPC
	end

VioletCity_Text_Lass:
	.string "Ghosts are rumored to appear\n"
	.string "in SPROUT TOWER.\p"
	.string "Normal-type moves can't touch\n"
	.string "them, so bring something else.$"

VioletCity_EventScript_Boy::
	msgbox VioletCity_Text_Boy, MSGBOX_NPC
	end

VioletCity_Text_Boy:
	.string "Hey, you're a POKéMON trainer?\p"
	.string "If you head to the ACADEMY,\n"
	.string "you might learn something new!$"

VioletCity_EventScript_Gramps::
	msgbox VioletCity_Text_Gramps, MSGBOX_NPC
	end

VioletCity_Text_Gramps:
	.string "FALKNER, from the VIOLET\n"
	.string "POKéMON GYM, is a fine trainer!\p"
	.string "He inherited his father's gym\n"
	.string "and has done a great job with\l"
	.string "it.$"

VioletCity_EventScript_Youngster::
	lock
	faceplayer
	goto_if_unset FLAG_JOHTO_SUDOWOODO_GONE, VioletCity_EventScript_Youngster_Post
	msgbox VioletCity_Text_Youngster_Pre, MSGBOX_DEFAULT
	release
	end

VioletCity_EventScript_Youngster_Post::
	msgbox VioletCity_Text_Youngster, MSGBOX_DEFAULT
	release
	end

VioletCity_Text_Youngster:
	.string "I saw a wiggly tree up ahead!\p"
	.string "If you touch it, it squirms\n"
	.string "and dances! Cool!$"

VioletCity_Text_Youngster_Pre:
	.string "The wiggly tree up ahead is gone!\p"
	.string "I guess it was a POKéMON all along.$"

VioletCity_EventScript_FollowerYoungster::
	msgbox VioletCity_Text_FollowerYoungster, MSGBOX_NPC
	end

VioletCity_Text_FollowerYoungster:
	.string "Your POKéMON walks with you\n"
	.string "everywhere, even inside buildings\p"
	.string "and caves!\n"
	.string "Mine never leaves my side.$"

VioletCity_EventScript_Juggler::
	lock
	faceplayer
	call VioletCity_EventScript_Juggler_GetShards
	goto_if_eq VAR_TEMP_1, 0, VioletCity_EventScript_Juggler_NoShards
	msgbox VioletCity_Text_Juggler_WhichShard, MSGBOX_DEFAULT
	goto VioletCity_EventScript_Juggler_ShowOptions

VioletCity_EventScript_Juggler_NoShards::
	msgbox VioletCity_Text_Juggler_Intro, MSGBOX_DEFAULT
	release
	end

VioletCity_EventScript_Juggler_GetShards::
	setvar VAR_TEMP_1, 0
	checkitem ITEM_RED_SHARD
	call_if_eq VAR_RESULT, TRUE, VioletCity_EventScript_Juggler_HasRedShard
	checkitem ITEM_YELLOW_SHARD
	call_if_eq VAR_RESULT, TRUE, VioletCity_EventScript_Juggler_HasYellowShard
	checkitem ITEM_BLUE_SHARD
	call_if_eq VAR_RESULT, TRUE, VioletCity_EventScript_Juggler_HasBlueShard
	checkitem ITEM_GREEN_SHARD
	call_if_eq VAR_RESULT, TRUE, VioletCity_EventScript_Juggler_HasGreenShard
	return

VioletCity_EventScript_Juggler_HasRedShard::
	addvar VAR_TEMP_1, 1
	return

VioletCity_EventScript_Juggler_HasYellowShard::
	addvar VAR_TEMP_1, 2
	return

VioletCity_EventScript_Juggler_HasBlueShard::
	addvar VAR_TEMP_1, 4
	return

VioletCity_EventScript_Juggler_HasGreenShard::
	addvar VAR_TEMP_1, 8
	return

VioletCity_EventScript_Juggler_ShowOptions::
	switch VAR_TEMP_1
	case 1, VioletCity_EventScript_Juggler_OptionsR
	case 2, VioletCity_EventScript_Juggler_OptionsY
	case 3, VioletCity_EventScript_Juggler_OptionsRY
	case 4, VioletCity_EventScript_Juggler_OptionsB
	case 5, VioletCity_EventScript_Juggler_OptionsRB
	case 6, VioletCity_EventScript_Juggler_OptionsYB
	case 7, VioletCity_EventScript_Juggler_OptionsRYB
	case 8, VioletCity_EventScript_Juggler_OptionsG
	case 9, VioletCity_EventScript_Juggler_OptionsRG
	case 10, VioletCity_EventScript_Juggler_OptionsYG
	case 11, VioletCity_EventScript_Juggler_OptionsRYG
	case 12, VioletCity_EventScript_Juggler_OptionsBG
	case 13, VioletCity_EventScript_Juggler_OptionsRBG
	case 14, VioletCity_EventScript_Juggler_OptionsYBG
	case 15, VioletCity_EventScript_Juggler_OptionsRYBG
	end

VioletCity_EventScript_Juggler_OptionsR::
	multichoice 0, 0, MULTICHOICE_SHARDS_R, FALSE
	switch VAR_RESULT
	case 0, VioletCity_EventScript_Juggler_TradeRedShard
	case 1, VioletCity_EventScript_Juggler_Decline
	goto VioletCity_EventScript_Juggler_Decline
	end

VioletCity_EventScript_Juggler_OptionsY::
	multichoice 0, 0, MULTICHOICE_SHARDS_Y, FALSE
	switch VAR_RESULT
	case 0, VioletCity_EventScript_Juggler_TradeYellowShard
	case 1, VioletCity_EventScript_Juggler_Decline
	goto VioletCity_EventScript_Juggler_Decline
	end

VioletCity_EventScript_Juggler_OptionsRY::
	multichoice 0, 0, MULTICHOICE_SHARDS_RY, FALSE
	switch VAR_RESULT
	case 0, VioletCity_EventScript_Juggler_TradeRedShard
	case 1, VioletCity_EventScript_Juggler_TradeYellowShard
	case 2, VioletCity_EventScript_Juggler_Decline
	goto VioletCity_EventScript_Juggler_Decline
	end

VioletCity_EventScript_Juggler_OptionsB::
	multichoice 0, 0, MULTICHOICE_SHARDS_B, FALSE
	switch VAR_RESULT
	case 0, VioletCity_EventScript_Juggler_TradeBlueShard
	case 1, VioletCity_EventScript_Juggler_Decline
	goto VioletCity_EventScript_Juggler_Decline
	end

VioletCity_EventScript_Juggler_OptionsRB::
	multichoice 0, 0, MULTICHOICE_SHARDS_RB, FALSE
	switch VAR_RESULT
	case 0, VioletCity_EventScript_Juggler_TradeRedShard
	case 1, VioletCity_EventScript_Juggler_TradeBlueShard
	case 2, VioletCity_EventScript_Juggler_Decline
	goto VioletCity_EventScript_Juggler_Decline
	end

VioletCity_EventScript_Juggler_OptionsYB::
	multichoice 0, 0, MULTICHOICE_SHARDS_YB, FALSE
	switch VAR_RESULT
	case 0, VioletCity_EventScript_Juggler_TradeYellowShard
	case 1, VioletCity_EventScript_Juggler_TradeBlueShard
	case 2, VioletCity_EventScript_Juggler_Decline
	goto VioletCity_EventScript_Juggler_Decline
	end

VioletCity_EventScript_Juggler_OptionsRYB::
	multichoice 0, 0, MULTICHOICE_SHARDS_RYB, FALSE
	switch VAR_RESULT
	case 0, VioletCity_EventScript_Juggler_TradeRedShard
	case 1, VioletCity_EventScript_Juggler_TradeYellowShard
	case 2, VioletCity_EventScript_Juggler_TradeBlueShard
	case 3, VioletCity_EventScript_Juggler_Decline
	goto VioletCity_EventScript_Juggler_Decline
	end

VioletCity_EventScript_Juggler_OptionsG::
	multichoice 0, 0, MULTICHOICE_SHARDS_G, FALSE
	switch VAR_RESULT
	case 0, VioletCity_EventScript_Juggler_TradeGreenShard
	case 1, VioletCity_EventScript_Juggler_Decline
	goto VioletCity_EventScript_Juggler_Decline
	end

VioletCity_EventScript_Juggler_OptionsRG::
	multichoice 0, 0, MULTICHOICE_SHARDS_RG, FALSE
	switch VAR_RESULT
	case 0, VioletCity_EventScript_Juggler_TradeRedShard
	case 1, VioletCity_EventScript_Juggler_TradeGreenShard
	case 2, VioletCity_EventScript_Juggler_Decline
	goto VioletCity_EventScript_Juggler_Decline
	end

VioletCity_EventScript_Juggler_OptionsYG::
	multichoice 0, 0, MULTICHOICE_SHARDS_YG, FALSE
	switch VAR_RESULT
	case 0, VioletCity_EventScript_Juggler_TradeYellowShard
	case 1, VioletCity_EventScript_Juggler_TradeGreenShard
	case 2, VioletCity_EventScript_Juggler_Decline
	goto VioletCity_EventScript_Juggler_Decline
	end

VioletCity_EventScript_Juggler_OptionsRYG::
	multichoice 0, 0, MULTICHOICE_SHARDS_RYG, FALSE
	switch VAR_RESULT
	case 0, VioletCity_EventScript_Juggler_TradeRedShard
	case 1, VioletCity_EventScript_Juggler_TradeYellowShard
	case 2, VioletCity_EventScript_Juggler_TradeGreenShard
	case 3, VioletCity_EventScript_Juggler_Decline
	goto VioletCity_EventScript_Juggler_Decline
	end

VioletCity_EventScript_Juggler_OptionsBG::
	multichoice 0, 0, MULTICHOICE_SHARDS_BG, FALSE
	switch VAR_RESULT
	case 0, VioletCity_EventScript_Juggler_TradeBlueShard
	case 1, VioletCity_EventScript_Juggler_TradeGreenShard
	case 2, VioletCity_EventScript_Juggler_Decline
	goto VioletCity_EventScript_Juggler_Decline
	end

VioletCity_EventScript_Juggler_OptionsRBG::
	multichoice 0, 0, MULTICHOICE_SHARDS_RBG, FALSE
	switch VAR_RESULT
	case 0, VioletCity_EventScript_Juggler_TradeRedShard
	case 1, VioletCity_EventScript_Juggler_TradeBlueShard
	case 2, VioletCity_EventScript_Juggler_TradeGreenShard
	case 3, VioletCity_EventScript_Juggler_Decline
	goto VioletCity_EventScript_Juggler_Decline
	end

VioletCity_EventScript_Juggler_OptionsYBG::
	multichoice 0, 0, MULTICHOICE_SHARDS_YBG, FALSE
	switch VAR_RESULT
	case 0, VioletCity_EventScript_Juggler_TradeYellowShard
	case 1, VioletCity_EventScript_Juggler_TradeBlueShard
	case 2, VioletCity_EventScript_Juggler_TradeGreenShard
	case 3, VioletCity_EventScript_Juggler_Decline
	goto VioletCity_EventScript_Juggler_Decline
	end

VioletCity_EventScript_Juggler_OptionsRYBG::
	multichoice 0, 0, MULTICHOICE_SHARDS_RYBG, FALSE
	switch VAR_RESULT
	case 0, VioletCity_EventScript_Juggler_TradeRedShard
	case 1, VioletCity_EventScript_Juggler_TradeYellowShard
	case 2, VioletCity_EventScript_Juggler_TradeBlueShard
	case 3, VioletCity_EventScript_Juggler_TradeGreenShard
	case 4, VioletCity_EventScript_Juggler_Decline
	goto VioletCity_EventScript_Juggler_Decline
	end

VioletCity_EventScript_Juggler_TradeRedShard::
	setvar VAR_0x8008, ITEM_RED_SHARD
	setvar VAR_0x8009, ITEM_CHERI_BERRY
	setvar VAR_0x800A, ITEM_PECHA_BERRY
	setvar VAR_0x800B, ITEM_LEPPA_BERRY
	goto VioletCity_EventScript_Juggler_TryTrade

VioletCity_EventScript_Juggler_TradeYellowShard::
	setvar VAR_0x8008, ITEM_YELLOW_SHARD
	setvar VAR_0x8009, ITEM_ASPEAR_BERRY
	setvar VAR_0x800A, ITEM_SITRUS_BERRY
	setvar VAR_0x800B, ITEM_IAPAPA_BERRY
	goto VioletCity_EventScript_Juggler_TryTrade

VioletCity_EventScript_Juggler_TradeBlueShard::
	setvar VAR_0x8008, ITEM_BLUE_SHARD
	setvar VAR_0x8009, ITEM_ORAN_BERRY
	setvar VAR_0x800A, ITEM_CHESTO_BERRY
	setvar VAR_0x800B, ITEM_WIKI_BERRY
	goto VioletCity_EventScript_Juggler_TryTrade

VioletCity_EventScript_Juggler_TradeGreenShard::
	setvar VAR_0x8008, ITEM_GREEN_SHARD
	setvar VAR_0x8009, ITEM_RAWST_BERRY
	setvar VAR_0x800A, ITEM_LUM_BERRY
	setvar VAR_0x800B, ITEM_AGUAV_BERRY
	goto VioletCity_EventScript_Juggler_TryTrade

VioletCity_EventScript_Juggler_TryTrade::
	bufferitemname STR_VAR_1, VAR_0x8009
	bufferitemname STR_VAR_2, VAR_0x800A
	bufferitemname STR_VAR_3, VAR_0x800B
	msgbox VioletCity_Text_Juggler_Offer, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, VioletCity_EventScript_Juggler_Decline
	removeitem VAR_0x8008, 1
	additem VAR_0x8009, 1
	goto_if_eq VAR_RESULT, FALSE, VioletCity_EventScript_Juggler_BagFull1
	additem VAR_0x800A, 1
	goto_if_eq VAR_RESULT, FALSE, VioletCity_EventScript_Juggler_BagFull2
	additem VAR_0x800B, 1
	goto_if_eq VAR_RESULT, FALSE, VioletCity_EventScript_Juggler_BagFull3
	playfanfare MUS_OBTAIN_ITEM
	msgbox VioletCity_Text_Juggler_Received, MSGBOX_DEFAULT
	waitfanfare
	call VioletCity_EventScript_Juggler_GetShards
	goto_if_eq VAR_TEMP_1, 0, VioletCity_EventScript_Juggler_Done
	msgbox VioletCity_Text_Juggler_More, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, YES, VioletCity_EventScript_Juggler_ShowOptions
	goto VioletCity_EventScript_Juggler_Decline

@ Not enough BAG room for all three: undo what was added and hand the SHARD back.
VioletCity_EventScript_Juggler_BagFull3::
	removeitem VAR_0x800A, 1
VioletCity_EventScript_Juggler_BagFull2::
	removeitem VAR_0x8009, 1
VioletCity_EventScript_Juggler_BagFull1::
	additem VAR_0x8008, 1
	msgbox VioletCity_Text_Juggler_BagFull, MSGBOX_DEFAULT
	release
	end

VioletCity_EventScript_Juggler_Done::
	msgbox VioletCity_Text_Juggler_Done, MSGBOX_DEFAULT
	release
	end

VioletCity_EventScript_Juggler_Decline::
	msgbox VioletCity_Text_Juggler_Decline, MSGBOX_DEFAULT
	release
	end

VioletCity_Text_Juggler_Intro:
	.string "SHARD de BERRY! SHARD de BERRY!\n"
	.string "Yah, yah! I trade BERRY for a SHARD.\p"
	.string "If ya bring me a SHARD, I will\n"
	.string "give ya three BERRIES, yah.$"

VioletCity_Text_Juggler_WhichShard:
	.string "SHARD de BERRY! Yah, yah!\n"
	.string "Which SHARD will ya trade?$"

VioletCity_Text_Juggler_Offer:
	.string "I'll give ya {STR_VAR_1},\n"
	.string "{STR_VAR_2} and {STR_VAR_3}\p"
	.string "for dat SHARD, yah.\n"
	.string "Is it a deal?$"

VioletCity_Text_Juggler_Received:
	.string "{PLAYER} received {STR_VAR_1},\n"
	.string "{STR_VAR_2} and {STR_VAR_3}!$"

VioletCity_Text_Juggler_More:
	.string "More SHARDS to trade for\n"
	.string "de BERRIES?$"

VioletCity_Text_Juggler_Done:
	.string "Thank ya, yah! Come back when ya\n"
	.string "find more SHARDS, yah.$"

VioletCity_Text_Juggler_Decline:
	.string "Yah, yah! Come back when ya've\n"
	.string "changed ya mind, yah.$"

VioletCity_Text_Juggler_BagFull:
	.string "Ya BAG is too full for de BERRIES,\n"
	.string "yah.\p"
	.string "Make some room and come back.\n"
	.string "I keep ya SHARD safe, yah.$"
@ ---- v3-npc END ----

VioletCity_EventScript_TownSign::
	msgbox VioletCity_Text_TownSign, MSGBOX_SIGN
	end

VioletCity_Text_TownSign:
	.string "VIOLET CITY\p"
	.string "The City of\n"
	.string "Nostalgic Scents$"

VioletCity_EventScript_SproutTowerSign::
	msgbox VioletCity_Text_SproutTowerSign, MSGBOX_SIGN
	end

VioletCity_Text_SproutTowerSign:
	.string "SPROUT TOWER\p"
	.string "Experience the\n"
	.string "Way of POKéMON$"

VioletCity_EventScript_AcademySign::
	msgbox VioletCity_Text_AcademySign, MSGBOX_SIGN
	end

VioletCity_Text_AcademySign:
	.string "EARL'S POKéMON\n"
	.string "ACADEMY$"
