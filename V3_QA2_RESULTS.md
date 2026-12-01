# v3.0 Hoenn pre-beta-2 smoke test (branch v3-qa2, from v3 eb6e3f484)

Emulator pass on the private mGBA (gdb port 2352) with the test-build-only mailbox harness (`tools_hns/qa/harness`, additions in `tools_hns/qa/harness2`).
Player setup: 8 Kanto + 8 Johto badges, game cleared, E4 round 2 cleared, Hoenn Ticket + Johto Ticket in the bag, VAR_MAP_SCENE_VERMILION_CITY = 3.
Evidence is under `tools_hns/qa/evidence2/` (shots + logs; the full run log is `logs/qa2_full_run.log`, the early FAIL lines in it are harness set-up mistakes that were fixed and re-run).

| # | Item | Result | Evidence / notes |
|---|---|---|---|
| 1 | Ship Vermilion to Slateport, walk off the dock | PASS | Real pier trigger at Vermilion (23,33): sailor menu lists OLIVINE / SLATEPORT / EXIT; SLATEPORT sails, arrives `SlateportCity_Harbor` (10,13) (`shots/t01_b_menu_slateport.png`, `t01_c_arrive.png`). Walking down + right onto the mat and pressing DOWN reaches `SlateportCity` (28,13) (`logs/t03.out`). The mat needs the DOWN press, as at every other FRLG harbour. |
| 2 | Slateport Center heals + sets respawn, Mart sells | PASS | Party at 1 HP healed to full by the nurse; heal location = SlateportCity after entering the Center via its door; the Mart clerk opens the full shop list with money shown (`shots/t02_c_healed.png`, `t02_d_mart1.png`, `logs/qa2_full_run.log`). |
| 3 | Birch's lab: recap, Brendan & May battle, Birch battle | PASS | Entered through the real Littleroot door, walked onto the trigger row: recap text, tag battle (Lv 79 ace) won, `FLAG_HCAST_LAB_DONE`, `VAR_HCAST_LAB_SCENE`=1, rivals removed, Birch offer, Birch battle won, `FLAG_HCAST_BIRCH_MET` and both trainer flags set (`shots/t03_*`). |
| 4 | Hoenn route trainer, levels scale | PASS | Route 102 Rick: top mon Lv 73 with 0 Hoenn badges, Lv 76 with 3 badges (formula 80 + badges + 1 - 8); Hoenn trainer music plays (`shots/t04_a_rick_battle.png`, `t04_b_rick3.png`). |
| 5 | Roxanne, badge | PASS | Rustboro Gym: six Lv 81 mons (first-gym ace), Hoenn gym-leader music, win gives `FLAG_BADGE_HOENN_STONE` (Hoenn badge count 1, progress cap 82) (`shots/t05_a_roxanne.png`, `t05_b_after.png`). |
| 6 | Doors in 3+ towns | PASS | Walking into the door tile fires the door-animation task (`Task_AnimateDoor` seen in 6-10 polls) and the warp completes: Littleroot (Birch's lab), Rustboro (Pokemon Center), Mauville (Pokemon Center), Lilycove (Department Store) (`logs/t06.out`). Detection is task-based, not a visual frame check. |
| 7 | Region-scoped features | PASS | Wild Poochyena on Route 102 plays `MUS_HOENN_VS_WILD` (`shots/t04_c_wild.png`); trainer fights play `MUS_HOENN_VS_TRAINER` / `MUS_HOENN_VS_GYM_LEADER`. Fly from Slateport to visited Lilycove lands at (24,15) (`shots/f_lilycove_arrived.png`). |
| 8 | Save in Hoenn, reload, ship back, Fly to Johto | PASS | Saved at the Slateport harbour (TrySavingData = 1); a fresh mGBA reloads into `SlateportCity_Harbor` with both tickets and badges; the harbour sailor sails back to `VermilionCity` (23,32) (`shots/t08_vermilion.png`); Fly from Vermilion to Goldenrod arrives (28,37) (`logs/t08.out`). |
| 9 | League gate, fewer than 8 badges | PASS (text FIXED) | 7 Hoenn badges: guards at Ever Grande League 1F stay put, the player stays on the map after repeated UP presses; 8 badges: admitted to `EverGrandeCity_Hall5`. FAIL found in the dialogue: the guard text was clipped at the box edge ("TRAINER" and "GYM BADGE" lost their last letter). Fixed, see below (`shots/t09_a_guard_text.png` is the fixed render). |
| 10 | No crash on Lilycove, Mauville, Fortree, Mossdeep, Sootopolis | PASS | Warped into each and ran 316-339 frames, game alive on the right map; Sootopolis reached through Steven's flight from his Mossdeep house (7 badges) at (43,32), 324 frames (`shots/t10_*`). |

Counts: 10 items, 10 PASS (item 9 needed a text fix), 0 open FAIL.

## Found and fixed
- **Hoenn dialogue overflowed the message box** (found at the League guards): the Emerald strings were ported unwrapped and 493 lines in 126 Hoenn maps were wider than the FRLG box (about 208 px), so the last letters were cut off on screen. Added `tools_hns/qa/reflow_text.py` (re-wraps only the overflowing paragraphs, greedy at 200 px, first break `\n`, later breaks `\l`); it re-wrapped 538 paragraphs in 140 files (data/maps/* in the four Hoenn groups, and data/scripts/hoenn_*.inc had none). Rebuilt, re-ran the League guard test: text now fits. Line breaks only changed; no words changed. Text such as "{PLAYER} received the KNUCKLE / BADGE" now breaks earlier because the checker assumes a 7-letter name.

## Not tested / notes
- The other 9 checks did not use a Hoenn-built text re-test after the reflow (text only changed; the build is clean and the League test re-ran green). A quick look at a few more reflowed maps in game is worthwhile.
- Door animation frames were detected by the animation task, not compared visually.
- The recap/Brendan & May/Birch battles ran with a Lv 100 autopilot party; no check of the "need two mons" refusal branch.
