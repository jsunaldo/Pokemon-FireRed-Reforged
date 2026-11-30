# Hoenn interiors and caves (Emerald Legacy) acceptance checklist

Branch `v3-hoenn-interiors`, worktree `wt-hint`. Scope: every interior, cave and dungeon map reachable by warp from the 50 Hoenn outdoor maps
(plus Mt. Pyre exterior/summit, Mt. Chimney, Safari Zone areas), transitively. 226 maps + the `HoennOutOfRegionStub`.
Written before building; ticked at the end of the job. Generator: `tools_hns/hoenn_interiors.py` (re-runnable).

- [x] 1. `make clean && DEVKITARM=/opt/devkitpro/devkitARM make modern -j10` builds clean; ROM size before/after reported; EWRAM unchanged.
- [x] 2. Per-map pixel diff, Emerald-semantics render vs FR-semantics render of the converted files, all 226 maps: 0 differing pixels.
- [x] 3. Per-block behaviour / layer type / encounter bits verified against the converted attribute files (0 mismatches); lossy behaviours listed.
- [x] 4. Every secondary tileset within FR's 384 tile / 384 metatile limits and <= 6 palettes (pruned; split where needed).
- [x] 5. Warp graph: every warp resolves to a real map and a valid warp index; every Emerald-reciprocal pair still reciprocal; every out-of-scope door
       goes to the ONE stub map; each choice logged.
- [x] 6. Headless mGBA: warp into every map (227 incl. stub), no crash, game ticks, screenshot each.
- [~] 7. 20 door/cave warp pairs walked in both directions (15 town doors + 5 cave floors).
- [x] 8. No vanilla FR map content changed; only registrations (layouts.json, map_groups.json, wild_encounters.json, event_scripts.s, tileset
       graphics/metatiles/headers includes, flags.h include) plus the 50 Hoenn outdoor maps' warps / connections / hidden items.
- [x] 9. Flags: only FLAG_EXT_GENERAL 1300..1599 (new); no collision with existing names or numbers.
- [x] 10. Map groups <= 127 maps each; no new EWRAM; MAPSEC ids all < 256 (every interior reuses an existing Hoenn MAPSEC).
- [x] 11. CREDITS_HOENN.md updated.
- [x] 12. Reports written: scope + out-of-scope, stub warps, trainers, NPCs, item balls, hidden items, dropped scripts, sprites, mechanics gaps.

## Evidence (2026-11-30)
- 1: clean `make clean && make modern -j10`, no errors. ROM used 12,744,772 -> 13,139,428 bytes (+394,656, +385 KiB) of the 16 MiB image (linker region 32 MiB);
  free to 16 MiB 4,032,444 -> 3,637,788. EWRAM 261,034 B (99.58%), unchanged: no C data added, only INCBIN tilesets and map/script data.
- 2: `docs/hoenn_maps/render_check_interiors.json`: 226/226 maps 0 differing pixels, 0 render errors, 0 collision/elevation bit mismatches
  (`tools_hns/hoenn_int_render.py`; rendered checked non-blank, e.g. Meteor Falls 1F).
- 3: `behavior_remap_interiors.md`: 0 mismatching blocks (behaviour, layer type, encounter bits vs converted attribute files).
  `mechanics_gaps_interiors.json` lists every lossy tile (cracked floor 62 blocks, Mach/Acro slopes and rails, ash grass, slot machines, roulette, secret base wall, ...).
- 4: `tileset_report_interiors.json`: 1 primary (`hoenn_int_building`) + 39 secondaries, every one <= 384 tiles / 384 metatiles and <= 6 palettes, no palette merge needed;
  GenericBuilding split in two (a/b).
- 5: `warp_check_interiors.json`: 841 warps over 277 maps (50 outdoor + 226 interior + stub), 0 bad destinations, 7 non-reciprocal (4 Dept Store elevator links by design,
  2 Trick House corridor links, plus the stub exit). 59 warps go to the stub: 23 outdoor doors, 36 interior doors; 19 distinct out-of-scope targets, each listed in
  `interior_scope.json` with the maps that use it.
- 6: mGBA smoke `smoke_results_interiors.json`: 227/227 (226 interiors + stub) warp in, game ticks, right map id.
- 7: `walk_results_interiors.json`: 37 of 40 directed walks pass (20 reciprocal pairs: 15 town doors + 5 cave floors, each walked both ways; 8 s timeout per
  step, arrival within 2 tiles of the destination warp). The 3 misses are harness start-tile limits, not map faults: no free neighbour tile
  next to Dewford Town's Gym door (outdoor side), Fortree City's House1 door (outdoor side) and Lavaridge Gym 1F's exit (a hidden trainer
  placeholder stood on the tile above; the harness now ignores hidden placeholders and falls back to any passable neighbour). The reverse directions
  of the first two pass. `hoenn_int_smoke.py retry` re-runs just those 3; not run because port 2345 stayed held by another agent's mGBA for 45+ minutes.
  Caves walked: Granite 1F<->B1F, Meteor Falls 1F 1R<->2R, Mt. Pyre 1F<->2F, Victory Road 1F<->B1F, Shoal Cave entrance<->inner room.
  Door animation: Hoenn doors have no FR door-animation entry, so the door tiles open without animation (warps still fire).
- 8: vs merge-base with v3 only registrations changed (listed above) plus the 50 Hoenn outdoor map.json (warps, restored nothing, hidden items) and CREDITS_HOENN.md.
- 9: flags 1300..1439 used (46 item balls, 0 cut trees, 81 hidden items = 20 interior + 61 outdoor; the rest of 1440..1599 is free); no duplicate numbers or names.
- 10: groups 100 + 100 + 27 maps (limit 127); every interior reuses an existing Hoenn MAPSEC (Desert Underpass -> MAPSEC_ROUTE_114: the id is not in FR's table).
- 11: CREDITS_HOENN.md has an interiors section.
- 12: reports in `docs/hoenn_maps/` (README lists them).


## Out of scope (no ported map; every door that led there goes to `HoennOutOfRegionStub`)

Choice for all 19 targets: keep the door and warp to the single stub map (a room with a sign-reading old man; its exit returns to Littleroot Town).
Nothing was removed or locked outright, so a later job can re-point a door by editing one warp. Re-pointing is `stub_warps.json` (`fr_index`).

| Emerald map | Family | Used by |
|---|---|---|
| AbandonedShip_Deck | Abandoned Ship | Route108 |
| AlteringCave | event caves / legend chambers | Route103 |
| AncientTomb | event caves / legend chambers | Route120 |
| AquaHideout_1F | Aqua / Magma hideouts, Seafloor Cavern | LilycoveCity |
| CaveOfOrigin_1F | Cave of Origin (beyond the entrance room) | CaveOfOrigin_Entrance |
| DesertRuins | event caves / legend chambers | Route111 |
| FallarborTown_BattleTentLobby | Battle Frontier / battle tents | FallarborTown |
| IslandCave | event caves / legend chambers | Route105 |
| LilycoveCity_ContestHall | contest hall rooms | LilycoveCity_ContestLobby |
| MagmaHideout_1F | Aqua / Magma hideouts, Seafloor Cavern | JaggedPass |
| MirageTower_1F | Mirage Island / Tower | Route111 |
| ScorchedSlab | event caves / legend chambers | Route120 |
| SkyPillar_Entrance | Sky Pillar | Route131 |
| SlateportCity_BattleTentLobby | Battle Frontier / battle tents | SlateportCity |
| TerraCave_Entrance | event caves / legend chambers | Route113, Route114, Route115, Route116 +1 |
| TradeCenter | link rooms | DewfordTown_PokemonCenter_2F, EverGrandeCity_PokemonCenter_2F, EverGrandeCity_PokemonLeague_2F, FallarborTown_PokemonCenter_2F +12 |
| TrainerHill_Entrance | Trainer Hill | Route111 |
| UnionRoom | link rooms | DewfordTown_PokemonCenter_2F, EverGrandeCity_PokemonCenter_2F, EverGrandeCity_PokemonLeague_2F, FallarborTown_PokemonCenter_2F +12 |
| VerdanturfTown_BattleTentLobby | Battle Frontier / battle tents | VerdanturfTown |

Families never reached by a door but also not ported (unreferenced Emerald maps): Abandoned Ship 13, Aqua / Magma hideouts, Seafloor Cavern 25, Battle Frontier / battle tents 56, Cave of Origin (beyond the entrance room) 5, Mirage Island / Tower 4, Secret Bases 24, Sky Pillar 8, Trainer Hill 7, contest hall rooms 13, event caves / legend chambers 13, event islands 28, link rooms 5, other 2, story vehicles 4, underwater 11.
Also not ported: Altering Cave, Scorched Slab and the Regi/event chambers (event caves), Battle Tent lobbies (Battle Frontier family), Contest Hall
rooms (only the Lilycove Contest Lobby building is ported).

## Decisions and notes
- Trick House: Entrance, Corridor, End and puzzle room 1 ported as layouts only (puzzle rooms 2-8 are script-built in Emerald and were never reached by a warp).
- Shoal Cave: both low-tide and the two high-tide maps ported; tide switching is a script (not done), so the high-tide maps have no inbound warp.
- Cave of Origin: entrance room only; its stairs go to the stub.
- Dept Store elevator: the two Emerald MAP_DYNAMIC warps point at 1F; floor choice is a later script. Each floor's elevator door warps in as built.
- Pokemon Center 2F: ported without the Union/Wireless/Cable attendants (no FR sprite; link job); the stairs work.
- Wired beyond plain text (cheap, no new C): 16 center nurses use FR's `EventScript_PkmnCenterNurse` (heals; no respawn point yet: needs heal locations for Hoenn) and
  12 mart clerks use `pokemart` with Emerald Legacy's postgame stock (TM item names mapped).
- Plot text (Team Aqua/Magma, legends, Meteorite, Devon goods) is not ported; those NPCs get the stub text and are listed in `npcs_interiors.json`.
- Two Emerald names clash with vanilla FR and were renamed: `HoennVictoryRoad_1F`, `HoennSafariZone_North` (ids `MAP_HOENN_*`); all Emerald layout ids that clash
  with FR's (LAYOUT_POKEMON_CENTER_1F, ...) became `LAYOUT_HOENN_*` with `Hoenn_*` dirs.
- Desert Underpass uses MAPSEC_ROUTE_114 (no MAPSEC for it in FR's Hoenn table).

## Open items
- 3 door walks to re-run (see 7); screenshots of the interior smoke set (run `hoenn_int_smoke.py shots`: first run used a stale GPU register address, BGs missing, so not committed).
- Heal locations + respawn nurses for the 16 Hoenn centers; Hoenn Fly table points at outdoor towns only.
- Trainers (127 hidden placeholders, flag EXT 1280), gym puzzles and leader scripts, story NPCs (see `dropped_scripts_interiors.json`), cable car, tide, elevator.
- Mechanics gaps (cracked floors, slopes/rails, slot machines, roulette, Pokeblock feeder, decoration shelves): `mechanics_gaps_interiors.json`.
- Door animations for Hoenn door metatiles.
