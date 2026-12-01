# Sevii Islands wild revamp (v3)

Branch `v3-sevii-wild`. Reproduce with `python3 tools_hns/sevii/apply_sevii.py <vanilla wild_encounters.json>`
(vanilla = `git show 393a3898e^:src/data/wild_encounters.json`, pret's upstream). Both the FireRed and LeafGreen
tables are rewritten; this report shows FireRed (LeafGreen gets the same species with its own vanilla slots).

## What changed

1. **Gen 2-3 filler removed.** 24 Sevii map tables (grass/surf/rock smash/fishing; every other Sevii table was already vanilla) are back to FRLG's own species.
   109 Gen 2-3 species no longer appear anywhere in Sevii; Gen 2-3 species that FRLG itself places in Sevii
   (Sentret, Hoppip, Phanpy, Larvitar, Mareep, Wooper, Murkrow, Natu, Wobbuffet, Skarmory, Delibird, Swinub, ...)
   remain.
2. **Levels.** Each restored slot uses `max(vanilla level, the v2 slot's level)`, so Sevii keeps the hack's 40-50
   band (a vanilla Sentret 10 becomes Sentret 44) and vanilla's own higher levels (Dewgong 53) are kept.
   Altering Cave variants 1-3 are exact vanilla, to match untouched variants 4-9.
3. **Gen 1 additions (rare slots):**

| Species | Where | Slot |
|---|---|---|
| Lapras | Icefall Cave Back surf Lv40-47 | 4% + 1% |
| Lapras | Icefall Cave Entrance surf Lv40-45 | 1% |
| Kabuto | Sevault Canyon rock smash Lv40-45 | 5% |
| Omanyte | Sevault Canyon rock smash Lv40-45 | 4% |
| Aerodactyl | Sevault Canyon grass Lv45 | 1% |
| Omanyte / Kabuto | Tanoby Ruins super rod Lv40-45 | 4% / 1% |
| Snorlax | Berry Forest grass Lv40 | 1% |
| Chansey / Tauros / Kangaskhan | Five Isle Meadow grass Lv44-47 | 4% / 4% / 1% |
| Kangaskhan / Tauros / Chansey | Water Path grass Lv44-47 | 4% / 4% / 1% |
| Electabuzz | Cape Brink grass Lv38 | 1% |
| Porygon | Five Isle Meadow grass Lv40-45 (fallback, see below) | 1% |

**Porygon fallback.** Five Island Rocket Warehouse cannot host a wild table: its tilesets (Building + Silph Co.)
have no land-encounter metatiles, and the engine only rolls encounters on tiles whose metatile attribute is
`TILE_ENCOUNTER_LAND`/`WATER`. Fixing that needs a tileset edit (out of scope: wild tables only). Porygon is
therefore in Five Isle Meadow grass, the field the warehouse entrance opens onto.

Not touched: Three Island Port keeps its v2 Nidoran M table (a Gen 1 patch, not Gen 2-3 filler); Cinnabar Island is
Kanto proper; legendary statics belong to another branch.

## Coverage (`tools_hns/babies/coverage_regions.py`)

| Region | Before | After |
|---|---|---|
| Kanto/Sevii (Gen 1) | 142/151, event-only 9, gaps 0 | 146/151, event-only 5, gaps 0 |
| Johto (Gen 2) | 94/100, event-only 6, gaps 0 | unchanged, gaps 0 |
| Hoenn (Gen 3) | 125/135, event-only 10, gaps 0 | unchanged, gaps 0 |

Lapras, Porygon, Aerodactyl and Snorlax moved from "event-only" to wild. Remaining Kanto event-only: Articuno,
Zapdos, Moltres, Mewtwo, Mew.

The coverage script scores Sevii as Kanto, so Johto/Hoenn were never leaning on Sevii. Direct check: every one of
the 109 removed species is wild in its home region, or is an evolution of a species that is
(wild pre-evo only: Azumarill, Sunflora, Granbull, Masquerain, Claydol, Crawdaunt, Milotic, Walrein, Dusclops,
Banette, Kirlia). Nothing was kept in Sevii for coverage.

Removed Gen 2: Chikorita, Cyndaquil, Totodile, Hoothoot, Chinchou, Lanturn, Togepi, Xatu, Flaaffy, Ampharos,
Azumarill, Sudowoodo, Sunkern, Sunflora, Quagsire, Girafarig, Forretress, Dunsparce, Gligar, Snubbull, Granbull,
Piloswine, Corsola, Smoochum, Miltank. Removed Gen 3: the 84 others (all starters Treecko/Torchic/Mudkip, plus
the Hoenn line-up used as Sevii filler). Sudowoodo and Togepi are non-wild in Johto by design (static battle /
Day-Care egg + Safari wild).

## Emulator check

mGBA (private port 2351) on a test build with a roll hook that calls the game's own `TryGenerateWildMon` /
`GenerateFishingEncounter` on the loaded map header, 1200 rolls per field.

| Field | Roll counts (1200 rolls) | Expected species seen |
|---|---|---|
| Icefall Back surf | TENTACOOL 1079, LAPRAS 61, TENTACRUEL 60 | LAPRAS, TENTACOOL, TENTACRUEL |
| Icefall Entrance surf | SEEL 747, PSYDUCK 334, DEWGONG 65, WOOPER 45, LAPRAS 9 | LAPRAS |
| Meadow grass | SENTRET 347, PIDGEY 241, HOPPIP 184, MEOWTH 130, PIDGEOTTO 108, PSYDUCK 67, CHANSEY 58, TAUROS 47, KANGASKHAN 10, PORYGON 8 | CHANSEY, KANGASKHAN, PORYGON, TAUROS |
| Water Path grass | SENTRET 353, SPEAROW 251, ODDISH 130, MEOWTH 110, FEAROW 107, GLOOM 71, PSYDUCK 61, TAUROS 46, KANGASKHAN 45, CHANSEY 13, PERSIAN 13 | CHANSEY, KANGASKHAN, TAUROS |
| Sevault rock smash | GEODUDE 746, GRAVELER 351, KABUTO 56, OMANYTE 47 | KABUTO, OMANYTE |
| Sevault land | PHANPY 252, GEODUDE 248, MAROWAK 131, FEAROW 112, MEOWTH 108, CUBONE 99, LARVITAR 69, SKARMORY 61, ONIX 60, PERSIAN 44, AERODACTYL 16 | AERODACTYL |
| Tanoby super rod | HORSEA 481, QWILFISH 478, GYARADOS 178, OMANYTE 51, KABUTO 12 | KABUTO, OMANYTE |
| Berry Forest grass | GLOOM 247, PIDGEOTTO 244, DROWZEE 129, PIDGEY 117, ODDISH 110, VENONAT 108, PSYDUCK 62, EXEGGCUTE 60, VENOMOTH 53, HYPNO 52, SNORLAX 18 | SNORLAX |
| Cape Brink grass | ODDISH 368, SPEAROW 242, GLOOM 175, MEOWTH 111, FEAROW 106, PSYDUCK 72, GOLDUCK 58, PERSIAN 58, ELECTABUZZ 10 | ELECTABUZZ |

All nine fields showed every new species. Fishing/rock smash/surf/grass pools come from the real FireRed map headers.

## Per-map before / after (FireRed; species with level range)

### Three Island Berry Forest

| Field | Before (v2) | After (v3) |
|---|---|---|
| Grass | Pidgeotto 37-37, Gloom 35-35, Pidgey 32-32, Oddish 30-30, Venonat 34-34, Drowzee 34-34, Exeggcute 35-35, Psyduck 31-31, Venomoth 37-40, Hypno 37-40 | Pidgeotto 37-37, Gloom 35-35, Pidgey 32-32, Oddish 30-30, Venonat 34-34, Drowzee 34-34, Exeggcute 35-35, Psyduck 31-31, Venomoth 37-40, Hypno 37-37, Snorlax 40-40 |

### Four Island Icefall Cave Entrance

| Field | Before (v2) | After (v3) |
|---|---|---|
| Grass | Swinub 43-45, Spheal 43-45, Snorunt 43-45, Seel 43-45, Shellder 43-45, Dewgong 43-45, Delibird 43-45, Sneasel 43-45, Totodile 40-40 | Seel 43-47, Golbat 45-48, Zubat 43-45, Dewgong 49-53, Psyduck 43-45 |
| Surf | Seel 40-45, Spheal 40-45, Wingull 35-40, Wooper 40-45, Quagsire 45-50 | Seel 40-45, Psyduck 40-45, Dewgong 35-40, Wooper 40-45, Lapras 40-45 |

### Four Island Icefall Cave 1F

| Field | Before (v2) | After (v3) |
|---|---|---|
| Grass | Spheal 44-46, Snorunt 45-47, Swinub 44-46, Sealeo 46-48, Sneasel 45-47, Delibird 44-46, Glalie 46-48, Piloswine 45-47, Smoochum 43-45 | Swinub 43-48, Golbat 45-48, Seel 45-46, Zubat 45-47, Delibird 46-48 |

### Four Island Icefall Cave B1F

| Field | Before (v2) | After (v3) |
|---|---|---|
| Grass | Spheal 45-47, Sealeo 46-48, Snorunt 45-47, Walrein 47-49, Glalie 46-48, Piloswine 45-47, Sneasel 46-48, Swinub 45-47, Smoochum 44-46 | Swinub 44-49, Golbat 46-48, Seel 45-47, Zubat 46-48, Delibird 46-48 |

### Four Island Icefall Cave Back

| Field | Before (v2) | After (v3) |
|---|---|---|
| Grass | Sneasel 46-49, Spheal 46-48, Walrein 47-49, Glalie 46-48, Piloswine 47-49, Sealeo 46-48, Delibird 46-48, Absol 47-49, Snorunt 46-48, Swinub 46-48, Smoochum 45-47 | Seel 46-49, Golbat 46-49, Zubat 47-49, Dewgong 49-53, Psyduck 47-49 |
| Surf | Spheal 40-45, Sealeo 40-45, Walrein 35-40, Seel 40-45, Dewgong 45-50 | Tentacool 40-45, Tentacruel 40-45, Lapras 40-47 |

### Six Island Pattern Bush

| Field | Before (v2) | After (v3) |
|---|---|---|
| Grass | Wurmple 44-46, Nincada 44-46, Surskit 45-47, Volbeat 45-47, Illumise 45-47, Spinda 44-46, Shroomish 46-48, Hoothoot 44-46, Ledyba 45-47, Spinarak 45-47, Pineco 44-46, Torchic 40-40 | Spinarak 44-47, Kakuna 44-46, Caterpie 45-47, Weedle 45-47, Heracross 40-47, Metapod 46-48, Ledyba 44-47 |

### Five Island Lost Cave Room1

| Field | Before (v2) | After (v3) |
|---|---|---|
| Grass | Misdreavus 44-48, Murkrow 44-48, Shuppet 44-48, Duskull 44-48, Sableye 44-48, Chimecho 44-48, Banette 44-48, Dusclops 44-48, Absol 44-48, Sneasel 44-48, Houndour 44-48, Zangoose 44-48 | Gastly 44-48, Zubat 44-48, Haunter 44-52, Golbat 44-48, Murkrow 44-48 |

### Five Island Lost Cave Room7

| Field | Before (v2) | After (v3) |
|---|---|---|
| Grass | Gastly 44-48, Haunter 44-48, Misdreavus 44-48, Shuppet 44-48, Duskull 44-48, Murkrow 44-48, Zubat 44-48, Golbat 44-48, Chimecho 44-48, Banette 44-48, Sableye 44-48, Seviper 44-48 | Gastly 44-48, Zubat 44-48, Haunter 44-52, Golbat 44-48, Murkrow 44-48 |

### Two Island Cape Brink

| Field | Before (v2) | After (v3) |
|---|---|---|
| Grass | Spearow 31-31, Oddish 30-32, Gloom 36-38, Fearow 36-36, Meowth 31-31, Psyduck 31-31, Golduck 37-40, Persian 37-40 | Spearow 31-31, Oddish 30-32, Gloom 36-38, Fearow 36-36, Meowth 31-31, Psyduck 31-31, Golduck 37-37, Persian 37-40, Electabuzz 38-38 |

### Five Island Resort Gorgeous

| Field | Before (v2) | After (v3) |
|---|---|---|
| Surf | Corsola 40-45, Luvdisc 40-45, Wingull 35-40, Chinchou 40-45, Lanturn 45-50 | Tentacool 35-45, Hoppip 40-45, Tentacruel 40-50 |
| Fishing | Luvdisc 20-20, Corsola 35-35, Milotic 45-45 | Magikarp 20-35, Horsea 35-45, Qwilfish 45-45, Gyarados 45-45, Seadra 45-45, Psyduck 45-45 |

### Five Island Water Labyrinth

| Field | Before (v2) | After (v3) |
|---|---|---|
| Surf | Mantine 40-45, Marill 38-41, Azumarill 40-43, Lombre 45-48 | Tentacool 38-43, Hoppip 42-45, Tentacruel 40-48 |
| Fishing | Feebas 20-20, Barboach 35-35, Whiscash 45-45 | Magikarp 20-35, Horsea 35-45, Qwilfish 45-45, Gyarados 45-45, Seadra 45-45, Psyduck 45-45 |

### Five Island Meadow

| Field | Before (v2) | After (v3) |
|---|---|---|
| Grass | Seedot 44-46, Shroomish 44-46, Roselia 45-47, Sunkern 44-46, Sunflora 46-48, Tropius 45-47, Treecko 43-45, Stantler 46-48, Girafarig 44-46, Miltank 45-47, Mareep 44-46, Chikorita 40-40 | Pidgey 44-46, Sentret 44-48, Pidgeotto 48-48, Hoppip 43-46, Meowth 45-47, Psyduck 46-48, Chansey 44-46, Tauros 44-46, Kangaskhan 45-47, Porygon 40-45 |
| Surf | Marill 40-45, Azumarill 40-45, Wooper 35-40, Lotad 40-45, Lombre 45-50 | Tentacool 35-45, Hoppip 40-45, Tentacruel 40-50 |

### Five Island Memorial Pillar

| Field | Before (v2) | After (v3) |
|---|---|---|
| Grass | Duskull 45-47, Dusclops 46-48, Shuppet 45-47, Banette 46-48, Murkrow 45-47, Absol 46-48, Misdreavus 45-47, Houndour 45-47, Sableye 46-48, Snubbull 45-47, Granbull 46-48, Mawile 45-47 | Hoppip 45-48 |
| Surf | Tentacool 40-45, Wingull 40-45, Pelipper 35-40, Carvanha 40-45, Sharpedo 45-50 | Tentacool 35-45, Hoppip 40-45, Tentacruel 40-50 |

### Six Island Outcast Island

| Field | Before (v2) | After (v3) |
|---|---|---|
| Surf | Carvanha 40-45, Wingull 40-45, Pelipper 35-40, Sharpedo 40-45, Wailmer 45-50 | Tentacool 35-45, Tentacruel 40-50 |
| Fishing | Carvanha 20-20, Sharpedo 35-35, Relicanth 45-45 | Magikarp 20-35, Horsea 35-45, Qwilfish 45-45, Gyarados 45-45, Seadra 45-45, Psyduck 45-45 |

### Six Island Green Path

| Field | Before (v2) | After (v3) |
|---|---|---|
| Surf | Surskit 40-45, Lotad 40-45, Wooper 35-40, Quagsire 40-45, Masquerain 45-50 | Tentacool 35-45, Tentacruel 40-50 |
| Fishing | Wooper 20-20, Quagsire 35-35, Feebas 45-45 | Magikarp 20-35, Horsea 35-45, Qwilfish 45-45, Gyarados 45-45, Seadra 45-45, Psyduck 45-45 |

### Six Island Water Path

| Field | Before (v2) | After (v3) |
|---|---|---|
| Grass | Zigzagoon 44-46, Linoone 45-47, Poochyena 44-46, Mightyena 45-47, Taillow 44-46, Slakoth 45-47, Whismur 44-46, Skitty 44-46, Electrike 45-47, Gulpin 44-46, Lotad 45-47, Mudkip 40-40 | Spearow 44-46, Sentret 44-47, Oddish 44-46, Fearow 48-48, Meowth 45-47, Gloom 48-48, Psyduck 44-46, Kangaskhan 44-46, Tauros 44-46, Chansey 45-47, Persian 50-50 |
| Surf | Lotad 40-45, Lombre 40-45, Wingull 35-40, Barboach 40-45, Whiscash 45-50 | Tentacool 35-45, Tentacruel 40-50 |
| Fishing | Barboach 20-20, Whiscash 35-35, Feebas 45-45 | Magikarp 20-35, Horsea 35-45, Qwilfish 45-45, Gyarados 45-45, Seadra 45-45, Psyduck 45-45 |

### Six Island Ruin Valley

| Field | Before (v2) | After (v3) |
|---|---|---|
| Grass | Baltoy 45-47, Claydol 46-48, Ralts 44-46, Kirlia 45-47, Lileep 44-46, Anorith 44-46, Solrock 45-47, Lunatone 45-47, Natu 44-46, Xatu 45-47, Beldum 46-48, Wynaut 44-46 | Natu 44-48, Spearow 46-48, Yanma 44-46, Wooper 45-47, Fearow 49-49, Meowth 44-46, Wobbuffet 45-47, Psyduck 45-47, Persian 49-52 |
| Surf | Barboach 40-45, Whiscash 40-45, Wooper 35-40, Psyduck 40-45, Golduck 45-50 | Wooper 35-50 |
| Fishing | Barboach 20-20, Whiscash 35-35, Feebas 45-45 | Magikarp 20-35, Poliwag 35-45, Goldeen 35-35, Poliwhirl 45-45, Gyarados 45-45, Psyduck 45-45 |

### Seven Island Trainer Tower

| Field | Before (v2) | After (v3) |
|---|---|---|
| Surf | Wingull 40-45, Pelipper 40-45, Wailmer 35-40, Wailord 40-45, Tentacruel 45-50 | Tentacool 35-45, Tentacruel 40-50 |
| Fishing | Magikarp 20-20, Wailmer 35-35, Wailord 45-45 | Magikarp 20-35, Horsea 35-45, Qwilfish 45-45, Gyarados 45-45, Seadra 45-45, Psyduck 45-45 |

### Seven Island Sevault Canyon Entrance

| Field | Before (v2) | After (v3) |
|---|---|---|
| Grass | Makuhita 43-45, Aron 43-45, Numel 43-45, Trapinch 43-45, Baltoy 43-45, Nosepass 43-45, Phanpy 44-46, Meditite 43-45, Cacnea 43-45, Sandshrew 43-45, Gligar 43-45, Cyndaquil 40-40 | Spearow 44-45, Sentret 43-45, Phanpy 43-45, Fearow 48-50, Meowth 43-45, Psyduck 43-45, Persian 47-50 |

### Seven Island Sevault Canyon

| Field | Before (v2) | After (v3) |
|---|---|---|
| Grass | Aron 44-46, Lairon 45-47, Numel 44-46, Torkoal 45-47, Trapinch 44-46, Baltoy 45-47, Nosepass 44-46, Makuhita 45-47, Hariyama 46-48, Cacnea 44-46, Larvitar 46-48, Phanpy 44-46 | Geodude 46-46, Phanpy 45-47, Cubone 46-46, Fearow 50-50, Marowak 52-52, Meowth 45-47, Onix 54-54, Skarmory 45-47, Larvitar 46-48, Persian 49-49, Aerodactyl 45-45 |
| Rock Smash | Geodude 40-45, Graveler 40-45, Nosepass 40-45, Aron 40-45, Larvitar 45-50 | Geodude 40-50, Graveler 40-45, Kabuto 40-45, Omanyte 40-45 |

### Seven Island Tanoby Ruins

| Field | Before (v2) | After (v3) |
|---|---|---|
| Surf | Corphish 40-45, Crawdaunt 40-45, Barboach 35-40, Chinchou 40-45, Lanturn 45-50 | Tentacool 35-45, Tentacruel 40-50 |
| Fishing | Corphish 20-20, Crawdaunt 35-35, Relicanth 45-45 | Magikarp 20-35, Horsea 35-45, Qwilfish 45-45, Gyarados 45-45, Omanyte 40-45, Kabuto 40-45 |

### Four Island

| Field | Before (v2) | After (v3) |
|---|---|---|
| Surf | Spheal 40-45, Sealeo 40-45, Wingull 35-40, Chinchou 40-45, Lanturn 45-50 | Wooper 35-50, Psyduck 40-45 |
| Fishing | Chinchou 20-20, Lanturn 35-35, Clamperl 45-45 | Magikarp 20-35, Poliwag 35-45, Goldeen 35-35, Poliwhirl 45-45, Gyarados 45-45, Psyduck 45-45 |

### Five Island

| Field | Before (v2) | After (v3) |
|---|---|---|
| Surf | Wingull 40-45, Pelipper 40-45, Wailmer 35-40, Carvanha 40-45, Sharpedo 45-50 | Tentacool 35-45, Hoppip 40-45, Tentacruel 40-50 |

### Six Island Altering Cave

| Field | Before (v2) | After (v3) |
|---|---|---|
| Grass | Sentret 44-48, Hoppip 44-48, Sudowoodo 44-48, Shuckle 44-48, Smeargle 44-48, Kecleon 44-48, Spoink 44-48, Plusle 44-48, Minun 44-48, Castform 44-48, Seviper 44-48, Zangoose 44-48 | Zubat 6-16 |

### Six Island Altering Cave (variant 2)

| Field | Before (v2) | After (v3) |
|---|---|---|
| Grass | Togepi 44-48, Castform 44-48, Bagon 44-48, Shelgon 44-48, Chimecho 44-48, Swablu 44-48, Spoink 44-48, Heracross 44-48, Skarmory 44-48, Kecleon 44-48, Sentret 44-48, Dunsparce 44-48 | Mareep 3-13 |

### Six Island Altering Cave (variant 3)

| Field | Before (v2) | After (v3) |
|---|---|---|
| Grass | Mareep 44-48, Flaaffy 44-48, Ampharos 44-48, Pineco 44-48, Forretress 44-48, Sudowoodo 44-48, Yanma 44-48, Hoppip 44-48, Sentret 44-48, Swablu 44-48, Spoink 44-48, Bagon 44-48 | Pineco 19-29 |
