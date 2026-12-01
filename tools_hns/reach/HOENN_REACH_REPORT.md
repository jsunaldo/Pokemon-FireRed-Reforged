# Hoenn reachability (v3-hoenn-reach)

Tool: `python3 tools_hns/reach/region_reach.py --region hoenn [--json OUT] [-v] [--npcs block|pass]` (same BFS as the Johto job, `REACH_REPORT.md`).
Every item below is also an input file the tool reads, so the numbers are reproducible: `puzzle_patches.json` (gym / League door states, written by
`hoenn_puzzles.py`), `virtual_warps.json` (entries with `"region": "hoenn"`, written by `hoenn_virtual.py`), `hoenn_fixes.py` (the map edits, idempotent).

## What the tool now models (Hoenn only)

| model | detail |
|---|---|
| Start | S.S. Tidal arrival, `SlateportCity_Harbor` (10,13) (src/seagallop.c), holding every key item (Raft=Surf, Ascender=Waterfall, Pickaxe=Rock Smash, Push Brace=Strength, Machete=Cut, Lantern). Replaces the old Littleroot start. |
| Steven's flight | virtual warp Steven's house (5,6) -> Sootopolis (43,32) (`MossdeepCity_StevensHouse_EventScript_StevenFly`). |
| Cable car | virtual warps Route 112 station (6,7) <-> Mt. Chimney station (6,7) (the new attendant scripts). |
| Petalburg gym | 12 door signs = `warpdoor VAR_0x8008/9` teleports (parsed from the scripts) + the eight `Set*RoomDoorMetatiles` unlocked-door states. |
| League | each room's `SetExitDoorOpen` state (Sidney, Phoebe, Glacia, Drake, Steven's Champion room). |
| Mauville gym | laser barriers have two states: union of default and `SetAltBarriers` (the floor switches toggle at will). |
| New Mauville | barrier puzzle: both colours' open form at once (solvable in Emerald, same layout / scripts). |
| Steven's Cave mouth, Trick House exit | the restored OnLoad / scroll `setmetatile` states. |
| Surf onto flat tiles | `IsElevationMismatchAt` is false against map elevation 0/15, so a surfer walks onto flat bridge / shore tiles and keeps surfing. Needed for the Route 110 bridges (New Mauville door, 2 Route 119 balls). |
| Fly | adds no reach to a closure BFS; the tool instead checks that all 16 `sHoennFlyDestinations` landing tiles are reached (16/16). |
| Dive | none in v3: underwater is skipped (Dive-only pockets are classified, below). |

## Counts (npcs=block, boulders passable)

| | before (v3-hoenn-cast 81c7e6aa7) | after |
|---|---|---|
| maps never entered | 47 / 277 | 5 / 277 (all intentional) |
| warps never fired | 208 | 14 (all intentional) |
| objects not reachable | 128 (70 NPC, 17 item ball, 41 trainer) | 10 (3 NPC, 6 item ball, 1 trainer; all intentional) |
| hidden items not reachable | 5 | 0 |
| signs not reachable | 50 | 10 (all intentional or no-op in Emerald) |
| Fly landing tiles on reached tiles | not checked | 16 / 16 |

Most of the "before" was the tool (wrong start, no Steven flight, no gym / League door states, no cable car, surf over bridges). Johto still reports 6 / 230, 20, 3, 0, 9.

## Fixes (real problems)

| what | why |
|---|---|
| `data/scripts/hoenn_reach.inc`: Route 112 / Mt. Chimney cable car attendants (YES -> fade + warp to the other station (6,7)) | the stub attendants never rode, so Mt. Chimney, Jagged Pass, Lavaridge Town (town, gym, mart, center, houses) and everything behind them were sealed; the cable car animation (`special CableCar`) is not ported |
| Meteor Falls 1F_1R OnLoad: open Steven's Cave mouth (ids 690/696/697/698, already in the tileset) once `FLAG_SYS_GAME_CLEAR` | Emerald's OnLoad was dropped; (4,2) stayed a wall and Steven's Cave was sealed |
| Route 110 Trick House Puzzle 1: scroll sign (3,16) writes the code and opens the exit stairs (metatile 670 from `extend_tileset.py`, `FLAG_HREACH_TRICK1_OPEN` = FLAG_EXT_GENERAL(1760)) + OnLoad keeps it open | the scroll / door scripts were dropped; the exit (13,1) stayed a wall, sealing Trick House End, the corridor and a hidden Nugget |
| New Mauville Inside: blue / green floor buttons (9 coord triggers) + barrier states + OnResume / OnTransition, ported from pokeemerald with converted ids (BikeShop tileset extended 194 -> 200 metatiles) | the buttons were dropped, both barrier colours stayed shut: everything past the entrance room (5 item balls, 8 generator stubs) was sealed. Generator / red button not ported |
| Slateport: removed `SlateportCity` warp 8 (40,7) and `SlateportCity_Harbor` warps 2, 3 (19,15)/(20,15), renumbered `SlateportCity_House` dest ids | warp tiles outside both maps (Emerald's dock edge) targeting each other: dead, would drop the player on an out-of-bounds tile |
| Sootopolis: Cave of Origin expert (31,18) -> (30,18) | stood in the one-tile corridor to the Cave of Origin door (Emerald hides him by flag, the port has no such flag) |
| Mossdeep Space Center 1F: Grunt 2 (13,2) -> (14,2) | stood on the only tile that leads to the 2F stairs, and a beaten trainer never leaves |
| Shoal Cave low tide: removed the four pocket back-doors Entrance 2, 3 <-> Inner 6, 7; moved Big Pearl (30,3) -> (22,11) and Rare Candy (26,14) -> (24,14) | the pockets only open at high tide (Surf); v3 has one tide, so nothing reaches them. Flags unchanged |

Layouts were not edited, so `map_lint.py` (tile windows) has nothing new to check. Only tileset metatiles were appended (Trick House puzzle building +1, Bike Shop +6), existing ids unchanged.

## Intentionally closed (a)

- **Maps (5).** `ShoalCave_HighTideEntranceRoom`, `ShoalCave_HighTideInnerRoom`: empty shells (no warps / objects), nothing points at them, one tide. `MossdeepCity_GameCorner_B1F`, `SootopolisCity_MysteryEventsHouse_B1F`: Mystery Events only (door sign `RS_MysteryEventsHouse_EventScript_Door`). `HoennOutOfRegionStub`: must stay unreachable (`tools_hns/hoenn_side/reach_check.py`).
- **Warps (14).** 9 Lavaridge gym pads (1F 8, 9, 12, 17, 21; B1F 4, 12, 20, 22): trainer standing on the pad, or a wall tile, identical to Emerald (the gym's trainers and leader are all reached). 4 Mystery Events door / return warps (Mossdeep Game Corner 1F 2 + B1F 0, Sootopolis house 1F 2 + B1F 0). `HoennOutOfRegionStub` 0.
- **Dive-only (7 objects).** Route 124 balls (28,12), (31,53), (58,11), (38,64); Route 126 ball (14,1) and trainer Brenda (9,48); Route 127 ball (64,39). Islands inside the col-1 sea ridges that only the (cut) underwater maps open.
- **NPCs (3).** Route 117 Pikachu (49,2): Day Care yard display, fenced. Slateport Stern's Shipyard 2F scientist (10,7): sealed alcove. `HoennOutOfRegionStub` sign.
- **Signs (10).** Lilycove Dept Store 1F (0,8) is outside its 8-row map; Meteor Falls 1F_1R / 1F_2R (9,58) and Weather Institute (0,2) are no-op / bed signs in Emerald too; Mossdeep Game Corner (3,0) Mystery door sign; Rustboro school blackboard (5,2) sits behind the teacher; 4 Shoal Cave Salt / Shell spots (tide pockets, collection not ported).

## Not modelled, noted

Trainer sight lines, NPC movement, quest flags (the Steven flight is gated on 7 badges; the League doors on beating each member) and the cable-car / ledge-only directions that the Emerald layout intends (Route 112 east ledges hop Lavaridge -> Fiery Path side only; the walk into Lavaridge is cable car -> Mt. Chimney -> Jagged Pass).
