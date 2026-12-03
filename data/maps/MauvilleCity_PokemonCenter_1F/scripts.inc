MauvilleCity_PokemonCenter_1F_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, MauvilleCity_PokemonCenter_1F_OnTransition
	.byte 0

MauvilleCity_PokemonCenter_1F_OnTransition:
	setrespawn HEAL_LOCATION_HOENN_MAUVILLE
	end

MauvilleCity_PokemonCenter_1F_EventScript_Nurse::
	lock
	faceplayer
	call EventScript_PkmnCenterNurse
	release
	end

MauvilleCity_PokemonCenter_1F_EventScript_Woman1::
	lock
	faceplayer
	goto_if_set FLAG_HR2_TRADE_SNORUNT, MauvilleCity_PokemonCenter_1F_EventScript_TradeCompleted
	setvar VAR_0x8008, INGAME_TRADE_SNORUNT
	call EventScript_GetInGameTradeSpeciesInfo
	msgbox MauvilleCity_PokemonCenter_1F_Text_YouWillTradeWontYou, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, MauvilleCity_PokemonCenter_1F_EventScript_DeclinePokemonTrade
	call EventScript_ChooseMonForInGameTrade
	goto_if_ge VAR_0x8004, PARTY_SIZE, MauvilleCity_PokemonCenter_1F_EventScript_DeclinePokemonTrade
	call EventScript_GetInGameTradeSpecies
	goto_if_ne VAR_RESULT, VAR_0x8009, MauvilleCity_PokemonCenter_1F_EventScript_NotRequestedMon
	call EventScript_DoInGameTrade
	bufferspeciesname STR_VAR_1, VAR_0x8009
	msgbox MauvilleCity_PokemonCenter_1F_Text_MonYouTakeCare, MSGBOX_DEFAULT
	setflag FLAG_HR2_TRADE_SNORUNT
	release
	end

MauvilleCity_PokemonCenter_1F_EventScript_Woman2::
	msgbox MauvilleCity_PokemonCenter_1F_Text_MyDataUpdatedFromRecordCorner, MSGBOX_NPC
	end

MauvilleCity_PokemonCenter_1F_EventScript_Youngster::
	msgbox MauvilleCity_PokemonCenter_1F_Text_RecordCornerSoundsFun, MSGBOX_NPC
	end

MauvilleCity_PokemonCenter_1F_Text_MyDataUpdatedFromRecordCorner:
	.string "When I accessed the RECORD CORNER,\n"
	.string "the data for what's hot in DEWFORD\l"
	.string "got updated.\p"
	.string "Now that bit of data is the same\n"
	.string "as my friend's!$"

MauvilleCity_PokemonCenter_1F_Text_RecordCornerSoundsFun:
	.string "A RECORD CORNER opened upstairs in\n"
	.string "the POKéMON CENTER.\p"
	.string "I don't know what it's about, but it\n"
	.string "sounds fun. I'll go check it out!$"

MauvilleCity_PokemonCenter_1F_Text_Woman1:
	.string "I love SNORUNT. They're so lively!\p"
	.string "I keep one at home. It never sits\n"
	.string "still.$"

MauvilleCity_PokemonCenter_1F_EventScript_NotRequestedMon::
	bufferspeciesname STR_VAR_1, VAR_0x8009
	msgbox MauvilleCity_PokemonCenter_1F_Text_ThisIsntAMon, MSGBOX_DEFAULT
	release
	end

MauvilleCity_PokemonCenter_1F_Text_ThisIsntAMon:
	.string "Hm? Wait a moment… That's not the\n"
	.string "{STR_VAR_1} I was hoping for!\p"
	.string "Are you teasing me?$"

MauvilleCity_PokemonCenter_1F_EventScript_TradeCompleted::
	msgbox MauvilleCity_PokemonCenter_1F_Text_ThrilledToSeeNewPlaces, MSGBOX_DEFAULT
	release
	end

MauvilleCity_PokemonCenter_1F_Text_ThrilledToSeeNewPlaces:
	.string "I know NIPPY will be thrilled to\n"
	.string "see new places! With a bit of\l"
	.string "training, I bet it'll become a real\n"
	.string "star!$"

MauvilleCity_PokemonCenter_1F_Text_MonYouTakeCare:
	.string "Take good care of NIPPY, okay?\p"
	.string "It's a bit shy at first, but it\n"
	.string "warms up quickly!$"

MauvilleCity_PokemonCenter_1F_Text_YouWillTradeWontYou:
	.string "Oh! You have a {STR_VAR_1},\n"
	.string "don't you?\p"
	.string "They're so lively! Would you be\n"
	.string "willing to trade it for my\l"
	.string "{STR_VAR_2}?\p"
	.string "It's quite the unique POKéMON!$"

MauvilleCity_PokemonCenter_1F_EventScript_DeclinePokemonTrade::
	msgbox MauvilleCity_PokemonCenter_1F_Text_YouWontTradeMe, MSGBOX_DEFAULT
	release
	end

MauvilleCity_PokemonCenter_1F_Text_YouWontTradeMe:
	.string "Oh, you don't want to trade?\p"
	.string "That's alright, but if you change\n"
	.string "your mind, I'd love to find a good\l"
	.string "partner for my SNORUNT!$"
