# Hoenn townsfolk and signs port log (v3-hoenn-npcs)
Generated from decisions/*.txt by hnpc_apply.py. 328 stub NPCs/signs got real text; 4 were left alone on purpose.
Restored = EL text ported (adjusted to the story) or a gift/mart script. Skipped = EL feature FR lacks, replaced by a short neutral in-story line (never the stub).

## Left untouched (owner decisions / do-not-edit list)
- LittlerootTown_ProfessorBirchsLab:Aide (Birch's lab scene)
- MeteorFalls_StevensCave:Steven
- Route117:NpcStub2 and Route117_PokemonDayCare:NpcStub0 (Day Care, pending owner decision)

## Skipped categories
- slot: 35
- trend: 13
- blender: 13
- tutor: 12
- contest: 10
- engine: 10
- decor: 9
- record: 9
- trade: 5
- plot: 5
- pokenav: 3
- secretbase: 2
- mirage: 2
- egg: 1

## Per map (restored incl. skipped / skipped: reasons)

| Map | Restored | Skipped | Why |
|---|---|---|---|
| DewfordTown | 0 | 1 | trend x1 |
| DewfordTown_Hall | -6 | 8 | trend x8 |
| DewfordTown_House2 | 1 | 0 |  |
| FallarborTown | 1 | 0 |  |
| FallarborTown_CozmosHouse | 1 | 0 |  |
| FallarborTown_Mart | -1 | 1 | tutor x1 |
| FallarborTown_MoveRelearnersHouse | -1 | 1 | tutor x1 |
| FortreeCity | 1 | 0 |  |
| FortreeCity_DecorationShop | -2 | 2 | decor x2 |
| FortreeCity_House1 | -1 | 1 | trade x1 |
| FortreeCity_House2 | 0 | 1 | tutor x1 |
| FortreeCity_House4 | -1 | 1 | plot x1 |
| GraniteCave_1F | 1 | 0 |  |
| LavaridgeTown | -1 | 1 | egg x1 |
| LavaridgeTown_HerbShop | 2 | 0 |  |
| LavaridgeTown_House | -1 | 1 | tutor x1 |
| LilycoveCity | 8 | 1 | blender x1 |
| LilycoveCity_ContestLobby | -18 | 18 | blender x9, contest x8, record x1 |
| LilycoveCity_CoveLilyMotel_1F | 1 | 0 |  |
| LilycoveCity_DepartmentStoreRooftop | -2 | 3 | tutor x1, engine x2 |
| LilycoveCity_DepartmentStore_1F | -1 | 1 | slot x1 |
| LilycoveCity_DepartmentStore_2F | 2 | 0 |  |
| LilycoveCity_DepartmentStore_3F | 2 | 0 |  |
| LilycoveCity_DepartmentStore_4F | 2 | 0 |  |
| LilycoveCity_DepartmentStore_5F | -3 | 4 | decor x4 |
| LilycoveCity_Harbor | 1 | 0 |  |
| LilycoveCity_House2 | 1 | 0 |  |
| LilycoveCity_House3 | -2 | 4 | contest x1, blender x2, record x1 |
| LilycoveCity_LilycoveMuseum_2F | 13 | 0 |  |
| LilycoveCity_MoveDeletersHouse | -1 | 1 | tutor x1 |
| LilycoveCity_PokemonCenter_1F | 1 | 0 |  |
| LilycoveCity_PokemonTrainerFanClub | 4 | 0 |  |
| LittlerootTown | 3 | 0 |  |
| LittlerootTown_BrendansHouse_2F | 0 | 1 | pokenav x1 |
| LittlerootTown_MaysHouse_2F | 2 | 1 | pokenav x1 |
| MauvilleCity | -2 | 2 | trend x1, tutor x1 |
| MauvilleCity_BikeShop | 3 | 0 |  |
| MauvilleCity_GameCorner | -30 | 32 | slot x32 |
| MauvilleCity_House1 | 1 | 0 |  |
| MauvilleCity_House2 | 1 | 0 |  |
| MauvilleCity_PokemonCenter_1F | -1 | 1 | trade x1 |
| MeteorFalls_1F_1R | 1 | 0 |  |
| MeteorFalls_1F_2R | 1 | 0 |  |
| MossdeepCity | 4 | 1 | tutor x1 |
| MossdeepCity_GameCorner_1F | -4 | 4 | slot x2, record x2 |
| MossdeepCity_House1 | -1 | 1 | blender x1 |
| MossdeepCity_House3 | 1 | 0 |  |
| MossdeepCity_House4 | -2 | 2 | secretbase x2 |
| MossdeepCity_SpaceCenter_1F | 5 | 0 |  |
| MossdeepCity_SpaceCenter_2F | 3 | 0 |  |
| MtChimney | 1 | 0 |  |
| MtChimney_CableCarStation | 1 | 0 |  |
| MtPyre_1F | 1 | 0 |  |
| MtPyre_Summit | 2 | 0 |  |
| NewMauville_Inside | 8 | 0 |  |
| OldaleTown | 2 | 0 |  |
| OldaleTown_Mart | 1 | 0 |  |
| OldaleTown_PokemonCenter_1F | 1 | 0 |  |
| PacifidlogTown | 1 | 0 |  |
| PacifidlogTown_House2 | 1 | 0 |  |
| PacifidlogTown_House3 | -1 | 1 | trade x1 |
| PacifidlogTown_House4 | 1 | 0 |  |
| PacifidlogTown_House5 | -1 | 1 | mirage x1 |
| PacifidlogTown_PokemonCenter_1F | -1 | 1 | tutor x1 |
| PetalburgCity | 1 | 0 |  |
| PetalburgCity_PokemonCenter_1F | 0 | 1 | trend x1 |
| PetalburgCity_WallysHouse | 2 | 0 |  |
| PetalburgWoods | 1 | 0 |  |
| Route104 | 2 | 0 |  |
| Route104_PrettyPetalFlowerShop | 1 | 1 | plot x1 |
| Route109 | 2 | 0 |  |
| Route109_SeashoreHouse | 1 | 0 |  |
| Route110 | 0 | 1 | record x1 |
| Route110_TrickHouseEntrance | -1 | 1 | engine x1 |
| Route110_TrickHousePuzzle1 | -1 | 1 | engine x1 |
| Route111 | 0 | 1 | mirage x1 |
| Route111_OldLadysRestStop | 1 | 0 |  |
| Route111_WinstrateFamilysHouse | 4 | 0 |  |
| Route112_CableCarStation | -1 | 1 | engine x1 |
| Route113_GlassWorkshop | -1 | 1 | plot x1 |
| Route114 | 2 | 0 |  |
| Route114_FossilManiacsHouse | 1 | 0 |  |
| Route114_FossilManiacsTunnel | 1 | 0 |  |
| Route114_LanettesHouse | 1 | 0 |  |
| Route116_TunnelersRestHouse | 1 | 0 |  |
| Route118 | 1 | 0 |  |
| Route119_WeatherInstitute_1F | 5 | 0 |  |
| Route119_WeatherInstitute_2F | -1 | 1 | plot x1 |
| Route120 | 1 | 0 |  |
| Route123 | 1 | 0 |  |
| Route123_BerryMastersHouse | 2 | 0 |  |
| Route124_DivingTreasureHuntersHouse | -1 | 1 | trade x1 |
| RustboroCity | 5 | 0 |  |
| RustboroCity_CuttersHouse | 1 | 0 |  |
| RustboroCity_DevonCorp_1F | 3 | 0 |  |
| RustboroCity_DevonCorp_2F | 2 | 2 | pokenav x1, plot x1 |
| RustboroCity_DevonCorp_3F | 1 | 0 |  |
| RustboroCity_Flat1_2F | -1 | 1 | trend x1 |
| RustboroCity_Flat2_2F | 1 | 0 |  |
| RustboroCity_House1 | -1 | 1 | trade x1 |
| RustboroCity_House3 | 1 | 0 |  |
| RustboroCity_PokemonSchool | 6 | 0 |  |
| ShoalCave_LowTideEntranceRoom | 1 | 0 |  |
| ShoalCave_LowTideInnerRoom | 6 | 0 |  |
| ShoalCave_LowTideLowerRoom | 2 | 0 |  |
| ShoalCave_LowTideStairsRoom | 1 | 0 |  |
| SlateportCity | 6 | 5 | decor x2, engine x3 |
| SlateportCity_NameRatersHouse | -1 | 1 | engine x1 |
| SlateportCity_PokemonFanClub | -2 | 3 | trend x1, contest x1, tutor x1 |
| SlateportCity_SternsShipyard_1F | 1 | 0 |  |
| SootopolisCity | 6 | 0 |  |
| SootopolisCity_House1 | 1 | 0 |  |
| SootopolisCity_House2 | 1 | 0 |  |
| SootopolisCity_House3 | 1 | 0 |  |
| SootopolisCity_House6 | -1 | 1 | decor x1 |
| SootopolisCity_LotadAndSeedotHouse | -4 | 4 | record x4 |
| SootopolisCity_Mart | 2 | 0 |  |
| SootopolisCity_MysteryEventsHouse_1F | 1 | 0 |  |
| SootopolisCity_PokemonCenter_1F | 1 | 1 | tutor x1 |
| VerdanturfTown | 2 | 0 |  |
| VerdanturfTown_FriendshipRatersHouse | 0 | 1 | engine x1 |
| VerdanturfTown_PokemonCenter_1F | -1 | 1 | tutor x1 |
| VerdanturfTown_WandasHouse | 1 | 0 |  |

## Skipped entries

- DewfordTown:TrendyPhraseBoy (npc) - trend
- DewfordTown_Hall:Girl (npc) - trend
- DewfordTown_Hall:Woman (npc) - trend
- DewfordTown_Hall:Man (npc) - trend
- DewfordTown_Hall:ExpertM (npc) - trend
- DewfordTown_Hall:Twin (npc) - trend
- DewfordTown_Hall:LittleBoy (npc) - trend
- DewfordTown_Hall:SchoolKidM (npc) - trend
- DewfordTown_Hall:PsychicM (npc) - trend
- FallarborTown_Mart:NpcStub4 (npc) - tutor
- FallarborTown_MoveRelearnersHouse:MoveRelearner (npc) - tutor
- FortreeCity_DecorationShop:ClerkDesks (npc) - decor
- FortreeCity_DecorationShop:ClerkChairs (npc) - decor
- FortreeCity_House1:Trader (npc) - trade
- FortreeCity_House2:NpcStub1 (npc) - tutor
- FortreeCity_House4:Boy (npc) - plot
- LavaridgeTown:EggWoman (npc) - egg
- LavaridgeTown_House:NpcStub2 (npc) - tutor
- LilycoveCity:SchoolKidM (npc) - blender
- LilycoveCity_ContestLobby:NpcStub2 (npc) - blender
- LilycoveCity_ContestLobby:Blender3Boy (npc) - blender
- LilycoveCity_ContestLobby:NpcStub9 (npc) - blender
- LilycoveCity_ContestLobby:NpcStub14 (npc) - blender
- LilycoveCity_ContestLobby:Blender3Girl (npc) - blender
- LilycoveCity_ContestLobby:LittleGirl (npc) - contest
- LilycoveCity_ContestLobby:SignStub0 (sign) - blender
- LilycoveCity_ContestLobby:SignStub1 (sign) - blender
- LilycoveCity_ContestLobby:SignStub2 (sign) - contest
- LilycoveCity_ContestLobby:SignStub3 (sign) - contest
- LilycoveCity_ContestLobby:SignStub4 (sign) - contest
- LilycoveCity_ContestLobby:SignStub5 (sign) - record
- LilycoveCity_ContestLobby:SignStub6 (sign) - contest
- LilycoveCity_ContestLobby:SignStub7 (sign) - contest
- LilycoveCity_ContestLobby:SignStub8 (sign) - contest
- LilycoveCity_ContestLobby:SignStub9 (sign) - blender
- LilycoveCity_ContestLobby:SignStub10 (sign) - blender
- LilycoveCity_ContestLobby:SignStub11 (sign) - contest
- LilycoveCity_DepartmentStoreRooftop:NpcStub3 (npc) - tutor
- LilycoveCity_DepartmentStoreRooftop:SignStub0 (sign) - engine
- LilycoveCity_DepartmentStoreRooftop:SignStub1 (sign) - engine
- LilycoveCity_DepartmentStore_1F:LotteryClerk (npc) - slot
- LilycoveCity_DepartmentStore_5F:ClerkFarLeft (npc) - decor
- LilycoveCity_DepartmentStore_5F:ClerkMidLeft (npc) - decor
- LilycoveCity_DepartmentStore_5F:ClerkMidRight (npc) - decor
- LilycoveCity_DepartmentStore_5F:ClerkFarRight (npc) - decor
- LilycoveCity_House3:GameBoyKid4 (npc) - contest
- LilycoveCity_House3:PokefanF (npc) - blender
- LilycoveCity_House3:GameBoyKid2 (npc) - record
- LilycoveCity_House3:GameBoyKid3 (npc) - blender
- LilycoveCity_MoveDeletersHouse:MoveDeleter (npc) - tutor
- LittlerootTown_BrendansHouse_2F:SignStub0 (sign) - pokenav
- LittlerootTown_MaysHouse_2F:SignStub3 (sign) - pokenav
- MauvilleCity:SchoolKidM (npc) - trend
- MauvilleCity:NpcStub9 (npc) - tutor
- MauvilleCity_GameCorner:CoinsClerk (npc) - slot
- MauvilleCity_GameCorner:PrizeCornerDolls (npc) - slot
- MauvilleCity_GameCorner:Girl (npc) - slot
- MauvilleCity_GameCorner:OldMan (npc) - slot
- MauvilleCity_GameCorner:PrizeCornerTMs (npc) - slot
- MauvilleCity_GameCorner:Man (npc) - slot
- MauvilleCity_GameCorner:Maniac (npc) - slot
- MauvilleCity_GameCorner:Woman (npc) - slot
- MauvilleCity_GameCorner:SignStub0 (sign) - slot
- MauvilleCity_GameCorner:SignStub1 (sign) - slot
- MauvilleCity_GameCorner:SignStub2 (sign) - slot
- MauvilleCity_GameCorner:SignStub3 (sign) - slot
- MauvilleCity_GameCorner:SignStub4 (sign) - slot
- MauvilleCity_GameCorner:SignStub5 (sign) - slot
- MauvilleCity_GameCorner:SignStub6 (sign) - slot
- MauvilleCity_GameCorner:SignStub7 (sign) - slot
- MauvilleCity_GameCorner:SignStub8 (sign) - slot
- MauvilleCity_GameCorner:SignStub9 (sign) - slot
- MauvilleCity_GameCorner:SignStub10 (sign) - slot
- MauvilleCity_GameCorner:SignStub11 (sign) - slot
- MauvilleCity_GameCorner:SignStub12 (sign) - slot
- MauvilleCity_GameCorner:SignStub13 (sign) - slot
- MauvilleCity_GameCorner:SignStub14 (sign) - slot
- MauvilleCity_GameCorner:SignStub15 (sign) - slot
- MauvilleCity_GameCorner:SignStub16 (sign) - slot
- MauvilleCity_GameCorner:SignStub17 (sign) - slot
- MauvilleCity_GameCorner:SignStub18 (sign) - slot
- MauvilleCity_GameCorner:SignStub19 (sign) - slot
- MauvilleCity_GameCorner:SignStub20 (sign) - slot
- MauvilleCity_GameCorner:SignStub21 (sign) - slot
- MauvilleCity_GameCorner:SignStub22 (sign) - slot
- MauvilleCity_GameCorner:SignStub23 (sign) - slot
- MauvilleCity_PokemonCenter_1F:Woman1 (npc) - trade
- MossdeepCity:NpcStub14 (npc) - tutor
- MossdeepCity_GameCorner_1F:OldMan (npc) - slot
- MossdeepCity_GameCorner_1F:InfoMan (npc) - slot
- MossdeepCity_GameCorner_1F:SignStub1 (sign) - record
- MossdeepCity_GameCorner_1F:SignStub2 (sign) - record
- MossdeepCity_House1:BlackBelt (npc) - blender
- MossdeepCity_House4:Woman (npc) - secretbase
- MossdeepCity_House4:NinjaBoy (npc) - secretbase
- PacifidlogTown_House3:Trader (npc) - trade
- PacifidlogTown_House5:MirageIslandWatcher (npc) - mirage
- PacifidlogTown_PokemonCenter_1F:NpcStub4 (npc) - tutor
- PetalburgCity_PokemonCenter_1F:NpcStub1 (npc) - trend
- Route104_PrettyPetalFlowerShop:WailmerPailGirl (npc) - plot
- Route110:SignStub11 (sign) - record
- Route110_TrickHouseEntrance:SignStub0 (sign) - engine
- Route110_TrickHousePuzzle1:SignStub0 (sign) - engine
- Route111:Hiker (npc) - mirage
- Route112_CableCarStation:Attendant (npc) - engine
- Route113_GlassWorkshop:GlassWorker (npc) - plot
- Route119_WeatherInstitute_2F:WeatherScientist (npc) - plot
- Route124_DivingTreasureHuntersHouse:TreasureHunter (npc) - trade
- RustboroCity_DevonCorp_2F:PokenavScientist (npc) - pokenav
- RustboroCity_DevonCorp_2F:FossilScientist (npc) - plot
- RustboroCity_Flat1_2F:WaldasDad (npc) - trend
- RustboroCity_House1:Trader (npc) - trade
- SlateportCity:DecorClerk (npc) - decor
- SlateportCity:DollClerk (npc) - decor
- SlateportCity:EffortRibbonWoman (npc) - engine
- SlateportCity:BerryPowderClerk (npc) - engine
- SlateportCity:SignStub12 (sign) - engine
- SlateportCity_NameRatersHouse:NameRater (npc) - engine
- SlateportCity_PokemonFanClub:NpcStub2 (npc) - trend
- SlateportCity_PokemonFanClub:Chairman (npc) - contest
- SlateportCity_PokemonFanClub:NpcStub8 (npc) - tutor
- SootopolisCity_House6:Woman (npc) - decor
- SootopolisCity_LotadAndSeedotHouse:LotadBrother (npc) - record
- SootopolisCity_LotadAndSeedotHouse:SeedotBrother (npc) - record
- SootopolisCity_LotadAndSeedotHouse:SignStub0 (sign) - record
- SootopolisCity_LotadAndSeedotHouse:SignStub1 (sign) - record
- SootopolisCity_PokemonCenter_1F:NpcStub3 (npc) - tutor
- VerdanturfTown_FriendshipRatersHouse:FriendshipRater (npc) - engine
- VerdanturfTown_PokemonCenter_1F:NpcStub3 (npc) - tutor

## Gifts (one-time, FLAG_EXT_GENERAL 1900+, header include/constants/flags_hoenn_npcs.h)

| Map | NPC | Item | Qty | Flag |
|---|---|---|---|---|
| DewfordTown_House2 | Man | ITEM_SILK_SCARF | 1 | FLAG_HNPC_DEWFORDTOWN_HOUSE2_MAN (1900) |
| FortreeCity_House2 | HiddenPowerGiver | ITEM_TM10_HIDDEN_POWER | 1 | FLAG_HNPC_FORTREECITY_HOUSE2_HIDDENPOWERGIVER (1901) |
| LavaridgeTown_HerbShop | OldMan | ITEM_CHARCOAL | 1 | FLAG_HNPC_LAVARIDGETOWN_HERBSHOP_OLDMAN (1902) |
| LilycoveCity | BerryGentleman | ITEM_SITRUS_BERRY | 1 | FLAG_HNPC_LILYCOVECITY_BERRYGENTLEMAN (1903) |
| LilycoveCity_House2 | FatMan | ITEM_TM44_REST | 1 | FLAG_HNPC_LILYCOVECITY_HOUSE2_FATMAN (1904) |
| MossdeepCity | KingsRockBoy | ITEM_KINGS_ROCK | 1 | FLAG_HNPC_MOSSDEEPCITY_KINGSROCKBOY (1905) |
| MossdeepCity_SpaceCenter_1F | SunStoneMan | ITEM_SUN_STONE | 1 | FLAG_HNPC_MOSSDEEPCITY_SPACECENTER_1F_SUNSTONEMAN (1906) |
| MtPyre_1F | CleanseTagWoman | ITEM_CLEANSE_TAG | 1 | FLAG_HNPC_MTPYRE_1F_CLEANSETAGWOMAN (1907) |
| PacifidlogTown_House2 | FanClubYoungerBrother | ITEM_TM27_RETURN | 1 | FLAG_HNPC_PACIFIDLOGTOWN_HOUSE2_FANCLUBYOUNGERBROTHER (1908) |
| PetalburgWoods | Girl | ITEM_MIRACLE_SEED | 1 | FLAG_HNPC_PETALBURGWOODS_GIRL (1909) |
| Route104 | ExpertF | ITEM_CHESTO_BERRY | 1 | FLAG_HNPC_ROUTE104_EXPERTF (1910) |
| Route104 | Boy2 | ITEM_TM09_BULLET_SEED | 1 | FLAG_HNPC_ROUTE104_BOY2 (1911) |
| Route104_PrettyPetalFlowerShop | RandomBerryGirl | ITEM_ORAN_BERRY | 1 | FLAG_HNPC_ROUTE104_PRETTYPETALFLOWERSHOP_RANDOMBERRYGIRL (1912) |
| Route109 | SoftSandGirl | ITEM_SOFT_SAND | 1 | FLAG_HNPC_ROUTE109_SOFTSANDGIRL (1913) |
| Route111 | Girl | ITEM_RAZZ_BERRY | 1 | FLAG_HNPC_ROUTE111_GIRL (1914) |
| Route111_WinstrateFamilysHouse | Victoria | ITEM_MACHO_BRACE | 1 | FLAG_HNPC_ROUTE111_WINSTRATEFAMILYSHOUSE_VICTORIA (1915) |
| Route114 | RoarGentleman | ITEM_TM05_ROAR | 1 | FLAG_HNPC_ROUTE114_ROARGENTLEMAN (1916) |
| Route114 | Man | ITEM_PERSIM_BERRY | 1 | FLAG_HNPC_ROUTE114_MAN (1917) |
| Route114_FossilManiacsHouse | FossilManiacsBrother | ITEM_TM28_DIG | 1 | FLAG_HNPC_ROUTE114_FOSSILMANIACSHOUSE_FOSSILMANIACSBROTHER (1918) |
| Route120 | BerryBeauty | ITEM_WIKI_BERRY | 1 | FLAG_HNPC_ROUTE120_BERRYBEAUTY (1919) |
| Route123 | GigaDrainGirl | ITEM_TM19_GIGA_DRAIN | 1 | FLAG_HNPC_ROUTE123_GIGADRAINGIRL (1920) |
| Route123_BerryMastersHouse | BerryMaster | ITEM_LUM_BERRY | 1 | FLAG_HNPC_ROUTE123_BERRYMASTERSHOUSE_BERRYMASTER (1921) |
| Route123_BerryMastersHouse | BerryMastersWife | ITEM_SITRUS_BERRY | 1 | FLAG_HNPC_ROUTE123_BERRYMASTERSHOUSE_BERRYMASTERSWIFE (1922) |
| RustboroCity_Flat2_2F | NinjaBoy | ITEM_PREMIER_BALL | 1 | FLAG_HNPC_RUSTBOROCITY_FLAT2_2F_NINJABOY (1923) |
| RustboroCity_PokemonSchool | Teacher | ITEM_QUICK_CLAW | 1 | FLAG_HNPC_RUSTBOROCITY_POKEMONSCHOOL_TEACHER (1924) |
| ShoalCave_LowTideInnerRoom | SignStub0 | ITEM_SHOAL_SALT | 1 | FLAG_HNPC_SHOALCAVE_LOWTIDEINNERROOM_SIGNSTUB0 (1925) |
| ShoalCave_LowTideInnerRoom | SignStub1 | ITEM_SHOAL_SALT | 1 | FLAG_HNPC_SHOALCAVE_LOWTIDEINNERROOM_SIGNSTUB1 (1926) |
| ShoalCave_LowTideInnerRoom | SignStub2 | ITEM_SHOAL_SHELL | 1 | FLAG_HNPC_SHOALCAVE_LOWTIDEINNERROOM_SIGNSTUB2 (1927) |
| ShoalCave_LowTideInnerRoom | SignStub3 | ITEM_SHOAL_SHELL | 1 | FLAG_HNPC_SHOALCAVE_LOWTIDEINNERROOM_SIGNSTUB3 (1928) |
| ShoalCave_LowTideInnerRoom | SignStub4 | ITEM_SHOAL_SHELL | 1 | FLAG_HNPC_SHOALCAVE_LOWTIDEINNERROOM_SIGNSTUB4 (1929) |
| ShoalCave_LowTideInnerRoom | SignStub5 | ITEM_SHOAL_SHELL | 1 | FLAG_HNPC_SHOALCAVE_LOWTIDEINNERROOM_SIGNSTUB5 (1930) |
| ShoalCave_LowTideLowerRoom | BlackBelt | ITEM_FOCUS_BAND | 1 | FLAG_HNPC_SHOALCAVE_LOWTIDELOWERROOM_BLACKBELT (1931) |
| ShoalCave_LowTideLowerRoom | SignStub0 | ITEM_SHOAL_SALT | 1 | FLAG_HNPC_SHOALCAVE_LOWTIDELOWERROOM_SIGNSTUB0 (1932) |
| ShoalCave_LowTideStairsRoom | SignStub0 | ITEM_SHOAL_SALT | 1 | FLAG_HNPC_SHOALCAVE_LOWTIDESTAIRSROOM_SIGNSTUB0 (1933) |
| SlateportCity_PokemonFanClub | SootheBellWoman | ITEM_SOOTHE_BELL | 1 | FLAG_HNPC_SLATEPORTCITY_POKEMONFANCLUB_SOOTHEBELLWOMAN (1934) |
| SootopolisCity | Kiri | ITEM_FIGY_BERRY | 1 | FLAG_HNPC_SOOTOPOLISCITY_KIRI (1935) |
| SootopolisCity_House1 | BrickBreakBlackBelt | ITEM_TM31_BRICK_BREAK | 1 | FLAG_HNPC_SOOTOPOLISCITY_HOUSE1_BRICKBREAKBLACKBELT (1936) |

## Gym speeches and notebook
- Badge speeches use MACHETE, LANTERN, PUSH BRACE, RAFT, FLIGHT WHISTLE, PICKAXE, ASCENDER; Mossdeep Dive line removed; Gym Guides address the KANTO CHAMPION; Littleroot notebook is now a Hoenn field journal.
