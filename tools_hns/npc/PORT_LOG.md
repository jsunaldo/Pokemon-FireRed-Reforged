# Ambient NPC port log (v3-npc)

Specs: `specs/<Map>.json`; `apply.py` writes map.json/scripts.inc (marker block per map) and flags in `flags.h` (FLAG_EXT_GENERAL 256+, see `flags_alloc.json`). `validate.py` is the checker.

| Map | Restored | Skipped | Skip reasons |
|---|---|---|---|
| AzaleaTown | 0 | 12 | excluded Kurt; excluded Rocket; excluded Silver; excluded overworld mon; exists |
| AzaleaTown_Gym | 0 | 0 |  |
| AzaleaTown_House1 | 2 | 0 |  |
| BlackthornCity | 1 | 2 | clock (weekday); excluded (Dragon's Den) |
| BlackthornCity_House2 | 0 | 1 | mon-gift (trade) |
| BlackthornCity_House3 | 0 | 2 | engine |
| CherrygroveCity | 3 | 2 | plot (Silver); plot (rookie tour) |
| CherrygroveCity_House1 | 2 | 0 |  |
| CherrygroveCity_House2 | 1 | 0 |  |
| CherrygroveCity_House3 | 2 | 0 |  |
| CianwoodCity | 4 | 2 | plot |
| CianwoodHouse1 | 1 | 0 |  |
| CianwoodHouse2 | 2 | 1 | none-fits (silver wing/legendary) |
| CianwoodHouse3 | 0 | 1 | mon-gift |
| CliffEdgeGate | 1 | 2 | plot |
| EcruteakCity | 2 | 7 | burned-tower legend; burned-tower/beasts; burned-tower/tin-tower lore; excluded (Lake of Rage); plot; plot (Ampharos flag); plot (Silver) |
| EcruteakCity_Gym | 0 | 0 |  |
| EcruteakCity_House1 | 2 | 0 |  |
| EcruteakCity_House2 | 1 | 0 |  |
| EcruteakCity_SageOffice1 | 0 | 3 | tin-tower |
| EcruteakCity_Theater | 8 | 3 | hm (Surf gift); plot; plot/trainer |
| Gate_AzaleaTown_IlexForest | 2 | 0 |  |
| Gate_EcruteakCity_Route38 | 1 | 0 |  |
| Gate_EcruteakCity_Route42 | 1 | 0 |  |
| Gate_GoldenrodCity_Route35 | 2 | 2 | mon-gift mail delivery; mon-gift, off-map tile |
| Gate_IlexForest_Route34 | 0 | 1 | excluded shrine |
| Gate_NationalPark | 1 | 5 | contest |
| Gate_Route29_Route46 | 2 | 0 |  |
| Gate_Route31_VioletCity | 2 | 0 |  |
| Gate_Route40_TrainerHill_Courtyard | 0 | 1 | engine (tutor script not in ROM) |
| Gate_Route43 | 0 | 3 | blocked tile + Rocket plot; plot (Rocket) |
| Gate_RuinsOfAlph_Route32 | 1 | 0 |  |
| Gate_RuinsOfAlph_Route36 | 2 | 1 | blocked tile |
| GoldenrodCity | 8 | 11 | excluded Rocket; plot |
| GoldenrodCity_BikeShop | 1 | 1 | engine gear-change tip |
| GoldenrodCity_DepartmentStoreBasement | 3 | 0 |  |
| GoldenrodCity_DepartmentStore_1F | 3 | 1 | blocked counter tile |
| GoldenrodCity_DepartmentStore_2F | 2 | 2 | clerk done; phone |
| GoldenrodCity_DepartmentStore_3F | 2 | 1 | clerk done |
| GoldenrodCity_DepartmentStore_4F | 2 | 1 | clerk done |
| GoldenrodCity_DepartmentStore_5F | 1 | 4 | clerk done; engine friendship special missing, Retur; plot refs missing lady |
| GoldenrodCity_DepartmentStore_6F | 1 | 2 | mon-gift trade; radio |
| GoldenrodCity_DepartmentStore_7F | 4 | 0 |  |
| GoldenrodCity_GameCorner | 8 | 1 | excluded prize clerk |
| GoldenrodCity_House1 | 1 | 0 |  |
| GoldenrodCity_House2 | 2 | 0 |  |
| GoldenrodCity_House3 | 2 | 1 | engine friendship special missing |
| GoldenrodCity_UndergroundEntrance | 2 | 0 |  |
| GoldenrodCity_UndergroundStorage | 0 | 1 | plot |
| GoldenrodCity_UndergroundSwitches | 0 | 1 | plot Silver |
| GoldenrodCity_UndergroundTunnel | 0 | 4 | clerk shop; clock daily haircut special missing; none-fits no script |
| IlexForest | 0 | 7 | engine tutor missing; engine tutor missing, headbutt; excluded Celebi; plot |
| MahoganyTown_House1 | 0 | 1 | radio |
| Mahoganytown | 2 | 2 | none-fits (RAGECANDYBAR sale); plot (hide flag, Lake of Rage) |
| NationalPark_Normal | 2 | 2 | blocked tile |
| NewBarkTown | 2 | 1 | plot (rival scene) |
| NewBarkTown_House1 | 2 | 0 |  |
| NewBarkTown_House2 | 2 | 0 |  |
| NewBarkTown_PlayersHouse_1F | 0 | 1 | excluded (Mom's friend, Gold's home) |
| OlivineCity | 2 | 5 | engine (tutor script not in ROM); none-fits (no script); phone (Pokegear); plot (Silver); radio/engine (ticket) |
| OlivineCity_Cafe | 2 | 1 | excluded (clerk exists at same tile) |
| OlivineCity_Gym | 2 | 0 |  |
| OlivineCity_House1 | 0 | 1 | mon-gift (in-game trade) |
| OlivineCity_House2 | 2 | 0 |  |
| OlivineCity_House3 | 1 | 0 |  |
| OlivineCity_Lighthouse | 2 | 0 |  |
| OlivineCity_PortInside | 0 | 1 | engine (S.S. Aqua ferry) |
| OlivineCity_PortOutside | 2 | 0 |  |
| ReceptionGate | 0 | 2 | link-area |
| Route26_House1 | 1 | 0 |  |
| Route27_House | 1 | 0 |  |
| Route28_House | 1 | 0 |  |
| Route29 | 4 | 2 | clock (day/night); clock (weekday) |
| Route30 | 2 | 1 | plot (scripted battle scene) |
| Route30_House | 1 | 0 |  |
| Route30_MrPokemonsHouse | 1 | 1 | plot (duplicate, egg state) |
| Route31 | 3 | 0 |  |
| Route32 | 3 | 2 | clock (weekday); none-fits (dev cameo, beginner tip) |
| Route33 | 1 | 0 |  |
| Route34 | 0 | 1 | excluded Day-Care |
| Route35 | 0 | 0 |  |
| Route36 | 0 | 3 | clock weekday; excluded beast aura text; plot HM key item |
| Route37 | 0 | 1 | clock weekday |
| Route38 | 0 | 2 | none-fits (no script) |
| Route39 | 1 | 1 | phone (match call) |
| Route39_Barn | 2 | 0 |  |
| Route39_FarmHouse | 2 | 0 |  |
| Route40 | 2 | 1 | clock (weekday) |
| Route42 | 0 | 2 | plot (Eusine/beasts); trainer |
| Route43 | 0 | 0 |  |
| Route47 | 0 | 1 | plot (hide flag) |
| RuinsOfAlph_Outside | 3 | 0 |  |
| VioletCity | 4 | 2 | plot (guided tour to school); plot (kimono girl) |
| VioletCity_House1 | 1 | 1 | mon-gift (in-game trade) |
| VioletCity_House2 | 2 | 0 |  |
| VioletCity_TrainerSchool | 2 | 1 | none-fits (unverified evolution levels) |

## Gifts

| Map | Item | Qty | Flag |
|---|---|---|---|
| AzaleaTown_House1 | ITEM_CHARCOAL | FLAG_JNPC_AZALEATOWN_HOUSE1_APPRENTICE | 1 |
| CherrygroveCity | ITEM_MYSTIC_WATER | FLAG_JNPC_CHERRYGROVE_FISHERMAN | 1 |
| OlivineCity_House3 | ITEM_GOOD_ROD | FLAG_JNPC_OLIVINEHOUSE3_FISHER | 1 |
| Route27_House | ITEM_TM37_SANDSTORM | FLAG_JNPC_ROUTE27_WOMAN | 1 |
| Route28_House | ITEM_TM47_STEEL_WING | FLAG_JNPC_ROUTE28_CELEBRITY | 1 |
| Route30_House | ITEM_CHERI_BERRY | FLAG_JNPC_ROUTE30_BERRYMAN | 1 |
| Route32 | ITEM_TM05_ROAR | FLAG_JNPC_ROUTE32_ROAR | 1 |
| Route39_FarmHouse | ITEM_MOOMOO_MILK | FLAG_JNPC_ROUTE39FARM_FARMERF | 1 |

## Not done (left for later)
- Maps with no spec had no restorable candidates: Route26/26North/27/28 outdoor, Route35, Route41 (already 34 objects), Route43-46/48, Gyms without guides.
- Item balls, breakable rocks, berry trees, overworld Pokemon, light sprites: need persistent flags / sprites FR lacks (not NPCs).
- Skipped by design: phone, radio, clock/weekday NPCs (no RTC), Pokemon gifts/trades/eggs, tutors whose scripts are absent in this ROM (Headbutt, Fury Cutter, Substitute, Metronome, Move Deleter/Relearner), friendship raters, Rocket-takeover plot NPCs, Magnet Train station, dungeons (caves, towers, Sprout, Union, Ice Path, Mt. Mortar, Ruins interiors).
- Open decisions: Good Rod gift in OlivineCity_House3; free party heals (Route26_House1, National Park teacher); Goldenrod Game Corner coin clerk reuse.
