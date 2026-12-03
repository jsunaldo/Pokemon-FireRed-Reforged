SlateportCity_MapScripts::
	.byte 0

SlateportCity_EventScript_FatMan::
	msgbox SlateportCity_Text_FatMan, MSGBOX_NPC
	end

SlateportCity_EventScript_Man1::
	msgbox SlateportCity_Text_Man1, MSGBOX_NPC
	end

SlateportCity_EventScript_RichBoy::
	msgbox SlateportCity_Text_RichBoy, MSGBOX_NPC
	end

SlateportCity_EventScript_Woman1::
	msgbox SlateportCity_Text_Woman1, MSGBOX_NPC
	end

SlateportCity_EventScript_Cook::
	msgbox SlateportCity_Text_Cook, MSGBOX_NPC
	end

SlateportCity_EventScript_OldWoman::
	msgbox SlateportCity_Text_OldWoman, MSGBOX_NPC
	end

SlateportCity_EventScript_Girl::
	msgbox SlateportCity_Text_Girl, MSGBOX_NPC
	end

SlateportCity_EventScript_Sailor1::
	msgbox SlateportCity_Text_SeaIsSoWet, MSGBOX_NPC
	end

SlateportCity_EventScript_Sailor2::
	msgbox SlateportCity_Text_SinkOldBoats, MSGBOX_NPC
	end

SlateportCity_EventScript_PokefanF::
	msgbox SlateportCity_Text_BuyTooMuch, MSGBOX_NPC
	end

SlateportCity_EventScript_Man2::
	msgbox SlateportCity_Text_BattleTentBuiltRecently, MSGBOX_NPC
	end

SlateportCity_EventScript_Maniac::
	msgbox SlateportCity_Text_Maniac, MSGBOX_NPC
	end

SlateportCity_EventScript_Woman2::
	msgbox SlateportCity_Text_CantChangeTradeMonName, MSGBOX_NPC
	end

SlateportCity_EventScript_DecorClerk::
	msgbox SlateportCity_Text_DecorClerk, MSGBOX_NPC
	end

SlateportCity_EventScript_DollClerk::
	msgbox SlateportCity_Text_DollClerk, MSGBOX_NPC
	end

SlateportCity_EventScript_Man3::
	msgbox SlateportCity_Text_WonderIfLighthouseStartlesPokemon, MSGBOX_NPC
	end

SlateportCity_EventScript_EffortRibbonWoman::
	msgbox SlateportCity_Text_EffortRibbonWoman, MSGBOX_NPC
	end

SlateportCity_EventScript_EnergyGuru::
	lock
	faceplayer
	message SlateportCity_Text_EnergyGuruSell
	waitmessage
	pokemart SlateportCity_Pokemart_EnergyGuru
	msgbox SlateportCity_Text_EnergyGuruBye
	release
	end
	.align 2
SlateportCity_Pokemart_EnergyGuru::
	.2byte ITEM_PROTEIN
	.2byte ITEM_IRON
	.2byte ITEM_CARBOS
	.2byte ITEM_ZINC
	.2byte ITEM_CALCIUM
	.2byte ITEM_HP_UP
	.2byte ITEM_NONE
SlateportCity_Text_EnergyGuruSell:
	.string "I'm the ENERGY GURU! I'll go for it\n"
	.string "and sell you what you need!$"
SlateportCity_Text_EnergyGuruBye:
	.string "Go for it, CHAMPION!$"

SlateportCity_EventScript_BerryPowderClerk::
	msgbox SlateportCity_Text_BerryPowderClerk, MSGBOX_NPC
	end

SlateportCity_EventScript_NameRatersHouseSign::
	msgbox SlateportCity_Text_NameRatersHouseSign, MSGBOX_SIGN
	end

SlateportCity_EventScript_SignStub4::
	msgbox SlateportCity_Text_SignStub4, MSGBOX_SIGN
	end

SlateportCity_EventScript_MarketSign::
	msgbox SlateportCity_Text_MarketSign, MSGBOX_SIGN
	end

SlateportCity_EventScript_OceanicMuseumSign::
	msgbox SlateportCity_Text_OceanicMuseumSign, MSGBOX_SIGN
	end

SlateportCity_EventScript_CitySign::
	msgbox SlateportCity_Text_CitySign, MSGBOX_SIGN
	end

SlateportCity_EventScript_PokemonFanClubSign::
	msgbox SlateportCity_Text_PokemonFanClubSign, MSGBOX_SIGN
	end

SlateportCity_EventScript_BattleTentSign::
	msgbox SlateportCity_Text_BattleTentSign, MSGBOX_SIGN
	end

SlateportCity_EventScript_SignStub11::
	msgbox SlateportCity_Text_SignStub11, MSGBOX_SIGN
	end

SlateportCity_EventScript_SignStub12::
	msgbox SlateportCity_Text_SignStub12, MSGBOX_SIGN
	end

SlateportCity_Text_SeaIsSoWet:
	.string "The sea is just so vast…\p"
	.string "Could the sea have been made by\n"
	.string "the tears shed by POKéMON?$"

SlateportCity_Text_SinkOldBoats:
	.string "Do you know what they do with old\n"
	.string "ships that become too creaky to\l"
	.string "sail?\p"
	.string "They sink them in the sea so they\n"
	.string "become habitats for POKéMON.$"

SlateportCity_Text_BuyTooMuch:
	.string "Whenever I visit here, I get carried\n"
	.string "away and buy too much.$"

SlateportCity_Text_BattleTentBuiltRecently:
	.string "They're renovating the BATTLE TENT\n"
	.string "in SLATEPORT.\p"
	.string "It's closed for now, but folks say\n"
	.string "it'll be awesome when it reopens.$"

SlateportCity_Text_CantChangeTradeMonName:
	.string "Any POKéMON you get in a trade,\n"
	.string "you can't change its nickname.\p"
	.string "The original TRAINER's love for that\n"
	.string "POKéMON is in the nickname.$"

SlateportCity_Text_WonderIfLighthouseStartlesPokemon:
	.string "The light of the lighthouse reaches\n"
	.string "dozens of miles away.\p"
	.string "I wonder if it doesn't startle\n"
	.string "POKéMON in the sea.$"

SlateportCity_Text_NameRatersHouseSign:
	.string "NAME RATER'S HOUSE\n"
	.string "“POKéMON nicknames rated.”$"

SlateportCity_Text_MarketSign:
	.string "SLATEPORT MARKET\n"
	.string "“Unique items found nowhere else!”$"

SlateportCity_Text_OceanicMuseumSign:
	.string "“The endless sea sustains\n"
	.string "all life.”\p"
	.string "OCEANIC MUSEUM$"

SlateportCity_Text_CitySign:
	.string "SLATEPORT CITY\p"
	.string "“The port where people and POKéMON\n"
	.string "cross paths.”$"

SlateportCity_Text_PokemonFanClubSign:
	.string "POKéMON FAN CLUB\n"
	.string "“Calling all fans of POKéMON!”$"

SlateportCity_Text_BattleTentSign:
	.string "BATTLE TENT SLATEPORT SITE\n"
	.string "“Find it! The ultimate POKéMON!”$"

SlateportCity_Text_FatMan:
	.string "Whew... I'm just bushed...\p"
	.string "I hiked over from MAUVILLE CITY.\n"
	.string "But, boy, this city's huge.\p"
	.string "If I'd known this, I would've ridden\n"
	.string "my BIKE here.$"

SlateportCity_Text_Man1:
	.string "STERN, the fellow who built the\n"
	.string "MUSEUM, also happens to be the\l"
	.string "leader of an undersea exploration\l"
	.string "team.\p"
	.string "So, everyone calls him CAPT. STERN.$"

SlateportCity_Text_RichBoy:
	.string "I wanted to try the BATTLE TENT,\n"
	.string "but it's closed now.\p"
	.string "So I'm training my POKéMON the hard\n"
	.string "way!$"

SlateportCity_Text_Woman1:
	.string "The harbor is busy again.\p"
	.string "DEVON's goods ship out of here\n"
	.string "every day. Those crates are heavy!$"

SlateportCity_Text_Cook:
	.string "Ooh, look at this!\p"
	.string "The seaweed you can get around\n"
	.string "these parts is fresh and full of\l"
	.string "life.\p"
	.string "Why, it looks like it can even rear\n"
	.string "up and attack!$"

SlateportCity_Text_OldWoman:
	.string "Where the water is clean, the fruits\n"
	.string "of bountiful harvest gather.\p"
	.string "And where people gather, a market\n"
	.string "soon starts.\p"
	.string "That is how a town is born and\n"
	.string "grows.$"

SlateportCity_Text_Girl:
	.string "Shopping where you can breathe the\n"
	.string "scent of the ocean...\p"
	.string "SLATEPORT is such a wonderful\n"
	.string "place!$"

SlateportCity_Text_Maniac:
	.string "If you want to change a POKéMON's\n"
	.string "nickname, visit the NAME RATER.\p"
	.string "His house is nearby.$"

SlateportCity_Text_DecorClerk:
	.string "Our shop is tidying its shelves.\p"
	.string "Please check back another time.$"

SlateportCity_Text_DollClerk:
	.string "We're out of dolls today.\p"
	.string "Everyone wanted a WAILMER one!$"

SlateportCity_Text_EffortRibbonWoman:
	.string "Oh, what a well-trained team!\p"
	.string "You must have worked hard, every one\n"
	.string "of them.$"

SlateportCity_Text_BerryPowderClerk:
	.string "BERRIES can be crushed into powder\n"
	.string "to make medicine.\p"
	.string "I'm still working out the recipes.$"

SlateportCity_Text_SignStub4:
	.string "SLATEPORT HARBOR\p"
	.string "“The ferry S.S. TIDAL is now in\n"
	.string "service from the SHIPYARD.”$"

SlateportCity_Text_SignStub11:
	.string "STERN'S SHIPYARD\p"
	.string "“Home of the ferry S.S. TIDAL.”$"

SlateportCity_Text_SignStub12:
	.string "BERRY CRUSH RANKINGS\p"
	.string "The board is blank for now.$"

SlateportCity_EventScript_PowerTMClerk::
	lock
	faceplayer
	message Text_MayIHelpYou
	waitmessage
	pokemart SlateportCity_Pokemart_PowerTMs
	msgbox Text_PleaseComeAgain, MSGBOX_DEFAULT
	release
	end

	.align 2

SlateportCity_Pokemart_PowerTMs:
	.2byte ITEM_TM10_HIDDEN_POWER
	.2byte ITEM_TM43_SECRET_POWER
	.2byte ITEM_NONE

SlateportCity_EventScript_InsenseWoman::
	lock
	faceplayer
	message Text_MayIHelpYou
	waitmessage
	pokemart SlateportCity_Pokemart_Incense
	msgbox Text_PleaseComeAgain, MSGBOX_DEFAULT
	release
	end

.align 2
	SlateportCity_Pokemart_Incense:
	.2byte ITEM_SEA_INCENSE
	.2byte ITEM_LAX_INCENSE
	.2byte ITEM_NONE

@ Scene with Capt Sterns interview and Team Aqua announcing plans to steal Submarine
