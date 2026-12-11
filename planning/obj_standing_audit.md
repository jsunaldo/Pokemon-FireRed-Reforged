# Object standing audit (check_obj_standing.py)

Trigger: Silver stood in the water at Dragon's Den, Lake of Rage's old man earlier. This sweep checks every object on every map and is now a
permanent release check: `python3 tools_hns/check_obj_standing.py [--maybe]` (exit 1 on any REAL not in `tools_hns/obj_standing_ignore.json`).

## What it checks (per object_event, all 979 maps)
Tile under the object: block id from map.bin, real u32 metatile attributes (behaviour = low 9 bits), collision / elevation from the block.
- REAL water: water behaviour (0x10-0x13, 0x15, 0x19, 0x1A, 0x1B, 0x22, 0x50-0x53, 0x72, 0x73) unless the graphic is a swimmer / water Pokemon / boat /
  Seagallop / whirlpool / invisible, or a numeric VAR gfx. Checked even for placements copied from the original games (a port can turn land into water).
- REAL wall: collision tile whose metatile is blocked in >= 95% of its uses (all layouts sharing the tileset pair); skipped for invisible objects,
  berry trees, objects on a warp tile (door), table props (town map, clipboard, pokedex, amber, gems) and original placements.
- REAL elevation: object and tile elevation incompatible (both non-0/15 and different) with no walkable neighbour at the object's elevation.
- REAL offmap: coordinates outside the map (vanilla `clone` objects are exempt: they mirror an object that lives on the neighbouring map).
- MAYBE unreach: talk script / trainer with no reachable neighbour (or one tile across a counter) from the map's warps and connections (same flood fill
  as check_map_edges; water<->land free).  MAYBE bg: sign / hidden item on water or off map.
"Original placement" = an object at the same x,y in vanilla pokefirered's json maps (commit 55d66b517), or in the same-named pokeemerald / pokemonHnS map.

## Findings and fixes
Raw first pass: 171 REAL (before the original-placement filter: 140 wall, 9 offmap, 2 water, 2 elevation, rest props). After filtering original / vanilla
placements and the exemptions above: 2 water, 13 wall (all judged intentional or owned by another agent), 0 elevation, 0 offmap.

| Map | Object | Kind | Verdict |
|---|---|---|---|
| DragonsDen_Cavern | CAST_SILVER (24,47) | water (ocean notch west of the shrine bridge) | FIXED: moved to (25,47), elevation 3 (the bridge's west end tile), faces east; end-of-talk turn is now DIR_EAST. mGBA: player walks the bridge, stands at (26,47), A opens his intro. |
| Route109 | OLD_MAN_2 Mr. Briney (20,25) | water (shore-water row) | FIXED: moved to (21,24), elevation 3, faces down: the beach tile above his boat, exactly where Emerald puts him. Ferry arrival tile (21,25) is directly below him. mGBA: talk works from the north and from the arrival tile. |
| TrainerTower_1F..8F | TRAINER_TOWER_DUDE (9,7) | wall | IGNORED: vanilla Trainer Tower owner dummy (pret layout). |
| HoennOutOfRegionStub | OLD_MAN_1 sign (2,5) | wall | IGNORED: sign-like object set in a signboard-shaped block. |
| MossdeepCity_Gym | EEVEE (22,7), (25,7) | wall | IGNORED: decorative flanking Tate & Liza, whose Emerald tiles on the leaders' dais row are also collision. |
| TinTower_RoofDay | HO_OH (10,6) | wall | IGNORED: perched on the spire art at the top edge, encounter triggered from the tile below. |
| MahoganyTown_Shop | ROCKET_F Ariana idle (8,4) | wall | OPEN, owned by another agent (wt-mahshop; map not edited here). She stands on a counter-art tile with the walkable tile (8,5) below; ignore entry marked PENDING OWNER, owner should move her to floor or confirm. |

Items found while checking, not changed (not wrong placements): Kanto vanilla placements untouched; LakeOfRage, Route43*, Route28, MtMortar_EnteiChamber,
IcePath_* maps had no REAL finding.

## MAYBE list (never fails the check, 20 lines with --maybe)
- Counter / desk NPCs are now treated as reachable (one collision tile between).
- TrainerTower_2F..8F owner, TrainerTower_Lobby: vanilla Trainer Tower (entered by script, no warp-reachable floor).
- SpaceAsteroid (Deoxys, meteorite, capsule parts, Star Piece): the map is entered by a script warp, so the flood fill has no start.
- PokemonMansion_B1F Mew (4,12): region only open after the Mansion switch puzzle.
- Route124 (38,64) item ball: grass islet inside the Dive-only lagoon (Emerald layout), reachable by Dive.
- bg_event signs at off-map coordinates: LilycoveCity_DepartmentStore_1F (0,8), MeteorFalls_1F_1R / 1F_2R (9,58): inherited Emerald dummies, no effect.
