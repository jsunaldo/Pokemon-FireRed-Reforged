# Walk-obstacle audit (check_world check 18)

Owner report: on Route 44 the player could walk onto a berry tree. Check 17 only catches the reverse (blocked floor). Check 18 finds collision-0 cells that look like obstacles.

## Method

- Metatile usage is pooled over every layout (owner tileset + metatile id). A cell is a candidate if its metatile is blocked in >=95% of uses (>=20 blocked uses) = REAL, or the rarer "blocked everywhere else" case (>=2 blocked, <=2 walkable, blocked >=2x walkable) = MAYBE.
- The cell must be reachable: flood from warps / connection edges / object tiles over ordinary walkable cells (elevation rule, water counts), then step onto the candidate from a reachable neighbour. Isolated tree interiors and border fill are therefore ignored.
- Any bg_event whose script mentions Berry/Fruit/Apricorn on a collision-0 cell is REAL.
- Every hit was viewed on a rendered contact sheet (cell + 9x7 neighbourhood, blocked tiles marked) and either fixed (collision bit set, art untouched) or put in tools_hns/walk_obstacle_ignore.json with a reason.
- Cross-check: pokemonHnS original layouts show the same collision 0 at every Johto cell, i.e. these are HnS quirks (HnS covered trees with objects / relied on unreachable fill) that the port inherited.

## Fixed (collision 1 set; 138 cells in 25 maps)

| Map | Cells | What the art is |
|---|---|---|
| JohtoSafari_Entrance | 48: (1,0), (1,1), (2,1), (3,1), (4,1), (5,1), (6,1), (7,1), (8,1), (9,1), (19,1), (20,1), (21,1), (22,1) ... | tree wall (HnsJohtoNorthEast #26/#27/#19/#12) on the border rows/column |
| OlivineCity | 19: (14,9), (13,10), (14,10), (13,11), (14,11), (13,12), (14,12), (13,13), (14,13), (13,14), (14,14), (13,15), (14,15), (7,41) ... | tree column and building walls beside the gym |
| EcruteakCity | 14: (37,35), (38,35), (39,35), (40,35), (41,35), (4,41), (5,41), (4,42), (5,42), (4,43), (5,43), (2,53), (12,55), (13,55) | building roof, tree and mound cells in the tree wall |
| IlexForest | 8: (24,36), (25,36), (26,36), (27,36), (28,36), (29,36), (26,37), (29,37) | big-tree trunk row |
| JohtoSafari_Low_Mid | 7: (32,3), (32,5), (32,7), (32,23), (5,24), (32,25), (32,27) | tree wall beside cliff |
| GoldenrodCity | 6: (20,35), (21,35), (26,38), (26,39), (17,40), (26,40) | building roof/walls |
| Route26 | 4: (8,29), (9,29), (10,29), (11,29) | house roof |
| Route33 | 4: (35,32), (35,34), (35,36), (35,38) | trees on the shore |
| SootopolisCity | 3: (50,33), (51,33), (52,33) | building roof |
| BellchimeTrail | 2: (51,8), (52,8) | golden tree base |
| BlackthornCity | 2: (14,33), (12,44) | rock hill body |
| DarkCave_NorthSide | 2: (11,21), (20,21) | rock slope pieces |
| OlivineCity_Lighthouse | 2: (63,6), (75,6) | pit frame corners |
| Route46 | 2: (14,42), (14,44) | tree wall |
| SafariZone_South | 2: (31,29), (32,29) | building roof edge |
| TrainerHill_Entrance | 2: (7,1), (11,1) | wall piece beside stairs |
| UnionCave_1F | 2: (23,57), (21,58) | boulder art |
| WhirlIslands_B1F | 2: (41,30), (39,31) | rock platform corner |
| JohtoSafari_Low_Left | 1: (34,25) | tree wall |
| Route34 | 1: (47,2) | building eave |
| Route40 | 1: (15,1) | small tree |
| Route44 | 1: (7,10) | fruit tree (bg_event Route44_EventScript_BerryTree1) - HnS original relied on an object here |
| Route45 | 1: (27,39) | rock hill body |
| Route47 | 1: (48,25) | cliff lip |
| UnionCave_B2F | 1: (25,18) | rock slope |

## Legit (ignored, with reasons in walk_obstacle_ignore.json)

- HoennIntCave #670 and HnsCaveDefault #675: cave floor art with a ledge-shadow band; blocked elsewhere only because those uses sit inside wall fill (Victory Road 1F/B1F/B2F, Shoal Cave, Union Cave).
- WhirlIslands_Descent row y=70 x31-39: shallow-water ford that is the only link between the two platforms.
- WhirlIslands_LugiaChamber (28..30,16): gaps between decorative rocks.
- Route32 (27,50-53): the single N-S crossing of the bridge (sand piers at both ends).
- Route119 (30,91),(31,91): identical to vanilla Emerald collision.
- Route110 dock/pier cells, Sterns Shipyard walkway, Meteor Falls plateau lips, Ice Path B1F (31,23), Blackthorn Gym (26,29): art is floor.
- NavelRock_Base, VermilionCity, FourIsland: unmodified vanilla FRLG maps (git history: only the JSON conversion commit); Route22 no longer reaches the threshold once reachability is required.
- Not edited, reported to their owners (ignored until fixed): LakeOfRage and LakeOfRageLowTide (38,44),(39,44) small-tree cells and (43,3),(43,4) tree cells. Remove the two LakeOfRage rules in the ignore file once fixed.

## Required-path safety

- Every warp / object / bg_event on the changed maps was re-flooded before and after (scratchpad/walkobst/reach.py): 0 newly unreachable. No event stands on a fixed cell except the Route44 berry tree itself.
- check_world checks 1-17 produce the same findings before and after, apart from walkable pockets that were just tree interiors (Ilex Forest 12-tile pocket, Route40 17-tile pocket) disappearing.
- Old saves standing on a now-solid tile: FRLG lets the player step off a solid tile, verified in mGBA (warp onto Route44 (7,10), press DOWN, moved to (7,11)). No migration needed.

## mGBA verification (scratchpad/walkobst/*.png)

Walked toward the fixed cell from a walkable neighbour, position unchanged: Route44 tree (and A still talks to it, script runs), Ilex Forest (24,36), Olivine City (13,10), Route26 (8,29), Route33 (35,32), Sootopolis City Hoenn (50,33), Ecruteak (37,35), Johto Safari Entrance (1,0).
