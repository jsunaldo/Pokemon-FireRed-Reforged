# CREDITS_HNS.md

Assets in this branch derived from **Pokémon Heart & Soul** (HnS), local clone `pokemonHnS/`, HEAD 751823abaf67.
HnS's README says it is "intended to be a base for new Johto rom hacks" and asks that its credited sources be credited.
HnS ships no LICENSE file in the cloned tree; Jason approved the use (see REGIONS_PLAN.md).

## What the ported maps use

Ported so far: the 36 Johto outdoor maps - New Bark Town, Cherrygrove City, Violet City, Azalea Town, Goldenrod City,
Ecruteak City, Olivine City, Cianwood City, Mahogany Town, Blackthorn City, Route 26 to 48, Route 26 North, Lake of Rage
(and its low-tide variant).

| Ported asset | Where it came from | Credit group in the HnS list below |
|---|---|---|
| 4 primary tilesets: `johto_general`, `johto_north_east`, `johto_north_west`, `johto_south` | HnS `data/tilesets/primary` | Art - Tilesets |
| 13 secondary tilesets: `new_bark_town`, `cherrygrove_city`, `violet_city`, `azalea_town`, `goldenrod`, `ecruteak_city`, `olivine_city`, `cianwood_city`, `mahogany_town`, `blackthorn`, `route_32`, `route38_farmland`, `viridian_city` | HnS `data/tilesets/secondary` | Art - Tilesets |
| Map layouts, borders, collision/elevation, map connections, event positions, signs, NPC dialogue (plain text NPCs only), wild encounter tables (day tables) | HnS `data/layouts`, `data/maps`, `src/data/wild_encounters.json` | Maps / Mapping References; Gameplay (HnS README: encounters based on Crystal Legacy) |
| Behaviour conversion, converters | original work in this repo (`tools_hns/*.py`) | n/a |

HnS's README does not say which artist drew which tileset, so the four tileset artists below are listed as the group
that HnS credits for its tileset art; no per-tileset attribution is claimed here.
Not used: HnS sprites (every NPC uses an existing FireRed sprite), HnS music, HnS engine code
(no HnS C code is copied; pokeemerald-expansion / Modern Emerald are only the origin of HnS itself).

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


