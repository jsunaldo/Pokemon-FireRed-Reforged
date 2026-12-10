# Empty / under-populated interior audit (v3-emptysweep, 2026-12-10)

Tool: `python3 tools_hns/check_empty_interiors.py` (exit 1 on any EMPTY / GATED / UNDER / DOORLESS not in `tools_hns/empty_interiors_ignore.json`; every ignore carries a reason).
Scope: 586 indoor maps, 567 enterable (reachable by warps from an overworld map). Johto compared with Crystal Legacy / pokecrystal (pairing in `tools_hns/empty_interiors_pairs.json`),
Hoenn with pokeemerald (same names). People = every object except item balls, boulders, rocks, trees, dolls, scripted placeholders; nurses and clerks are excluded on both sides.
A map whose people all hide behind a story flag is flagged GATED (this is how the Radio Tower floors, empty in the normal game state, were found).

Filled maps (people before -> after, Crystal/Emerald original). Radio Tower "before" counted only Rockets, who exist only while VAR_ROCKET_ARC is 3..5, so the floors were empty in every other state.

| map | people before | people after | original | source |
|---|---|---|---|---|
| EcruteakCity_SageOffice1 | 0 | 3 | 4 | HnS Tin Tower sages (SageB/C + gate sage standing aside) |
| EcruteakCity_SageOffice2 | 0 | 2 | 6 | Crystal WiseTriosRoom lore (Sage3/Masa) |
| Gate_Route43 | 0 | 1 | 3 | Crystal Route43Gate officer (TM36 Sludge Bomb gift, once) |
| Gate_MahoganyTown_Route43 | 0 | 1 | 1 | Crystal Route43MahoganyGate officer (VAR_ROCKET_ARC>=3 variant) |
| NewBarkTown_PlayersHouse_1F | 0 | 1 | 5 | Crystal PlayersHouse1F, adapted: GOLD's mother (no Mom/home for the player) |
| Route26_House2 | 0 | 1 | - | no Crystal NPC (book room only); resident added |
| Route114_LanettesHouse | 0 | 1 | 1 | Emerald Lanette (advice text, no decoration gift) |
| GoldenrodCity_RadioTower_1F | 1 | 4 | 5 | Crystal RadioTower1F civilians (receptionist, 2 fans) |
| GoldenrodCity_RadioTower_2F | 2 | 5 | 10 | Crystal RadioTower2F (nerd, teacher, Jigglypuff) |
| GoldenrodCity_RadioTower_3F | 2 | 4 | 7 | Crystal RadioTower3F (nerd, guide) |
| GoldenrodCity_RadioTower_4F | 3 | 6 | 7 | Crystal RadioTower4F (fisher, Mary, Meowth) |
| GoldenrodCity_RadioTower_5F | 5 | 6 | 5 | Crystal RadioTower5F (Ben; DIRECTOR visible before the Rocket arc) |
| CherrygroveCity_House2 | 1 | 3 | 2 | Crystal CherrygroveEvolutionSpeechHouse (Lass, Youngster) |
| GoldenrodCity_BillsHouse | 1 | 3 | 3 | Crystal BillsFamilysHouse (mother, sister; no phone text) |
| MahoganyTown_House1 | 1 | 2 | 2 | Crystal MahoganyRedGyaradosSpeechHouse (Teacher) |
| Gate_IlexForest_Route34 | 1 | 2 | 4 | Crystal Route34IlexForestGate (Teacher, no TM) |
| GoldenrodCity_DepartmentStore_5F | 2 | 3 | 4 | Crystal GoldenrodDeptStore5F (Pokefan) |
| GoldenrodCity_DepartmentStoreBasement | 3 | 4 | 4 | Crystal GoldenrodDeptStoreB1F (Machop) |

Radio Tower civilians hide only during the Rocket takeover (new `FLAG_HIDE_RADIO_TOWER_CIVILIANS`, FLAG_EXT_GENERAL 1862, set/cleared by `EventScript_RadioTowerTakeoverFlags`);
the real DIRECTOR now also sits in his office before the arc (arc < 3) with Crystal's greeting. `FLAG_GOT_ROUTE43_GATE_TM` = FLAG_EXT_GENERAL 1863.

Not ported (function, listed in the ignore file): Lucky Number show, Radio Card quiz, Buena password show, Mary's Pink Bow, SUNNY DAY gift, Route 43 Rocket toll scene,
Lanette's Lotad doll (no decorations in FRLG), Randy's mail errand, fossil revival, Unown printer, Sweet Scent TM, Day Care.

## Ignored (with reason)

| map | flag | reason |
|---|---|---|
| AzaleaTown_House1 | UNDER | CL Farfetch'd pet has no FRLG overworld sprite; Boss and Apprentice are present |
| AzaleaTown_KurtsHouse | UNDER | Kurt's house is a hard exclusion owned by the Celebi/GS Ball work; Kurt + granddaughter are present, CL extras are Apricorn/story objects |
| BlackthornCity_House2 | UNDER | CL Dratini pet has no overworld sprite; the Granny is present |
| CianwoodHouse1 | UNDER | CL Teacher/Twin/Lass of this house were ported into CianwoodHouse2 (HnS house merge); the Hermit stays here |
| EcruteakCity_PokemonCenter | UNDER | CL's 4th NPC is BILL's Ecruteak visit; BILL is at his family's house in Goldenrod in this story (REGIONS_PLAN) |
| EcruteakCity_SageOffice1 | UNDER | CL's second blocker sage is replaced by the CLEAR BELL gate on Tin Tower 1F; three sages stand here (gate sage stands aside) |
| EcruteakCity_SageOffice2 | UNDER | CL WISE TRIO room: the other 4 sages are the Suicune/Koji battle-and-passage plot objects; HnS has no objects in this passage, 2 lore sages added |
| EcruteakCity_Theater | UNDER | CL Rhydon pet has no overworld sprite and the Surf-guide gentleman teaches an HM (HMs are key items here) |
| Gate_GoldenrodCity_Route35 | UNDER | CL officer is Randy's mail-delivery mon-gift errand (excluded: mon gifts) |
| Gate_IlexForest_Route34 | UNDER | CL second teacher is a duplicate of the first; Butterfree pet has no sprite; TM12 SWEET SCENT does not exist in FRLG; teacher + lass present |
| Gate_NationalPark | UNDER | CL officer + youngster belong to the Bug-Catching Contest, which is closed in this story |
| Gate_Route43 | UNDER | CL's two toll grunts are the Team Rocket Lake of Rage takeover; the Rocket arc here has no toll scene. The officer (with the TM36 gift) is present |
| GoldenrodCity_DepartmentStoreElevator | EMPTY | empty in Crystal too: elevator |
| GoldenrodCity_DepartmentStore_4F | UNDER | CL Game Boy kid's text describes Crystal Legacy evolution/stat changes that are not true in this game; clerk, bug catcher and cooltrainer are present |
| GoldenrodCity_DepartmentStore_5F | UNDER | CL receptionist is the happiness-TM lady (Sunday/clock gate) and Carrie explains MYSTERY GIFT (no feature); clerk, cooltrainer, hiker, trade fan present |
| GoldenrodCity_FlowerShop | UNDER | CL Floria/berry clerk are the SQUIRTBOTTLE plot + berry mart, owned by the Sudowoodo work; owner is present |
| GoldenrodCity_GameCorner | UNDER | CL move-tutor pokefan and prize receptionists need the shop/tutor engine (not ported); 8 patrons present |
| GoldenrodCity_RadioTower_1F | UNDER | CL Lucky Number gentleman (weekly clock) and Radio Card woman (Pokegear) are excluded features; receptionist + 2 fans present |
| GoldenrodCity_RadioTower_2F | UNDER | CL Buena PASSWORD show + prize receptionist + two blackbelt stair guards are Pokegear/clock/plot features; 3 civilians present |
| GoldenrodCity_RadioTower_3F | UNDER | CL cooltrainer F is the SUNNY DAY gift tied to the Rocket rescue; scientist/guide present |
| GoldenrodCity_RadioTower_4F | UNDER | CL Mary's Pink Bow gift is tied to the Rocket rescue; fisher, Mary and Meowth present |
| GoldenrodCity_UndergroundEntrance | UNDER | CL objects here are Rocket grunts, burglars and the Silver rival scene (plot); picnicker + camper present |
| GoldenrodCity_UndergroundStorage | * | Crystal: only Rocket grunts and the captive Director live here; the Rockets have fled in this story (FLAG_HIDE_FLED_ROCKETS), item balls remain |
| GoldenrodCity_UndergroundSwitches | * | Crystal: only Rocket grunts and burglars live here; they fled in this story (FLAG_HIDE_FLED_ROCKETS), item balls remain |
| MahoganyTown_Shop | UNDER | CL Lance/disguised Giovanni/Dragonite are the Rocket-arc scene objects (present as Lance/Ariana/guard objects here) |
| NewBarkTown_PlayersHouse_1F | UNDER | CL has four copies of the player's Mom (one per scene state) plus the neighbor; the player is not from New Bark so one occupant (GOLD's mother) is right |
| NewBarkTown_PlayersHouse_2F | EMPTY | CL bedroom holds only decoration objects (console, dolls); the NES sign remains. Nobody lives upstairs |
| Route30_MrPokemonsHouse | UNDER | CL second object is PROF. OAK (EGG/Red Scale story scene); MR. POKEMON is present |
| Route34_DayCare | UNDER | Day Care is closed in this story (BRIEF); the Day Care woman is present |
| RuinsOfAlph_Lab | UNDER | CL fossil scientist and Unown-printer scientist need the fossil revival / Unown dex engine (not ported); 2 scientists present |
| SproutTower_3F | UNDER | CL extra object is the Silver rival scene; 4 sages present |
| VioletCity_PokemonCenter | UNDER | CL 4th NPC is ELM's aide (Mystery Egg plot, Elm gives no starter here) |
| VioletCity_TrainerSchool | UNDER | CL student texts describe Crystal Legacy stat/evolution changes that are not claimed true here (planning/johto_missing_npcs.md); Earl + 2 students present |
| EverGrandeCity_Hall* | EMPTY | walk-through corridor between the Elite Four rooms, empty in Emerald too |
| EverGrandeCity_PokemonCenter_1F | UNDER | Emerald's third person is SCOTT (Battle Frontier scout plot, excluded in Hoenn) |
| LilycoveCity_ContestLobby | UNDER | Emerald's missing objects are contest receptionists, the Blend Master group and a reporter (contests/Berry Blender are not in FRLG) |
| LilycoveCity_CoveLilyMotel_2F | UNDER | Emerald's missing object is SCOTT (plot) |
| LilycoveCity_DepartmentStoreRooftop | UNDER | Emerald's missing object is the rooftop sale woman (daily clock vendor) |
| LilycoveCity_Harbor | UNDER | Emerald's missing object is the S.S. Tidal ferry attendant (ferry not in FRLG Hoenn port); a sailor is present |
| LilycoveCity_LilycoveMuseum_2F | UNDER | Emerald's missing object is the rich boy tourist (hidden by FLAG_HIDE_LILYCOVE_MUSEUM_TOURISTS in Emerald's normal state) |
| LilycoveCity_PokemonTrainerFanClub | UNDER | Emerald's missing object is the interviewer (story-gated) |
| LittlerootTown_BrendansHouse_1F | UNDER | Emerald's missing object is the player's Mom (the player is not from Littleroot); 4 occupants remain |
| LittlerootTown_MaysHouse_1F | UNDER | Emerald's missing object is the player's Mom (the player is not from Littleroot); 4 occupants remain |
| LittlerootTown_*_2F | EMPTY | bedroom: Emerald's only object is the rival-visit scene object (plot); dolls and the PC remain |
| MossdeepCity_GameCorner_B1F | EMPTY | empty in Emerald too: only a scripted placeholder object |
| MossdeepCity_SpaceCenter_1F | UNDER | Emerald's missing objects are Steven and the Magma note guy (plot) |
| MossdeepCity_SpaceCenter_2F | UNDER | Emerald's missing objects are Team Magma, Maxie and Steven (plot, removed on purpose) |
| MossdeepCity_StevensHouse | UNDER | Emerald's missing object is the invisible letter ninja boy (plot) |
| Route110_SeasideCyclingRoad*Entrance | EMPTY | empty in Emerald too: the bike check is a coord event, no NPC |
| Route110_TrickHouseCorridor | EMPTY | empty in Emerald too: walk-through puzzle corridor |
| Route110_TrickHouseEntrance | EMPTY | Trick Master hide-and-seek is replaced by the door scroll in v3 (see the map script comment); Emerald's Trick Master is hidden here too until found |
| Route110_TrickHousePuzzle1 | UNDER | Emerald's extra objects are trick-room trainers/statues of puzzle variants not used by the v3 puzzle layout |
| Route110_TrickHouseEnd | GATED | the Trick Master here is gated on FLAG_TRICK_HOUSE_MASTER_GONE exactly as in Emerald |
| RustboroCity_PokemonSchool | UNDER | Emerald's missing object is SCOTT (plot) |
| SlateportCity_OceanicMuseum_1F | UNDER | Emerald's missing objects are the Team Aqua museum grunts and a reporter (plot, hidden by flag in Emerald's normal state) |
| SlateportCity_OceanicMuseum_2F | UNDER | Emerald's missing object is Captain Stern (plot-gated) |
| SlateportCity_SternsShipyard_1F | UNDER | Emerald's missing object is Mr. Briney (plot-gated) |
| SootopolisCity_MysteryEventsHouse_B1F | EMPTY | empty in Emerald too: Mystery Events (e-Reader) room |
| VerdanturfTown_WandasHouse | UNDER | Emerald's missing object is Wally (plot-gated) |
| FallarborTown | DOORLESS | Battle Tent lobbies are not in the FRLG port (Battle Frontier is removed); the tent door is decorative |
| SlateportCity | DOORLESS | Battle Tent lobbies are not in the FRLG port (Battle Frontier is removed); the tent door is decorative |
| VerdanturfTown | DOORLESS | Battle Tent lobbies are not in the FRLG port (Battle Frontier is removed); the tent door is decorative |
| TrainerHill_Courtyard | DOORLESS | Battle Tent lobbies are not in the FRLG port (Battle Frontier is removed); the tent door is decorative |

## Enterable but unreachable (listed, not checked)
BattleColosseum_2P/4P, RecordCorner (link rooms), HoennOutOfRegionStub, MahoganyHideout_B1F-B3F (hideout disconnected by the Rocket arc), Route110_TrickHousePuzzle2-8 (entered by script from puzzle 1 / entrance),
Route119_SecretBase, Route19/Route23/Route6/SevenIsland_UnusedHouse (vanilla unused houses).

## Kanto / Sevii
Skipped on purpose (Jason: leave Kanto alone). Empty Kanto interiors are all empty in vanilla FRLG too: elevators, Celadon Condominiums roof, Pallet 2F bedroom, S.S. Anne B1F corridor, underground tunnels.

## Doors
DOORLESS compares each overworld door metatile with no warp against the source map (HnS / Emerald): only the Battle Tent doors (Fallarbor, Slateport, Verdanturf, Trainer Hill courtyard) lost their warp, by design.
Every other doorless door is also doorless in HGSS (decorative).
