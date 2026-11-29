# HnS -> FireRed metatile behaviours used by the Johto interior and dungeon maps

| HnS | id | FR | id | status | blocks / maps |
|---|---|---|---|---|---|
| MB_NORMAL | 0x00 | MB_NORMAL | 0x00 | SAME | 99057 / 180 |
| MB_TALL_GRASS | 0x02 | MB_TALL_GRASS | 0x02 | SAME | 1455 / 6 |
| MB_LONG_GRASS | 0x03 | MB_TALL_GRASS | 0x02 | REMAP | 412 / 2 |
| MB_SHORT_GRASS | 0x07 | MB_NORMAL | 0x00 | REMAP | 11 / 1 |
| MB_CAVE | 0x08 | MB_CAVE | 0x08 | SAME | 35331 / 51 |
| MB_LONG_GRASS_SOUTH_EDGE | 0x09 | MB_NORMAL | 0x00 | REMAP | 64 / 2 |
| MB_INDOOR_ENCOUNTER | 0x0B | MB_INDOOR_ENCOUNTER | 0x0B | SAME | 1543 / 14 |
| MB_MOUNTAIN_TOP | 0x0C | MB_MOUNTAIN_TOP | 0x0C | SAME | 752 / 5 |
| MB_MT_PYRE_HOLE | 0x0F | MB_FALL_WARP | 0x66 | REMAP | 711 / 9 |
| MB_POND_WATER | 0x10 | MB_POND_WATER | 0x10 | SAME | 583 / 7 |
| MB_INTERIOR_DEEP_WATER | 0x11 | MB_DEEP_WATER | 0x12 | REMAP | 3 / 1 |
| MB_DEEP_WATER | 0x12 | MB_DEEP_WATER | 0x12 | SAME | 165 / 1 |
| MB_WATERFALL | 0x13 | MB_WATERFALL | 0x13 | SAME | 576 / 7 |
| MB_OCEAN_WATER | 0x15 | MB_OCEAN_WATER | 0x15 | SAME | 9835 / 24 |
| MB_PUDDLE | 0x16 | MB_PUDDLE | 0x16 | SAME | 144 / 2 |
| MB_SHALLOW_WATER | 0x17 | MB_SHALLOW_WATER | 0x17 | SAME | 63 / 1 |
| MB_ICE | 0x20 | MB_ICE | 0x23 | REMAP | 1167 / 5 |
| MB_SAND | 0x21 | MB_SAND | 0x21 | SAME | 719 / 6 |
| MB_SEAWEED_NO_SURFACING | 0x2A | MB_SEAWEED | 0x22 | REMAP | 1 / 1 |
| MB_IMPASSABLE_EAST | 0x30 | MB_IMPASSABLE_EAST | 0x30 | SAME | 101 / 37 |
| MB_IMPASSABLE_WEST | 0x31 | MB_IMPASSABLE_WEST | 0x31 | SAME | 103 / 37 |
| MB_IMPASSABLE_NORTH | 0x32 | MB_IMPASSABLE_NORTH | 0x32 | SAME | 610 / 29 |
| MB_IMPASSABLE_SOUTH | 0x33 | MB_IMPASSABLE_SOUTH | 0x33 | SAME | 60 / 6 |
| MB_JUMP_EAST | 0x38 | MB_JUMP_EAST | 0x38 | SAME | 71 / 17 |
| MB_JUMP_WEST | 0x39 | MB_JUMP_WEST | 0x39 | SAME | 81 / 13 |
| MB_JUMP_SOUTH | 0x3B | MB_JUMP_SOUTH | 0x3B | SAME | 166 / 15 |
| MB_SIDEWAYS_STAIRS_LEFT_SIDE_TOP | 0x4C | MB_NORMAL | 0x00 | NONE | 1 / 1 |
| MB_ROCK_STAIRS | 0x4F | MB_NORMAL | 0x00 | NONE | 320 / 32 |
| MB_NORTHWARD_CURRENT | 0x52 | MB_NORTHWARD_CURRENT | 0x52 | SAME | 7 / 2 |
| MB_SOUTHWARD_CURRENT | 0x53 | MB_SOUTHWARD_CURRENT | 0x53 | SAME | 1 / 1 |
| MB_NON_ANIMATED_DOOR | 0x60 | MB_CAVE_DOOR | 0x60 | REMAP | 53 / 29 |
| MB_LADDER | 0x61 | MB_LADDER | 0x61 | SAME | 88 / 37 |
| MB_EAST_ARROW_WARP | 0x62 | MB_EAST_ARROW_WARP | 0x62 | SAME | 53 / 35 |
| MB_WEST_ARROW_WARP | 0x63 | MB_WEST_ARROW_WARP | 0x63 | SAME | 55 / 32 |
| MB_SOUTH_ARROW_WARP | 0x65 | MB_SOUTH_ARROW_WARP | 0x65 | SAME | 161 / 121 |
| MB_CRACKED_FLOOR_HOLE | 0x66 | MB_FALL_WARP | 0x66 | REMAP | 4 / 1 |
| MB_AQUA_HIDEOUT_WARP | 0x67 | MB_REGULAR_WARP | 0x67 | REMAP | 17 / 4 |
| MB_ANIMATED_DOOR | 0x69 | MB_WARP_DOOR | 0x69 | REMAP | 15 / 12 |
| MB_WATER_DOOR | 0x6C | MB_NORMAL | 0x00 | NONE | 3 / 1 |
| MB_DEEP_SOUTH_WARP | 0x6E | MB_NORMAL | 0x00 | NONE | 40 / 2 |
| MB_BRIDGE_OVER_OCEAN | 0x70 | MB_NORMAL | 0x00 | NONE | 36 / 1 |
| MB_UNUSED_BRIDGE | 0x7E | MB_NORMAL | 0x00 | UNUSED | 4 / 3 |
| MB_COUNTER | 0x80 | MB_COUNTER | 0x80 | SAME | 594 / 45 |
| MB_UNUSED_81 | 0x81 | MB_NORMAL | 0x00 | UNUSED | 42 / 21 |
| MB_UNUSED_82 | 0x82 | MB_NORMAL | 0x00 | UNUSED | 74 / 10 |
| MB_PC | 0x83 | MB_PC | 0x83 | SAME | 19 / 17 |
| MB_CABLE_BOX_RESULTS_1 | 0x84 | MB_BATTLE_RECORDS | 0x8E | REMAP | 17 / 12 |
| MB_REGION_MAP | 0x85 | MB_REGION_MAP | 0x85 | SAME | 27 / 14 |
| MB_TELEVISION | 0x86 | MB_TELEVISION | 0x86 | SAME | 34 / 34 |
| MB_UNUSED_88 | 0x88 | MB_NORMAL | 0x00 | UNUSED | 6 / 3 |
| MB_SLOT_MACHINE | 0x89 | MB_NORMAL | 0x00 | NONE | 2 / 1 |
| MB_SECRET_BASE_SPOT_RED_CAVE | 0x90 | MB_NORMAL | 0x00 | NONE | 9 / 9 |
| MB_SECRET_BASE_SPOT_BROWN_CAVE_OPEN | 0x93 | MB_NORMAL | 0x00 | NONE | 2 / 1 |
| MB_SECRET_BASE_SPOT_TREE_LEFT | 0x96 | MB_NORMAL | 0x00 | NONE | 4 / 2 |
| MB_SECRET_BASE_SPOT_SHRUB_OPEN | 0x99 | MB_NORMAL | 0x00 | NONE | 1 / 1 |
| MB_SECRET_BASE_SPOT_BLUE_CAVE | 0x9A | MB_NORMAL | 0x00 | NONE | 1 / 1 |
| MB_SECRET_BASE_SPOT_TREE_RIGHT | 0x9C | MB_NORMAL | 0x00 | NONE | 3 / 1 |
| MB_UNUSED_9E | 0x9E | MB_NORMAL | 0x00 | UNUSED | 16 / 5 |
| MB_UNUSED_9F | 0x9F | MB_NORMAL | 0x00 | UNUSED | 20 / 6 |
| MB_HEADBUTT_TREE | 0xA1 | MB_NORMAL | 0x00 | NONE | 313 / 5 |
| MB_UNUSED_A3 | 0xA3 | MB_NORMAL | 0x00 | UNUSED | 1 / 1 |
| MB_CRACKED_FLOOR | 0xD2 | MB_NORMAL | 0x00 | NONE | 72 / 2 |
| MB_BOOKSHELF | 0xE1 | MB_BOOKSHELF | 0x81 | REMAP | 27 / 14 |
| MB_SHOP_SHELF | 0xE5 | MB_POKEMART_SHELF | 0x82 | REMAP | 108 / 6 |

Behaviours with NO FR equivalent used by these maps (mapped to MB_NORMAL or nearest):

- MB_SIDEWAYS_STAIRS_LEFT_SIDE_TOP: 1 blocks in NewBarkTown_PlayersHouse_2F
- MB_ROCK_STAIRS: 320 blocks in BurnedTower_B1F, CianwoodGym, CliffEdgeGate, DarkCave_NorthSide, DarkCave_SouthSide, DragonsDen_Cavern, IcePath_1F, IcePath_B1F, IcePath_B3F, IcePath_B4F, MtMortar_1F_North, MtMortar_1F_South, MtMortar_2F, MtMortar_B1F, MtSilver_1F_MoltresRoom, MtSilver_1F_WaterfallRoom, MtSilver_2F, MtSilver_3F, MtSilver_MountainSide, MtSilver_Outside, MtSilver_Snow, MtSilver_SummitDay, SlowpokeWell_B1F, SlowpokeWell_B2F, TohjoFalls_Cavern, UnionCave_1F, UnionCave_B1F, UnionCave_B2F, WhirlIslands_1F, WhirlIslands_B1F, WhirlIslands_Descent, WhirlIslands_LugiaChamber
- MB_WATER_DOOR: 3 blocks in OlivineCity_Lighthouse
- MB_DEEP_SOUTH_WARP: 40 blocks in GoldenrodCity_UndergroundEntrance, GoldenrodCity_UndergroundTunnel
- MB_BRIDGE_OVER_OCEAN: 36 blocks in WhirlIslands_Descent
- MB_UNUSED_BRIDGE: 4 blocks in NationalPark_BugContest, NationalPark_Normal, RuinsOfAlph_Outside
- MB_UNUSED_81: 42 blocks in AzaleaTown_KurtsHouse, BlackthornCity_House1, BlackthornCity_House3, CherrygroveCity_House1, CianwoodHouse1, CianwoodHouse3, EcruteakCity_House1, GoldenrodCity_House1, GoldenrodCity_House3, LakeOfRage_House1, MahoganyTown_House1, NewBarkTown_House2, NewBarkTown_PlayersHouse_2F, OlivineCity_House1, OlivineCity_House3, Route26_House1, Route27_House, Route28_House, Route30_House, Route39_FarmHouse, VioletCity_House1
- MB_UNUSED_82: 74 blocks in AzaleaTown_Mart, BlackthornCity_Mart, CherrygroveCity_Mart, EcruteakCity_Mart, GoldenrodCity_DepartmentStore_2F, GoldenrodCity_DepartmentStore_3F, GoldenrodCity_DepartmentStore_4F, GoldenrodCity_GameCorner, OlivineCity_Mart, VioletCity_Mart
- MB_UNUSED_88: 6 blocks in GoldenrodCity_FlowerShop, Route34_DayCare, VioletCity_TrainerSchool
- MB_SLOT_MACHINE: 2 blocks in NewBarkTown_PlayersHouse_1F
- MB_SECRET_BASE_SPOT_RED_CAVE: 9 blocks in BlackthornCity_House2, CherrygroveCity_House2, CianwoodHouse2, EcruteakCity_House2, GoldenrodCity_House2, LakeOfRage_House2, OlivineCity_House2, Route26_House2, VioletCity_House2
- MB_SECRET_BASE_SPOT_BROWN_CAVE_OPEN: 2 blocks in GoldenrodCity_DepartmentStoreBasement
- MB_SECRET_BASE_SPOT_TREE_LEFT: 4 blocks in RocketHideout_B1F, RocketHideout_B2F
- MB_SECRET_BASE_SPOT_SHRUB_OPEN: 1 blocks in OlivineCity_Cafe
- MB_SECRET_BASE_SPOT_BLUE_CAVE: 1 blocks in GoldenrodCity_DepartmentStore_7F
- MB_SECRET_BASE_SPOT_TREE_RIGHT: 3 blocks in NewBarkTown_Lab
- MB_UNUSED_9E: 16 blocks in GoldenrodCity_RadioTower_2F, RocketHideout_B1F, RocketHideout_B3F, Route30_MrPokemonsHouse, RuinsOfAlph_Lab
- MB_UNUSED_9F: 20 blocks in CianwoodShop, GoldenrodCity_BikeShop, GoldenrodCity_DepartmentStore_2F, GoldenrodCity_DepartmentStore_4F, GoldenrodCity_DepartmentStore_6F, TinTower_RoofDay
- MB_HEADBUTT_TREE: 313 blocks in GoldenrodCity_DepartmentStore_7F, IlexForest, MtSilver_MountainSide, MtSilver_Outside, RuinsOfAlph_Outside
- MB_UNUSED_A3: 1 blocks in OlivineCity_PortInside
- MB_CRACKED_FLOOR: 72 blocks in IcePath_B1F, IcePath_B3F
