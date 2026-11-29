# HnS -> FireRed metatile behaviours used by the 36 Johto outdoor maps

| HnS | id | FR | id | status | enc | blocks (total / maps) |
|---|---|---|---|---|---|---|
| MB_NORMAL | 0x00 | MB_NORMAL | 0x00 | SAME | none | 77926 / 36 |
| MB_TALL_GRASS | 0x02 | MB_TALL_GRASS | 0x02 | SAME | land | 4052 / 24 |
| MB_LONG_GRASS | 0x03 | MB_TALL_GRASS | 0x02 | REMAP | land | 221 / 2 |
| MB_SHORT_GRASS | 0x07 | MB_NORMAL | 0x00 | REMAP | none | 168 / 2 |
| MB_LONG_GRASS_SOUTH_EDGE | 0x09 | MB_NORMAL | 0x00 | REMAP | none | 127 / 2 |
| MB_POND_WATER | 0x10 | MB_POND_WATER | 0x10 | SAME | water | 1201 / 12 |
| MB_INTERIOR_DEEP_WATER | 0x11 | MB_DEEP_WATER | 0x12 | REMAP | water | 26 / 10 |
| MB_DEEP_WATER | 0x12 | MB_DEEP_WATER | 0x12 | SAME | water | 1562 / 3 |
| MB_WATERFALL | 0x13 | MB_WATERFALL | 0x13 | SAME | none | 42 / 1 |
| MB_OCEAN_WATER | 0x15 | MB_OCEAN_WATER | 0x15 | SAME | water | 16750 / 23 |
| MB_SHALLOW_WATER | 0x17 | MB_SHALLOW_WATER | 0x17 | SAME | none | 485 / 11 |
| MB_SAND | 0x21 | MB_SAND | 0x21 | SAME | none | 628 / 14 |
| MB_SEAWEED_NO_SURFACING | 0x2A | MB_SEAWEED | 0x22 | REMAP | water | 2 / 2 |
| MB_IMPASSABLE_NORTH | 0x32 | MB_IMPASSABLE_NORTH | 0x32 | SAME | none | 98 / 6 |
| MB_JUMP_EAST | 0x38 | MB_JUMP_EAST | 0x38 | SAME | none | 23 / 5 |
| MB_JUMP_WEST | 0x39 | MB_JUMP_WEST | 0x39 | SAME | none | 47 / 11 |
| MB_JUMP_SOUTH | 0x3B | MB_JUMP_SOUTH | 0x3B | SAME | none | 399 / 21 |
| MB_ROCK_STAIRS | 0x4F | MB_NORMAL | 0x00 | NONE | none | 134 / 16 |
| MB_NON_ANIMATED_DOOR | 0x60 | MB_CAVE_DOOR | 0x60 | REMAP | none | 44 / 22 |
| MB_LADDER | 0x61 | MB_LADDER | 0x61 | SAME | none | 1 / 1 |
| MB_EAST_ARROW_WARP | 0x62 | MB_EAST_ARROW_WARP | 0x62 | SAME | none | 8 / 7 |
| MB_WEST_ARROW_WARP | 0x63 | MB_WEST_ARROW_WARP | 0x63 | SAME | none | 9 / 8 |
| MB_NORTH_ARROW_WARP | 0x64 | MB_NORTH_ARROW_WARP | 0x64 | SAME | none | 2 / 1 |
| MB_SOUTH_ARROW_WARP | 0x65 | MB_SOUTH_ARROW_WARP | 0x65 | SAME | none | 20 / 7 |
| MB_ANIMATED_DOOR | 0x69 | MB_WARP_DOOR | 0x69 | REMAP | none | 90 / 21 |
| MB_WATER_SOUTH_ARROW_WARP | 0x6D | MB_NORMAL | 0x00 | NONE | none | 9 / 1 |
| MB_BRIDGE_OVER_OCEAN | 0x70 | MB_NORMAL | 0x00 | NONE | none | 184 / 3 |
| MB_BRIDGE_OVER_POND_MED | 0x72 | MB_NORMAL | 0x00 | NONE | none | 4 / 1 |
| MB_UNUSED_BRIDGE | 0x7E | MB_NORMAL | 0x00 | UNUSED | none | 1 / 1 |
| MB_CABLE_BOX_RESULTS_1 | 0x84 | MB_BATTLE_RECORDS | 0x8E | REMAP | none | 5 / 4 |
| MB_HEADBUTT_TREE | 0xA1 | MB_NORMAL | 0x00 | NONE | none | 922 / 29 |
| MB_WATER_NORTH_ARROW_WARP | 0xEF | MB_NORMAL | 0x00 | NONE | none | 18 / 1 |

Behaviours with NO FR equivalent that these maps use (mapped to MB_NORMAL):

- MB_ROCK_STAIRS: 134 blocks in AzaleaTown, EcruteakCity, LakeOfRageLowTide, NewBarkTown, OlivineCity, Route26, Route26North, Route27, Route28, Route30, Route31, Route32, Route44, Route45, Route47, VioletCity
- MB_WATER_SOUTH_ARROW_WARP: 9 blocks in Route40
- MB_BRIDGE_OVER_OCEAN: 184 blocks in Route44, Route47, Route48
- MB_BRIDGE_OVER_POND_MED: 4 blocks in Route27
- MB_UNUSED_BRIDGE: 1 blocks in GoldenrodCity
- MB_HEADBUTT_TREE: 922 blocks in AzaleaTown, CherrygroveCity, GoldenrodCity, LakeOfRage, LakeOfRageLowTide, Mahoganytown, NewBarkTown, OlivineCity, Route26, Route27, Route28, Route29, Route30, Route31, Route32, Route33, Route34, Route35, Route36, Route38, Route39, Route40, Route42, Route43, Route44, Route45, Route47, Route48, VioletCity
- MB_WATER_NORTH_ARROW_WARP: 18 blocks in Route41
