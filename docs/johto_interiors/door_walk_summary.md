# Door walks (16 sample doors, harness int_run.py doors)

| # | door | from -> to | result | detail |
|---|---|---|---|---|
| 1 | town_house | NewBarkTown -> NewBarkTown_PlayersHouse_1F | PASS | arrive (9, 8) exp (9, 8) | return (20, 12) exp (20, 11) |
| 2 | stairs_1F-2F | NewBarkTown_PlayersHouse_1F -> NewBarkTown_PlayersHouse_2F | PASS | arrive (9, 2) exp (9, 2) | return (10, 2) exp (10, 2) |
| 3 | pokemon_center | CherrygroveCity -> CherrygroveCity_PokemonCenter | PASS | arrive (7, 8) exp (7, 8) | return (47, 8) exp (47, 7) |
| 4 | mart | CherrygroveCity -> CherrygroveCity_Mart | PASS | arrive (4, 7) exp (4, 7) | return (41, 8) exp (41, 7) |
| 5 | GYM | VioletCity -> VioletCity_Gym | PASS | arrive (9, 19) exp (9, 19) | return (23, 37) exp (23, 36) |
| 6 | dungeon | VioletCity -> SproutTower_1F | PASS | arrive (10, 16) exp (10, 16) | return (30, 14) exp (30, 13) |
| 7 | dungeon_ladder | SproutTower_1F -> SproutTower_2F | PASS | arrive (6, 4) exp (6, 4) | return (19, 4) exp (19, 4) |
| 8 | dept_store | GoldenrodCity -> GoldenrodCity_DepartmentStore_1F | PASS | arrive (15, 11) exp (15, 11) | return (39, 37) exp (39, 36) |
| 9 | dept_store_elevator | GoldenrodCity_DepartmentStore_1F -> GoldenrodCity_DepartmentStoreElevator | EXPECTED-FAIL | never entered [] Elevator entry is script-driven in HnS (coord trigger at (9,5) runs GoldenrodDeptElevator_EventScript_Elevator, dropped with plot scripts, see dropped_scripts.json); the warp tile is impassable (collision 1, behavior 0). Not enterable until the script is ported. Elevator map itself loads (smoke pass). |
| 10 | dungeon | Route32 -> UnionCave_1F | PASS | arrive (32, 7) exp (32, 7) | return (17, 92) exp (17, 91) |
| 11 | dungeon_ladder | UnionCave_1F -> UnionCave_B1F | PASS | arrive (9, 22) exp (9, 22) | return (10, 30) exp (10, 30) |
| 12 | gate | Route29 -> Gate_Route29_Route46 | PASS | arrive (7, 9) exp (7, 9) | return (34, 11) exp (34, 10) |
| 13 | gate | AzaleaTown -> Gate_AzaleaTown_IlexForest | PASS | arrive (11, 5) exp (11, 5) | return (8, 16) exp (8, 16) |
| 14 | GYM_2 | EcruteakCity -> EcruteakCity_Gym | PASS | arrive (10, 46) exp (10, 46) | return (20, 49) exp (20, 48) |
| 15 | lighthouse | OlivineCity -> OlivineCity_Lighthouse | PASS | arrive (14, 18) exp (14, 18) | return (39, 50) exp (39, 49) |
| 16 | pokemon_center_2 | EcruteakCity -> EcruteakCity_PokemonCenter | PASS | arrive (7, 8) exp (7, 8) | return (39, 48) exp (39, 47) |
