# v3 QA3 results (build v3.0-beta7, commit 380e30fea)

Emulator: private mGBA on port 2350, GDB-stub harness with a test-build-only mailbox (`tools_hns/qa3/`, never part of the shipped ROM).
All walks are real key presses (BFS over the reach tool's map rules, re-planned from the live position); flags are only pre-set where noted.
Evidence: `tools_hns/qa3/evidence/` (screenshots, `qa3_runs.log`). Raw shots: `.../scratchpad/qa3/shots/` and `.../scratchpad/qa3/shots_hp/`.

Result: **8 PASS, 0 FAIL, 0 FIXED**. No game bug found, so no game files changed.

| # | Item | Result | Evidence |
|---|------|--------|----------|
| 1 | Sky Pillar 3F rock at (4,2) | PASS | See below |
| 2 | Dewford Gym lights after Brawly | PASS | See below |
| 3 | Regice lap | PASS | See below |
| 4 | Ancient Tomb Flash | PASS | See below |
| 5 | Sealed Chamber | PASS | See below |
| 6 | Groudon / Registeel flashes | PASS | See below |
| 7 | Johto water encounters | PASS | See below |
| 8 | Smoke: Fortree gates, Sootopolis ice, Raikou | PASS | See below |

## 1. Sky Pillar 3F Rock Smash rock (4,2): PASS
Walked on foot from the Route 131 door: Entrance, Outside, 1F, 2F, 3F, 4F, 5F, Top (Pickaxe in the bag, 16 badges).
- With the rock treated as solid, the planner reaches the (11,1) stairs but not the middle stairs (7,1), so the rock does gate the middle stairs.
- Standing at (3,2) facing the rock, A raised the Rock Smash prompt, the rock broke, and the player took the (7,1) stairs to 4F, then 5F, then the top.
- At the top, Rayquaza battle: species 406, Lv 90.
- Shots: `sky3F_after.png`, `sky_top_arrive.png`, `sky_rayquaza_adj.png`.
- Note: the Rock Smash prompt needs 6 badges (EventScript_RockSmash); a normal post-League player has them.

## 2. Dewford Gym after Brawly: PASS
Run 1 (`tq.py dewford`): the room starts at flash level 7 (dark) with no trainer beaten. Brawly fought for real; he is Lv 81 with six mons after the League, and the party won.
- Flash level 0 after the fight, `FLAG_BADGE_HOENN_KNUCKLE` set.
- Flash level is still 0 on re-entering the gym.
- Screenshots rendered with the flash scanline window: `dew_before_brawly.png` is black except the leader, `dew_after_brawly.png` is fully lit.

Run 2 with no Kanto badges: same.

The earlier htrain run (`run_hpuz.py dewford`) walked all 7 trainers, 7 to 1 brightening (PASS), then its Brawly step timed out. That was the harness, not the game: it taps B while the battle autopilot is on. It is not a game hang; Brawly's fight finishes in 21 s in my harness. The trainer brightening steps are covered by that run:
- Laura 7 to 6, Takao 6 to 5, Brendan 5 to 4, Kenji unchanged, Cristian 4 to 3, Lilith 3 to 2, Jocelyn 2 to 1.

## 3. Regice's Island Cave: PASS
Route 105 door, then to the Braille wall (8,21). No lap bits were pre-set (`FLAG_HLEG_DOORS_OPENED` only gates the Route 105 door).
- Closed before the lap: UP does nothing (`regice_closed_before_lap`).
- Reading the Braille sets `VAR_HLEG_REGICE_ACTIVE` = 1.
- Walked all 36 tiles of the lap with single key steps (36 steps, no off-path tile), back to (8,21): `FLAG_HLEG_REGICE_DONE` set and the entrance opened (`ice_open.png`).
- Walked on foot up to (8,8) and fought Regice: species 402, Lv 75.
- Note: the static map model shows the entrance as closed, so the reach tool sees no path through it. That is expected (the opening is a script).

## 4. Ancient Tomb (Registeel): PASS
Route 120 door. The trigger tile is (8,25).
- With no Flash move and no Lantern: nothing happens (`tomb_no_flash_no_prompt`).
- With the Lantern tool in the bag: the "Have X use FLASH?" prompt appears, A opens it, `FLAG_HLEG_REGISTEEL_DONE` set (`tomb_open.png`).
- Walked through the hole (8,20), teleported to (8,11), then to (8,8): Registeel Lv 75.
- Second run (`tq.py tomb2`): Flash as a party move, no Lantern, same result: the prompt appears on the walk-in and the entrance opens (`tomb2_open.png`).

## 5. Sealed Chamber: PASS
Without `FLAG_HLEG_DOORS_OPENED`, all three Regi entrances (Routes 111, 105, 120) refuse entry.
- Route 134 into the Outer Room.
- Dig step: with no Dig mon, stepping on (10,3) does nothing and the wall stays closed. With a party mon that knows Dig, the prompt appears, and A sets `FLAG_HLEG_BRAILLE_DIG` and opens the wall. The new hole leads on foot into the Inner Room.
- Back wall (10,5), Braille at (10,4). Party checks, with `FLAG_HLEG_DOORS_OPENED` read after each:
  - Wailord, Alakazam, Golem (no Relicanth): closed.
  - Relicanth first, Wailord last: closed.
  - Golem, Wailord, Relicanth: closed (Wailord not first).
  - Wailord, Relicanth, Golem (Relicanth not last): closed.
  - Wailord, Alakazam, Golem, Relicanth: opens (flag set).
- After that, walked into Desert Ruins (Route 111), Island Cave (Route 105) and Ancient Tomb (Route 120).
- Shots: `sealed_dig_done.png`, `sealed_after_doors.png`.

## 6. Groudon and Registeel encounter flashes: PASS
The BG palette was polled at 60 fps while the script ran; a tint pulse is a large palette deviation from a zero-noise baseline.
- Groudon (Cave of Origin B1F, (11,13)): red tint pulse (deviation 29134), then the battle fires: species 405, Lv 85. Shot: `groudon_flash1.png`.
- Registeel (Ancient Tomb, (8,7)): grey-blue pulse (deviation 37803), then the battle: species 403, Lv 75. Shot: `registeel_flash1.png`.

## 7. Johto water encounters after the trim: PASS
Static check first: every water table (all 442 map headers) has exactly 5 slots, fishing tables have 10, land has 12, and rock smash has 5 (`src/data/wild_encounters.json`).

Surfed the largest water body on each map, with repel off, and shuttled along a straight run so encounters roll per step. Each battle is auto-won and its species and level recorded.
- Lake of Rage: 6 encounters, all Magikarp (Lv 11 and 12). The table is Magikarp x4 plus Gyarados at Lv 10-13, so the species and levels are valid. No crash.
- New Bark Town (table: Tentacool Lv 25-29 x5): 8 encounters, all Tentacool, Lv 26-29, all in range. No crash.
- The game stayed alive throughout.

## 8. Smoke tests: PASS
- Fortree gates (`run_hpuz.py fortree`): gate orientations match the Emerald config; the player walked door to Winona pushing the gates (128 steps, 14 gate turns). Shot: `fortree_2_at_winona.png`.
- Sootopolis ice (`run_hpuz.py sootopolis`): thin ice cracks on first step and counts; a second step breaks it and the player falls to B1F; the B1F stairs return to 1F with the ice reset. All three rooms cracked fully (7/7, 19/19, 38/38) and each room's stairs opened; the player reached Wallace. Shot: `sootopolis_5_at_wallace.png`.
- Raikou (Route 43 Storm Plateau, (16,4)): lightning tint pulse (deviation 38022), then the battle: species 243. The level is Lv 60, which is `BEAST_STORY_LEVEL` in `include/constants/legends.h` (my first expectation of 40 came from the stale comment on that line). The fought flag was set after the win. Shot: `raikou_scene_flash1.png`.

## Observations (not bugs)
- The comment in `include/constants/legends.h` says "both use 40" but the constant is 60 (stale comment).
- `walk` in the reach-model harness treats closed puzzle walls as solid, so use real key presses for opened puzzle entrances.
