# Johto reachability (v3-johto-reach)

Tool: `python3 tools_hns/reach/region_reach.py [--json OUT] [-v] [--npcs block|pass]`. One BFS from the S.S. Aqua arrival (OlivineCity_PortOutside 15,7) over all 217 Johto maps
(the three gMapGroup_JohtoHnS* groups) holding every key item. It follows collision, elevation, ledge hops, one-way / directional tiles, Surf (start from an elevation-3 tile,
leave onto elevation 3, stay surfing on elevation-1 channel tiles), the Ascender (north into a waterfall), ice sliding, map connections (offset-aware), warps (a warp is fired by stepping on it from a
reached tile; door tiles by facing north into them; a warp tile is never walked through), the virtual warps in `virtual_warps.json` plus the Dept Store elevator (read from the maps' coord events),
Rock Smash / Cut / whirlpool objects as passable, every other object event as a solid tile. Strength boulders are optimistic in the BFS and checked exactly by `boulders.py`
(Sokoban search over boulder positions). Helpers: `show.py` (ASCII reach map), `viz.py` (PNG overlay), `brief.py`, `lint_tiles.py` + `refine.py` (tile precedent check / seam block choice),
`apply_fixes.py` (every edit below, idempotent), `harness/` (emulator acceptance).

## Counts (npcs=block, boulders passable)

| | before (v3 7027e8d31) | after |
|---|---|---|
| maps never entered | 10 / 217 | 6 / 217 (all intentional, below) |
| warps never fired | 58 | 20 (19 in the 6 intentional maps + Gate_NationalPark 4 -> Bug Contest) |
| objects not reachable (trainers / item balls / NPCs) | 33 (11 / 20 / 2) | 0 |
| hidden items not reachable | 7 | 0 |
| signs not reachable | 18 | 9 (all inside the intentional Mahogany hideout map) |
| exact boulder puzzles (Strength) | not checked | MtMortar_1F_North, MtMortar_B1F, Goldenrod Basement, Union Cave B1F, Whirl Islands B1F: nothing cut off |

"Before" already counts the jcore Dept Store elevator (a coord-trigger script, modelled by the tool); without it the Basement / Underground Storage / Switches chain also shows as cut off.
The earlier "sealed pocket" findings for Tin Tower 3F-7F and Route 46 were an artefact of a flood-fill that ignored ledges: both areas are walkable (ledge hops in the HnS layouts), see emulator evidence.

## Fixes

| what | why |
|---|---|
| Removed dead warps NewBarkTown 4, 5 (+ NewBarkTown_Lab 1), EcruteakCity 4, 5, 14, TinTower_8F 4, Route26 0 | HnS dev/facade leftovers: tile is a wall or out of bounds (y=-24, x=-1), nothing targets them; (15,7)->Tin Tower roof and ->Battle Tower stub were dev warps, (12,7)->Lab 2nd door is a non-door tile. dest_warp_id of every later warp renumbered (tool: `reachlib.remove_warps`). |
| Underground Tunnel door (12,10): sign script `ReachDoor_GoldenrodCity_UndergroundTunnel_12_10` warps to the Switches room | HnS script (key-gated door) was dropped; Rocket warehouse arc is cut so the door simply opens. Reaches Switches + Storage + both ends of the Basement chain. |
| Ruins of Alph chamber doors (5,1), (21,1), (5,18), (21,18): `ReachDoor_RuinsOfAlph_..._x_y` scripts to the reward chambers | HnS puzzle-completion scripts dropped; the four reward chambers (16 balls) and the four Words rooms were sealed. |
| Radio Tower 3F rails (25..31, 8..9) opened (blocks of the floor row below, seams picked by `refine.py`) | the east stairs to 4F/5F (Ariana, Archer, Giovanni, 4F grunt) were sealed behind a rail with no gap; the card-reader trigger at (29,6) already gates the stairs. |
| Azalea Gym: wall tiles (3,27) (19,26) (16,6) (3,11) opened | web rooms are crossed by dropped HnS scripts; 5 gym trainers were sealed (same method as jcore's earlier gate patches). |
| Blackthorn Gym: (13,23)/(14,23) (19,39) (20,39) opened | 4 gym trainers sealed in lava platforms. |
| 3 Route 47 item balls and 5 hidden items (Cianwood x2, Route 34, 37, 39) moved to the nearest reachable floor tile | the Crystal-scaled coordinates fell in cliff/lake pockets nothing reaches (Route 47 lakes need a route the HnS layout does not have). Flags unchanged. |
| SproutTower_3F painting sign (11,1) -> (11,2) | sign stood two tiles behind the wall. |
| Dept Store elevator (floors 1F-6F, B1F) and (9,3) cab warps | already ported by jcore as a trigger script (menu + `warp .., 255`); the tool models it; the (9,3) warps and the Elevator map are unused by design. |

New script file: `data/scripts/johto_reach.inc` (included after rocket_arc.inc). No flags added.

## Remaining / intentional

- LakeOfRageLowTide, MahoganyHideout_B1F-B3F, NationalPark_BugContest (+ Gate_NationalPark warp 4), GoldenrodCity_DepartmentStoreElevator: cut content / superseded (Bug Contest, Day Care, Mahogany hideout, jcore in-floor elevator). Mahogany shop: reachable map, sealed by the Rocket-arc script.
- Beast homes untouched. Mt. Mortar B1F boulder (9,10) checked: solvable, nothing cut off. No problems found in MtSilver_1F_WaterfallRoom / Route43 entrances.
- Tile lint on the three edited layouts (gate seams only; every block id comes from the same map): new 2x2 windows without precedent: RadioTower_3F 2, AzaleaTown_Gym 10, BlackthornCity_Gym 6. These are the unavoidable floor-meets-wall seams of a gate (jcore's earlier gate patches have the same shape). Not zero; fixing would need new art.
- Surf entry model: kit rule (player elevation 3) is taken from `IsPlayerFacingSurfableFishableWater`; bridge tiles (elevation 4) cannot start Surf, so Route 47/48 bridge-side water and the Route 47 north lakes are not reachable by the BFS (no item is left there).
- Whirlpools/rocks/cut trees are assumed removable with the key items; trainer sight lines, NPC movement and quest flags are not modelled.
