# Gym and dungeon mechanics that need later engine or script work

Source: metatile behaviours with no FR equivalent (behavior_remap_interiors.md) and the dropped scripts
(dropped_scripts.json). Everything below is currently ported as plain geometry: the map looks right and collides right, but the mechanic does nothing.

## Engine work (new behaviour or field effect)
- Rock stairs (MB_ROCK_STAIRS, 320 blocks in 32 maps: Union Cave, Dark Cave, Mt. Mortar, Ice Path, Whirl Islands, Slowpoke Well, Mt. Silver, Dragon's Den, Tohjo Falls, Cianwood Gym, Burned Tower B1F, cliff-edge maps). Mapped to MB_NORMAL: tiles are walkable but the diagonal step and the climb animation are missing.
- Headbutt trees (MB_HEADBUTT_TREE, 313 blocks: Ilex Forest, Mt. Silver outside and mountainside, Ruins of Alph outside, Dept Store 7F). Mapped to MB_NORMAL; headbutt move, tree encounter table and tree-shake effect are missing.
- Cracked floor (MB_CRACKED_FLOOR, 72 blocks, Ice Path B1F and B3F) breaks after one step; the hole variant is mapped to FR's fall warp so the hole itself works.
- Ice sliding (MB_ICE, 1167 blocks: Ice Path, Mahogany Gym, Mt. Silver snow). Mapped to FR's ice behaviour; needs an in-game check that the slide stops where HnS stops.
- Whirlpools (Whirl Islands): HnS objects are WHIRLPOOL sprites with no FR sprite; Whirlpool field move and the obstacle objects are missing. Whirl Islands B1F also has 65 coord events with weather changes.
- Strength boulders, Cut trees, Rock Smash rocks, item balls: all removed with the object events (need persistent flags). Boulder puzzles in Ice Path, Union Cave, Mt. Mortar, Dragon's Den depend on this.
- Waterfall (MB_WATERFALL, mapped 1:1): Mt. Mortar, Whirl Islands, Mt. Silver; needs a check that Waterfall climbs.
- Deep-south warp (MB_DEEP_SOUTH_WARP, Goldenrod Underground entrance and tunnel): mapped to MB_NORMAL; the warp tile still fires on step, but the HnS "walk off the south edge" behaviour is not reproduced.
- Water door (Olivine Lighthouse, 3 blocks), bridge over ocean (Whirl Islands Descent), sideways stairs (Player's House 2F, 1 block): mapped to MB_NORMAL.
- HnS repurposed behaviours with no FR meaning (unused 0x81/0x82/0x88/0x9E/0x9F/0xA3, slot machine, secret-base-spot ids): used as interaction hints on shelves, TVs and counters in houses, marts and the Rocket Hideout. Mapped to MB_NORMAL; a pass is needed to see which need a bg_event.
- Camera pan (SpawnCameraObject, ShakeCamera, DrawWholeMapView): used by Burned Tower, Union Cave, Radio Tower, tower roofs and every metatile-swapping puzzle.
- Day/night: HnS night variants (Tin Tower roof night, Dept Store 7F night, Mt. Silver summit night) are not reachable by warp and were not ported.
- Elevator: Goldenrod Dept Store elevator always exits to 1F (HnS exits to MAP_DYNAMIC after a floor menu).
- Pokémon Center nurse, PC, Mart clerks, Game Corner, Day Care, Bike Shop, Radio Tower quiz and lottery, Trainer School: all non-plain scripts, dropped.

## Gym puzzles and trainers (all trainers dropped)
- Violet Gym (Falkner): 2 trainers, no puzzle.
- Azalea Gym (Bugsy): 3 trainers plus 12 coord events (hidden-trainer add/remove object chain) and 16 flags.
- Goldenrod Gym (Whitney): 4 trainers, 2 coord events.
- Ecruteak Gym (Morty): invisible floor. 106 one-way fall warps are ported as real warps (they send the player back to the start) but the floor is drawn solid; the path-reveal needs the HnS scripts. 4 trainers.
- Cianwood Gym (Chuck): 4 trainers; rock-stairs geometry.
- Olivine Gym (Jasmine): 4 objects, 10 coord events (no trainers).
- Mahogany Gym (Pryce): ice sliding, 5 trainers.
- Blackthorn Gym (Clair): switch puzzle: 12 coord events, each calls DrawWholeMapView after a metatile swap; 5 trainers.

## Dungeon scripts of note
- Ruins of Alph: sliding-tile puzzles (DoSlidingPuzzle x4), word rooms (no objects), lab.
- Mahogany (Rocket) Hideout B1F to B3F: 56 setmetatile, 57 coord events, switch doors and Rocket trainers.
- Goldenrod Underground: switches room (6 trainers + 2 coord events), storage, tunnel.
- Sprout Tower 3F, Slowpoke Well B1F, Burned Tower 1F: metatile or object reveals after a fadescreen.
- Legendary encounters (BattleSetup_StartLegendaryBattle): Ilex Forest (Celebi), Mt. Silver Moltres room, Embedded Tower, Tin Tower roof, Whirl Islands Lugia chamber. Tohjo Falls Giovanni room is a plot room.
