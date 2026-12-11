# CREDITS_HNS.md

Assets in this branch derived from **Pokémon Heart & Soul** (HnS), local clone `pokemonHnS/`, HEAD 751823abaf67.
HnS's README says it is "intended to be a base for new Johto rom hacks" and asks that its credited sources be credited.
HnS ships no LICENSE file in the cloned tree; Jason approved the use (see REGIONS_PLAN.md).

## What the ported maps use

Ported so far: the 36 Johto outdoor maps (first batch) and, in the interiors batch, 180 Johto interior and dungeon maps (Pokémon Centers, Marts, houses, gates, the 8 gyms, the Goldenrod Department Store and Radio Tower, Sprout Tower, Union Cave, Ilex Forest, Dark Cave, Mt. Mortar, Ice Path, Whirl Islands, Tin Tower, Burned Tower, Dragon's Den, Slowpoke Well, Ruins of Alph, Mt. Silver, National Park, Tohjo Falls and the Olivine port). The 36 outdoor maps are - New Bark Town, Cherrygrove City, Violet City, Azalea Town, Goldenrod City,
Ecruteak City, Olivine City, Cianwood City, Mahogany Town, Blackthorn City, Route 26 to 48, Route 26 North, Lake of Rage
(and its low-tide variant).

| Ported asset | Where it came from | Credit group in the HnS list below |
|---|---|---|
| 4 primary tilesets (outdoor batch): `johto_general`, `johto_north_east`, `johto_north_west`, `johto_south` | HnS `data/tilesets/primary` | Art - Tilesets |
| 13 secondary tilesets (outdoor batch): `new_bark_town`, `cherrygrove_city`, `violet_city`, `azalea_town`, `goldenrod`, `ecruteak_city`, `olivine_city`, `cianwood_city`, `mahogany_town`, `blackthorn`, `route_32`, `route38_farmland`, `viridian_city` | HnS `data/tilesets/secondary` | Art - Tilesets |
| 2 more primary tilesets (`johto_building`, `kanto_general`) and 44 more secondary tilesets (`azalea_town_gym`, `barn`, `bellchime_trail`, `bike_shop`, `blackthorn_gym`, `burned_tower`, `cafe`, `cave_default`, `cave_dragons_den`, `cave_gray`, `cave_ice`, `cianwood_city_gym`, `department_store`, `dragons_den_shrine`, `ecruteak_city_gym`, `ecruteak_theater`, `game_corner`, `gate_standard`, `goldenrod_station`, `goldenrod_underground_rocket`, `goldenrod_underground_tunnel`, `goldenrod_underground_storage`, `house_2`, `house_lab`, `ilex_forest`, `johto_bike_shop`, `johto_mart`, `kanto_pokemon_center`, `kurts_house`, `lighthouse`, `mt_silver_snow`, `national_park`, `players_house`, `pokemon_center_white`, `pokemon_day_care`, `port_indoor`, `power_plant_generator_room`, `ruins_of_alph_writing`, `ruins_of_alph_b1_f`, `ruins_of_alph_outside`, `shop_rooftop`, `sootopolis_gym`, `trainer_school`, `whirl_islands`), interiors batch | HnS `data/tilesets/primary`, `data/tilesets/secondary` | Art - Tilesets |
| Map layouts, borders, collision/elevation, map connections, event positions, signs, NPC dialogue (plain text NPCs only), wild encounter tables (day tables), for the 36 outdoor maps and the 180 interior and dungeon maps | HnS `data/layouts`, `data/maps`, `src/data/wild_encounters.json` | Maps / Mapping References; Gameplay (HnS README: encounters based on Crystal Legacy) |
| Behaviour conversion, converters | original work in this repo (`tools_hns/*.py`) | n/a |

HnS's README does not say which artist drew which tileset, so the four tileset artists below are listed as the group
that HnS credits for its tileset art; no per-tileset attribution is claimed here.
Not used: HnS sprites (every NPC uses an existing FireRed sprite), HnS engine code
(no HnS C code is copied; the Johto map music is ported in the v3-johto-music section below; pokeemerald-expansion / Modern Emerald are only the origin of HnS itself).

## v3 UI additions (branch v3-ui)

| Asset | Where it came from | Credit group |
|---|---|---|
| `graphics/trainer_card/badges_johto.png` (the 8 Johto badges on the trainer card) | HnS `graphics/trainer_card/badges.png`, copied unchanged | Art |
| Johto Fly / Town Map page art (`graphics/region_map/region_map_ext.png`, `johto.bin`), converted from HnS's 8bpp pokenav map (`graphics/pokenav/region_map/johtomap.{png,bin}`): cut from 28 to 22 cells wide and re-tiled into 4bpp tiles in palette banks 5-6 | HnS `graphics/pokenav/region_map/johtomap.png`, `johtomap.bin` | Art |
| Johto section grid (`src/data/region_map/region_map_layout_johto.h`) and the Johto section names / boxes in `region_map_sections.json` | HnS `src/data/region_map/region_map_layout_johto.h`, `region_map_sections_johto.json` | Mapping References |
| Hoenn trainer card badges (`graphics/trainer_card/badges_hoenn.png`) | pokeemerald `graphics/trainer_card/badges.png`, copied unchanged | pokeemerald / Emerald |
| Hoenn placeholder Town Map page (`hoenn.bin`, tiles in `region_map_ext.png` banks 7-9) and its section names / positions | pokeemerald `graphics/pokenav/region_map/map.{png,bin}`, `src/data/region_map/region_map_layout.h`, `region_map_sections.json`; resampled from 28 to 22 cells wide | pokeemerald / Emerald |

Converters: `tools_hns/ui/make_region_pages.py` (art, palettes, tilemaps), `tools_hns/ui/johto_mapsecs.py` (MAPSECs, popups, section tables).

## HnS credits, copied verbatim from its README

<small>Special thanks to the playtesters and devs who joined me late in development. Their work greatly improved the stability and quality of HnS. They inspired me to add new features for all of you to enjoy, and they made the whole process way more fun. HnS would be a mess without them.</small>

#### Lead Developer / Game Director
- **Lil Dill**

#### Developers
- **TixoRebel**
- **InfiniteBacon42**
- **Exclsior**
- **Phantonomy**
- **DaniRainbow**

### Open Source Assets Used:

#### Engine & Codebase
- **pokeemerald - pret** 
- **Modern Emerald — Resetes12**
- **pokeemerald-expansion**

#### Art — Sprites
- **Cesare_CBass**
- **AveonTrainer**
- **PurpleZaffre**
- **BatimaTheBat**

#### Art — Tilesets
- **Crystal Advance — Kertra**
- **Ekat99**
- **TheDeadHeroAlistair**
- **Johto Redrawn Team**

#### Maps / Mapping References
- **Crystal Advance — Kertra**
- **Fire Gold — blackfragrant**
- **SkidMarc25**

#### Gameplay
- **Crystal Legacy — TSP (TheSmithPlays)**

#### Special Systems / Visuals
- **Surfing Pokémon overworlds - slawter666, wally-217**

### Playtesters
**MearaTheDigger · Kingofrocks · Ferropexola · Scarred-Healer13 · ShigyNinja · Liquid Justice · aktatertot · Faintful · piobrando · Shortino · Chronotakular · NoVa x CerberuS · Czarwardy · Phantonomy · TeggyDave · HenryChess · Inner Rhymes · Astralaria · GPie · BillyNaing · Penkachu · Emma M · Casper · Marzi · leob0505 · Sayu · RavePossum · Brick · KinoKuma · BlackBelt Jiraiya**



## v3 character art port (branch v3-johto-art)

| Asset | Where it came from | Credit group |
|---|---|---|
| Battle front pics: Will, Karen, Eusine, Kimono Girl, and the 8 Johto Gym Leaders (Falkner, Bugsy, Whitney, Morty, Chuck, Jasmine, Pryce, Clair), `graphics/trainers/front_pics/*_front_pic.png` + `graphics/trainers/palettes/*.pal` | HnS `graphics/trainers/front_pics` (`elite_four_will`, `elite_four_karen`, `eusine`, `kimono_girl`, `leader_*`), copied unchanged | Art |
| Overworld sheets: Will, Karen, Eusine, Kimono Girl (`e4_will`, `e4_karen`, `eusine`, `kimono_girl` in `graphics/object_events/pics/people`) | HnS `graphics/object_events/pics/people/elite_four/{will,karen}.png`, `people/special/{eusine,kimono}.png`, copied unchanged | Art |

Port script: `tools_hns/art/port_hns_art.py`. Gold, Silver and Elm have no HnS battle art and remain on stand-in pics.


## v3 legendary overworld sprites (branch v3-dog-sprites)

| Asset | Where it came from | Credit group |
|---|---|---|
| Overworld sheets: Suicune, Raikou, Entei, Celebi (192x32, six 32x32 frames) and Ho-Oh, Lugia (384x64, six 64x64 frames), `graphics/object_events/pics/pokemon/{suicune,raikou,entei,celebi,ho_oh,lugia}.png` + `graphics/object_events/palettes/*.pal` | HnS `graphics/object_events/pics/pokemon/{suicune,raikou,entei,celebi,ho_oh,lugia}.png`, copied unchanged (each keeps its own palette) | Art - Overworld Pokemon sprites |

Port script: `tools_hns/art/port_hns_legends.py`; contact sheet: `tools_hns/art/legend_sheet.png`.


## v3 music port (branch v3-johto-music)

| Asset | Where it came from | Credit group |
|---|---|---|
| 40 Johto map and battle themes (`sound/songs/midi/mus_hg_*.mid`, e.g. New Bark Town, Cherrygrove, Violet, Azalea, Goldenrod, Ecruteak, Cianwood, Routes 26/29/30/34/38/42/47, Union Cave, Sprout Tower, Bell Tower, Ruins of Alph, Burned Tower, Lighthouse, Ice Path, National Park, Dragon's Den, Game Corner, Team Rocket HQ, Johto wild/trainer/gym leader/Rocket/champion battle and victory themes) with their `midi.cfg` flags | HnS `sound/songs/midi/mus_hg_*.mid` and `songs.mk` (HnS README credit: "HGSS Music") | Music (HGSS sequences) |
| 90 instrument voicegroups (new, numbered 300 upward, shared by the Johto and Hoenn songs; 11 identical ones reuse existing FireRed groups), 196 direct-sound samples (`sound/direct_sound_samples/*.aif`, converted by `tools/aif2pcm`, copied from HnS or Emerald Legacy where the same name exists in both) and 30 new key-split tables | HnS `sound/voicegroups`, `sound/direct_sound_samples`, `sound/keysplit_tables.inc` | Music (HGSS sequences) |
| `tools/aif2pcm` (aif to GBA sample converter) | HnS `tools/aif2pcm` (pret pokeemerald tool), copied unchanged | Engine & Codebase (pret) |

Port script: `tools_hns/music/port_music.py` (lists every song, its source constant and its new `MUS_*` id in `tools_hns/music/port_result.json`).
Heart & Soul credits its music as "HGSS Music" and names no individual composers or sequencers; none is claimed here.


## v3 Prof. Elm battle sprite (branch v3-elm-pic)

| Asset | Where it came from | Credit |
|---|---|---|
| `graphics/trainers/front_pics/prof_elm_front_pic.png` + `graphics/trainers/palettes/prof_elm.pal` (Elm's battle pic, trainer 1512) | Trainer-row sprite of the "Professor Elm Sprites" sheet, https://www.deviantart.com/necrolichmon/art/Professor-Elm-Sprites-193355660 , cropped, background made transparent, area-resampled to 40x64 and quantised to 15 colours | Prof. Elm battle sprite by necrolichmon (DeviantArt). Used with credit as the artist asks; not claimed as original work. |

Script: `tools_hns/art/port_cast_art.py` (`elm_pic`); cropped source: `tools_hns/art/src/elm_necrolichmon_trainer_cut.png`.


## v3 Gold overworld sprite (branch v3-gold-ow)

| Asset | Where it came from | Credit |
|---|---|---|
| `graphics/object_events/pics/people/cast_gold.png` + `graphics/object_events/palettes/cast_gold.pal` (Gold's Azalea Town overworld sprite, `OBJ_EVENT_GFX_CAST_GOLD`) | Standard walking frames of "Ethan (FR/LG-Style)", https://www.spriters-resource.com/custom_edited/pokemongeneration2customs/asset/487434/ , repacked into FireRed's 9-frame layout, sheet palette kept | Gold overworld sprite: Ethan (FR/LG-Style) by FourLeafSunny (The Spriters Resource). Used with credit as the artist asks. |

Script: `tools_hns/art/port_gold_ow.py`.


## v3 trainer-class sweep (branch v3-trclass)

| Asset | Where it came from | Credit |
|---|---|---|
| `graphics/trainers/front_pics/sage_front_pic.png` + `graphics/trainers/palettes/sage.pal` (`TRAINER_PIC_SAGE`) and `graphics/object_events/pics/people/sage.png` + `graphics/object_events/palettes/sage.pal` (`OBJ_EVENT_GFX_SAGE`) | HnS `graphics/trainers/front_pics/sage.png` (64x64, 16 colours) and `graphics/object_events/pics/people/sage.png` (144x32), copied unchanged | Heart & Soul SAGE art, used for the Sprout Tower and Ecruteak Gym sages |

Script: `tools_hns/art/port_sage.py`.
