# Johto missing NPCs (Crystal Legacy vs ours)

Branch v3-pcnpc. Generated 2026-12-10. Counts exclude nurses/clerks/item balls/boulders; CL counts include trainers and pets.
"Before" = HEAD, "Now" = this branch. Ported maps are marked; tools: `tools_hns/npc/gen_pcnpc.py` + `pcnpc_data.py` (specs merged into `tools_hns/npc/specs`).

| Map | Crystal Legacy map | CL NPCs | Ours before | Ours now | Status |
|---|---|---|---|---|---|
| AzaleaTown_House1 | CharcoalKiln | 3 | 2 | 2 | CL Farfetch'd pet: no FARFETCHD sprite; Boss/Apprentice already present (HnS text) |
| AzaleaTown_Mart | AzaleaMart | 2 | 0 | 2 | PORTED.  |
| AzaleaTown_Gym | AzaleaGym | 7 | 6 | 6 | remaining gap is gym/trainer/pet/story objects (not ported) |
| BlackthornCity_House1 | BlackthornEmysHouse | 1 | 1 | 1 |  |
| BlackthornCity_House2 | BlackthornDragonSpeechHouse | 2 | 1 | 1 | CL Dratini pet: no sprite; Granny present in House1 |
| BlackthornCity_Mart | BlackthornMart | 2 | 2 | 2 |  |
| BlackthornCity_Gym | BlackthornGym1F | 5 | 6 | 6 |  |
| CherrygroveCity_House1 | CherrygroveGymSpeechHouse | 2 | 2 | 2 |  |
| CherrygroveCity_House2 | CherrygroveEvolutionSpeechHouse | 2 | 1 | 1 | counts only |
| CherrygroveCity_House3 | GuideGentsHouse | 1 | 2 | 2 | CL guide gent is in House2; Boy/Girl present |
| CherrygroveCity_Mart | CherrygroveMart | 2 | 0 | 2 | PORTED.  |
| CianwoodHouse1 | CianwoodLugiaSpeechHouse | 3 | 1 | 1 | Teacher/Twin present in House2; Lass added there |
| CianwoodHouse2 | CianwoodPhotoStudio | 1 | 2 | 3 | PORTED. Lass (Silver Wing) added |
| CianwoodHouse3 | ManiasHouse | 1 | 0 | 1 | PORTED. CL Mania's house: Mania + SHUCKLE keep-sake restored (simplified return) |
| CianwoodShop | CianwoodPharmacy | 1 | 1 | 1 |  |
| CianwoodGym | CianwoodGym | 5 | 5 | 5 |  |
| EcruteakCity_House1 | EcruteakLugiaSpeechHouse | 2 | 2 | 2 |  |
| EcruteakCity_House2 | EcruteakItemfinderHouse | 2 | 1 | 2 | PORTED.  |
| EcruteakCity_Mart | EcruteakMart | 2 | 0 | 2 | PORTED.  |
| EcruteakCity_Gym | EcruteakGym | 7 | 5 | 5 | remaining gap is gym/trainer/pet/story objects (not ported) |
| EcruteakCity_Theater | DanceTheatre | 9 | 8 | 8 | stale spec (other agent owns); CL Rhydon pet + Surf guy not ported |
| VioletCity_House1 | VioletKylesHouse | 2 | 2 | 2 |  |
| VioletCity_House2 | VioletNicknameSpeechHouse | 3 | 2 | 3 | PORTED.  |
| VioletCity_Mart | VioletMart | 2 | 0 | 2 | PORTED.  |
| VioletCity_Gym | VioletGym | 4 | 3 | 3 | remaining gap is gym/trainer/pet/story objects (not ported) |
| VioletCity_TrainerSchool | EarlsPokemonAcademy | 6 | 3 | 3 | CL Legacy school texts describe Legacy stat changes; not claimed true here, skipped |
| OlivineCity_House1 | OlivineGoodRodHouse | 1 | 1 | 1 |  |
| OlivineCity_House2 | OlivinePunishmentSpeechHouse | 2 | 2 | 2 |  |
| OlivineCity_House3 | OlivineTimsHouse | 1 | 1 | 1 |  |
| OlivineCity_Mart | OlivineMart | 2 | 0 | 2 | PORTED.  |
| OlivineCity_Cafe | OlivineCafe | 3 | 2 | 3 | PORTED.  |
| OlivineCity_Gym | OlivineGym | 2 | 3 | 3 |  |
| GoldenrodCity_House1 | GoldenrodHappinessRater | 3 | 1 | 1 | this is the Name Rater house; CL happiness house = House3 (ported) |
| GoldenrodCity_House2 | GoldenrodNameRater | 1 | 2 | 2 |  |
| GoldenrodCity_House3 | GoldenrodPPSpeechHouse | 2 | 2 | 3 | PORTED.  |
| GoldenrodCity_BikeShop | GoldenrodBikeShop | 0 | 1 | 1 |  |
| GoldenrodCity_FlowerShop | GoldenrodFlowerShop | 2 | 1 | 1 | skipped: plot (SQUIRTBOTTLE), owned elsewhere |
| GoldenrodCity_Gym | GoldenrodGym | 6 | 5 | 5 | remaining gap is gym/trainer/pet/story objects (not ported) |
| GoldenrodCity_GameCorner | GoldenrodGameCorner | 11 | 8 | 8 | CL prize receptionists / coin-case guy skipped (shop engine) |
| Route26_House1 | Route26HealHouse | 1 | 1 | 1 |  |
| Route26_House2 | none | - | 0 | 0 | no CL counterpart; empty |
| Route27_House | Route27SandstormHouse | 1 | 1 | 1 |  |
| Route28_House | Route28SteelWingHouse | 2 | 1 | 2 | PORTED.  |
| Route30_House | Route30BerryHouse | 1 | 1 | 1 |  |
| Route30_MrPokemonsHouse | MrPokemonsHouse | 2 | 1 | 1 | counts only |
| NewBarkTown_House1 | ElmsHouse | 2 | 2 | 2 |  |
| NewBarkTown_House2 | PlayersNeighborsHouse | 2 | 2 | 2 |  |
| Gate_AzaleaTown_IlexForest | IlexForestAzaleaGate | 2 | 2 | 2 |  |
| Gate_EcruteakCity_Route38 | Route38EcruteakGate | 1 | 1 | 1 |  |
| Gate_EcruteakCity_Route42 | Route42EcruteakGate | 1 | 1 | 1 |  |
| Gate_GoldenrodCity_Route35 | Route35GoldenrodGate | 3 | 2 | 2 | CL Randy mail errand skipped (mon-gift/plot) |
| Gate_IlexForest_Route34 | Route34IlexForestGate | 4 | 0 | 1 | PORTED. Lass added; teachers (TM12 Sweet Scent gift, no FR TM) and Butterfree skipped |
| Gate_MahoganyTown_Route43 | Route43MahoganyGate | 1 | 0 | 0 | skipped: Rocket-state text, Mahogany owner |
| Gate_NationalPark | Route35NationalParkGate | 3 | 1 | 1 | skipped: Bug-Catching Contest closed |
| Gate_Route29_Route46 | Route29Route46Gate | 2 | 2 | 2 |  |
| Gate_Route31_VioletCity | Route31VioletGate | 2 | 2 | 2 |  |
| Gate_Route40_TrainerHill_Courtyard | Route40BattleTowerGate | 2 | 0 | 2 | PORTED. CL Battle Tower gate; texts adapted to TRAINER HILL |
| Gate_Route43 | Route43Gate | 3 | 0 | 0 | skipped: Rocket thugs / Sludge Bomb plot |
| Gate_RuinsOfAlph_Route32 | Route32RuinsOfAlphGate | 3 | 1 | 3 | PORTED. Officer + Pokefan added |
| Gate_RuinsOfAlph_Route36 | Route36RuinsOfAlphGate | 2 | 2 | 4 | PORTED. Officer + Gramps (tree-state variant) added |
| AzaleaTown_PokemonCenter | AzaleaPokecenter1F | 3 | 0 | 4 | PORTED.  |
| BlackthornCity_PokemonCenter | BlackthornPokecenter1F | 3 | 2 | 4 | PORTED. Gent/Twin existed; Cooltrainer (friendship check) added |
| CherrygroveCity_PokemonCenter | CherrygrovePokecenter1F | 3 | 0 | 4 | PORTED.  |
| CianwoodPokecenter | CianwoodPokecenter1F | 3 | 0 | 4 | PORTED.  |
| EcruteakCity_PokemonCenter | EcruteakPokecenter1F | 4 | 0 | 4 | PORTED.  |
| GoldenrodCity_PokemonCenter | GoldenrodPokecenter1F | 4 | 1 | 5 | PORTED. GS Ball receptionist (ours) kept; 3 CL NPCs added (Eon Mail text dropped) |
| MahoganyTown_PokemonCenter | MahoganyPokecenter1F | 3 | 3 | 4 | PORTED. already had all 3 CL NPCs; Rocket line gets VAR_ROCKET_ARC>=6 variant |
| MtSilver_PokemonCenter | SilverCavePokecenter1F | 1 | 1 | 3 | PORTED. Meara (HnS) kept; CL Granny added |
| OlivineCity_PokemonCenter | OlivinePokecenter1F | 3 | 0 | 4 | PORTED.  |
| Route32_PokemonCenter | Route32Pokecenter1F | 2 | 0 | 3 | PORTED.  |
| VioletCity_PokemonCenter | VioletPokecenter1F | 4 | 0 | 4 | PORTED.  |
| JohtoSafariGate_PokemonCenter | none | - | 3 | 4 | PORTED. no CL counterpart; Woman/Hiker rewritten as Safari tips (Hiker: JOHTO stamp variant) |
| AzaleaTown_KurtsHouse | KurtsHouse | 5 | 2 | 2 | counts only |
| BurnedTower_1F | BurnedTower1F | 5 | 2 | 2 | counts only |
| BurnedTower_B1F | BurnedTowerB1F | 8 | 3 | 3 | counts only |
| DarkCave_NorthSide | DarkCaveBlackthornEntrance | 3 | 1 | 4 |  |
| DarkCave_SouthSide | DarkCaveVioletEntrance | 8 | 0 | 3 | counts only |
| DragonsDen_Cavern | DragonsDenB1F | 9 | 13 | 13 |  |
| DragonsDen_Entrance | DragonsDen1F | 0 | 0 | 0 |  |
| DragonsDen_Shrine | DragonShrine | 4 | 2 | 2 | counts only |
| EcruteakCity_SageOffice1 | EcruteakTinTowerEntrance | 4 | 0 | 0 | counts only |
| GoldenrodCity_BillsHouse | BillsFamilysHouse | 3 | 1 | 1 | counts only |
| GoldenrodCity_TrainStation | GoldenrodMagnetTrainStation | 2 | 0 | 0 | counts only |
| GoldenrodCity_RadioTower_1F | RadioTower1F | 6 | 1 | 1 | counts only |
| GoldenrodCity_RadioTower_2F | RadioTower2F | 11 | 2 | 2 | counts only |
| GoldenrodCity_RadioTower_3F | RadioTower3F | 7 | 2 | 2 | counts only |
| GoldenrodCity_RadioTower_4F | RadioTower4F | 7 | 3 | 3 | counts only |
| GoldenrodCity_RadioTower_5F | RadioTower5F | 6 | 5 | 5 | counts only |
| GoldenrodCity_DepartmentStore_1F | GoldenrodDeptStore1F | 4 | 3 | 3 | counts only |
| GoldenrodCity_DepartmentStore_2F | GoldenrodDeptStore2F | 3 | 2 | 2 | counts only |
| GoldenrodCity_DepartmentStore_3F | GoldenrodDeptStore3F | 2 | 2 | 2 |  |
| GoldenrodCity_DepartmentStore_4F | GoldenrodDeptStore4F | 3 | 2 | 2 | counts only |
| GoldenrodCity_DepartmentStore_5F | GoldenrodDeptStore5F | 5 | 2 | 2 | counts only |
| GoldenrodCity_DepartmentStore_6F | GoldenrodDeptStore6F | 2 | 1 | 1 | counts only |
| GoldenrodCity_DepartmentStoreBasement | GoldenrodDeptStoreB1F | 8 | 3 | 7 | counts only |
| GoldenrodCity_UndergroundEntrance | GoldenrodUndergroundSwitchRoomEntrances | 11 | 2 | 2 | counts only |
| GoldenrodCity_UndergroundTunnel | GoldenrodUnderground | 9 | 7 | 10 |  |
| GoldenrodCity_UndergroundStorage | GoldenrodUndergroundWarehouse | 7 | 2 | 5 | counts only |
| IcePath_1F | IcePath1F | 3 | 0 | 2 | counts only |
| IcePath_B1F | IcePathB1F | 1 | 0 | 2 |  |
| LakeOfRage_House1 | LakeOfRageMagikarpHouse | 1 | 0 | 0 | counts only |
| LakeOfRage_House2 | LakeOfRageHiddenPowerHouse | 1 | 0 | 0 | counts only |
| MahoganyTown_Gym | MahoganyGym | 7 | 6 | 6 | remaining gap is gym/trainer/pet/story objects (not ported) |
| MahoganyTown_House1 | MahoganyRedGyaradosSpeechHouse | 2 | 1 | 1 | counts only |
| MahoganyTown_Shop | MahoganyMart1F | 6 | 4 | 4 | counts only |
| MtMortar_1F_North | MountMortar1FOutside | 3 | 2 | 9 |  |
| MtMortar_1F_South | MountMortar1FInside | 9 | 0 | 2 | counts only |
| MtMortar_2F | MountMortar2FInside | 7 | 1 | 7 |  |
| MtMortar_B1F | MountMortarB1F | 6 | 1 | 7 |  |
| NewBarkTown_Lab | ElmsLab | 6 | 1 | 1 | counts only |
| NewBarkTown_PlayersHouse_1F | PlayersHouse1F | 5 | 0 | 0 | counts only |
| OlivineCity_Lighthouse | OlivineLighthouse1F | 2 | 11 | 16 |  |
| OlivineCity_PortOutside | OlivinePort | 7 | 3 | 3 | counts only |
| OlivineCity_PortInside | OlivinePortPassage | 1 | 4 | 4 |  |
| Route34_DayCare | DayCare | 2 | 1 | 1 | counts only |
| Route39_Barn | Route39Barn | 3 | 2 | 2 | counts only |
| Route39_FarmHouse | Route39Farmhouse | 2 | 2 | 2 |  |
| RuinsOfAlph_Lab | RuinsOfAlphResearchCenter | 4 | 2 | 2 | counts only |
| SlowpokeWell_B1F | SlowpokeWellB1F | 8 | 3 | 3 | counts only |
| SlowpokeWell_B2F | SlowpokeWellB2F | 2 | 1 | 1 | counts only |
| SproutTower_1F | SproutTower1F | 6 | 5 | 6 |  |
| SproutTower_2F | SproutTower2F | 3 | 2 | 3 |  |
| SproutTower_3F | SproutTower3F | 7 | 3 | 5 | counts only |
| TinTower_1F | TinTower1F | 10 | 3 | 3 | counts only |
| TohjoFalls_Cavern | TohjoFalls | 1 | 0 | 1 |  |
| UnionCave_1F | UnionCave1F | 9 | 5 | 9 |  |
| UnionCave_B1F | UnionCaveB1F | 6 | 4 | 6 |  |
| UnionCave_B2F | UnionCaveB2F | 6 | 3 | 6 |  |
| NationalPark_Normal | NationalPark | 14 | 6 | 8 | counts only |
| NationalPark_BugContest | NationalParkBugContest | 12 | 0 | 0 | counts only |
| MtSilver_1F_ItemRoom | none | - | 0 | 3 |  |

Unmatched (no Crystal counterpart): BellchimeTrail, CliffEdgeCave/Gate, EmbeddedTower, ReceptionGate, JohtoOutOfRegionStub, Ice Path B2F-B4F, MtSilver interiors (except Pokecenter), HnS-only gate/cave maps.

Not ported on purpose: Gyms (guides/trainers, not in scope), Radio Tower, Dept Store, Underground, Sprout/Tin Tower, Burned Tower, Kurt, Lab, Mahogany, Lake of Rage, Dragon's Den, Cianwood pharmacy, Blackthorn House3, Route39 Barn/Farmhouse, stations: owned by other agents or story; counts only.
