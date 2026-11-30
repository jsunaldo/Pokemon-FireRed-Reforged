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

Not used: Emerald Legacy music, sprites, code or scripts beyond plain text lines.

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
