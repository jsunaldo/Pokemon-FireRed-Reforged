# CREDITS_HOENN.md

Assets in this branch derived from **Pokemon Emerald Legacy**, SmithPlays' hack (TheSmithPlays, project manager and developer;
cRz Shadows, lead developer), local clone `Pokemon_Emerald_Legacy/`. Emerald Legacy is itself built on the pret
[pokeemerald](https://github.com/pret/pokeemerald) disassembly. Keep the "Emerald Legacy" name wherever this material is credited.

## What the ported Hoenn outdoor maps use

Ported in the Hoenn outdoor maps job (branch `v3-hoenn-maps`): the 16 Hoenn towns and cities (Littleroot, Oldale, Petalburg,
Rustboro, Dewford, Slateport, Mauville, Verdanturf, Fallarbor, Lavaridge, Fortree, Lilycove, Mossdeep, Sootopolis,
Pacifidlog, Ever Grande) and Routes 101 to 134 (surface only).

| Ported asset | Where it came from | Credit group in the Emerald Legacy list below |
|---|---|---|
| 1 primary tileset (`hoenn_general`) and 15 secondary tilesets (`hoenn_petalburg`, `rustboro`, `dewford`, `slateport_a/b`, `mauville_a/b`, `fallarbor`, `lavaridge`, `fortree`, `lilycove`, `mossdeep`, `sootopolis`, `pacifidlog`, `ever_grande`), pruned to the tiles and metatiles the maps use | Emerald Legacy `data/tilesets/primary/general`, `data/tilesets/secondary/*` (pret pokeemerald art) | Creators / pret |
| Map layouts, borders, collision and elevation, connections, event positions, signs, plain-text NPC dialogue, wild encounter tables and levels (Emerald Legacy's own) | Emerald Legacy `data/layouts`, `data/maps`, `src/data/wild_encounters.json` | Creators |
| Item ball placements and items | Emerald Legacy `data/maps/*/map.json`, `data/scripts/item_ball_scripts.inc` | Creators |
| Behaviour conversion, tileset/map converters | original work in this repo (`tools_hns/hoenn_*.py`) | n/a |

Not used: Emerald Legacy sprites, code or scripts beyond plain text lines. Music is used as listed in the v3 music section at the end of this file.

## What the ported Hoenn interior and cave maps use

Ported in the Hoenn interiors job (branch `v3-hoenn-interiors`): 226 Emerald Legacy interior, cave and dungeon maps (Pokemon Centers,
Marts, houses, gyms, labs, harbors, museums, Devon Corp, Space Center, Weather Institute, Trick House, Mt. Pyre, the League halls, Petalburg
Woods, Rusturf Tunnel, Granite Cave, Fiery Path, Meteor Falls, Jagged Pass, Mt. Chimney, New Mauville, Shoal Cave, Victory Road, Safari Zone,
Desert Underpass, the Cave of Origin entrance room, ...).

| Ported asset | Where it came from | Credit group |
|---|---|---|
| Building primary tileset (`hoenn_int_building`) and 39 secondary tilesets (`hoenn_int_*`), pruned to the metatiles the interiors use | Emerald Legacy `data/tilesets/primary/building`, `data/tilesets/secondary/*` (pret pokeemerald art) | Creators / pret |
| Layouts, borders, collision and elevation, connections, warps, signs, plain-text NPC dialogue, wild tables, item ball and hidden item placements (Emerald Legacy's own) | Emerald Legacy `data/layouts`, `data/maps`, `src/data/wild_encounters.json`, `data/scripts/item_ball_scripts.inc` | Creators |
| Mart stock (postgame lists) | Emerald Legacy `data/maps/*Mart*/scripts.inc` | Creators |
| Interior converter, render, warp and smoke checks | original work in this repo (`tools_hns/hoenn_interiors.py`, `hoenn_int_*.py`) | n/a |

## Emerald Legacy credits, copied from its README

### Creators
- TheSmithPlays - Project Manager and Developer
- cRz Shadows - Lead Devoloper
- Weebra - Video Editor
- Aerogod - Developer
- Disq - Developer
- Isona - Developer
- ZuperZACH - Developer
- Karlos - Developer
- Regi - Developer

Emerald Legacy is made using the Pokemon Emerald Disassembly by the Pret team (https://pret.github.io/).


## v3 music port (branch v3-johto-music)

| Asset | Where it came from | Credit group |
|---|---|---|
| 44 Hoenn map and battle themes (`sound/songs/midi/mus_hoenn_*.mid`: Littleroot, Oldale, Petalburg, Petalburg Woods, Rustboro, Dewford, Slateport, Verdanturf, Fallarbor, Fortree, Lilycove, Sootopolis, Routes 101/104/110/113/119/120/122, Mt. Chimney, Mt. Pyre, Cave of Origin, Victory Road, Safari Zone, Trick House, gym, Pokemon Center, Poke Mart, museums, school, plus the Hoenn wild, trainer, gym leader and champion battle and victory themes) with their `midi.cfg` flags | Emerald Legacy `sound/songs/midi/mus_*.mid` and `songs.mk` (identical to pret pokeemerald) | Creators / pret |
| Instrument voicegroups, samples and key-split tables the songs need | Emerald Legacy `sound/voicegroups`, `sound/direct_sound_samples`, `sound/keysplit_tables.inc` (see CREDITS_HNS.md for counts) | Creators / pret |
