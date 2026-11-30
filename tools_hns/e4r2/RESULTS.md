# E4 round 2 + rematch infrastructure: results (2026-11-30, branch v3-e4-round2)

Emulator: mGBA, test-hook ROM built from this worktree (harness/). Raw logs: `harness/evidence/`. Flags set through the hook.
Levels are read from gEnemyParty at battle start. All battles then won by autopilot.

## A. Level ladder (30/30 pass) - evidence/A_ladder.log
Progress cap (mode independent): pre-clear Kanto ladder 12/35/65; Johto badges 0..7 -> 66..73; 8 Johto badges -> 78, 80 once
Will+Koga+Bruno+Karen are beaten; E4 r2 cleared + Hoenn badges 0/4/7/8 -> 81/85/88/93; FLAG_E4_TIER3_CLEARED -> 100.
Hard Mode ON: GetLevelCap == progress cap at pre-clear 35, Johto 2 (68), 8 badges (78), Hoenn 3 (84), League (93), final (100).
Hard Mode OFF: GetLevelCap == 100 at every stage.

## B. Indigo Plateau round 2
| check | result |
|---|---|
| B1 7 Johto badges: room 1 is still the Kanto Lorelei flow, no battle | PASS (B1_B5_C1.log) |
| B2 Will (room 1) levels [72,73,73,73,72,74] ace 74 | PASS |
| B2 Koga (room 2) levels [74,74,74,74,74,75] ace 75 | PASS |
| B2 Bruno (room 3) levels [75,76,75,76,75,76] ace 76 | PASS |
| B2 Karen (room 4) levels [76,75,76,76,75,77] ace 77 | PASS (B_karen_lance_first.log) |
| B2 room flag + trainer flag set after each win; cap after the four = 80 | PASS |
| B4 Lance (champion room) levels [79,78,79,78,79,80] ace 80 | PASS |
| B4 beating Lance: FLAG_E4_ROUND2_CLEARED set, FLAG_GOT_HOENN_TICKET set, ITEM_HOENN_TICKET in the bag, warp to the Hall of Fame | PASS (B4_lance_hoenn_ticket_hof.log) |
| B5 after clear: Will's room shows the cleared line, no battle | PASS |
Will/Koga/Bruno lines were captured in an earlier run whose log file was overwritten (values above are copied from that run's output).
Bug found and fixed in testing: without `playbgm` after the battle the warp to the Hall of Fame hung (savebgm state); added `playbgm MUS_SLOW_PALLET, 0`, as the vanilla scene does.

## C. Rematch posts (ace == current cap)
| check | result |
|---|---|
| C1 Red at Mt. Silver summit hidden before E4 r2 cleared; after: ace 100 (levels [100,82,84,84,84,87]) | PASS |
| C2 Lorelei (Four Island house) G12 team: cap 78 -> [75,75,76,76,76,78] (Dewgong, Cloyster, Slowking, Jynx, Piloswine, Lapras); cap 80 -> 80 | PASS (C_lorelei_agatha_g12.log) |
| C2 Lorelei round-3 (Gen 1-3) team at cap 83 (all six at 83) | PASS (C_r3_lorelei_agatha.log) |
| C3 Agatha (Pokemon Tower 7F) G12 team cap 78 -> [75,76,75,76,77,78]; R3 team at cap 83 | PASS |
| C4 Janine leads the Fuchsia Gym after game clear: cap 69 (3 Johto badges) -> [68,67,66,67,68,69]; FLAG_TIER_KANTO_5_G12 set | PASS (C_janine_blue_g12.log) |
| C5 Blue leads the Viridian Gym: cap 69 -> [69,68,67,68,68,69]; FLAG_TIER_KANTO_8_G12 set | PASS |
| C6 after E4 r2: Janine R3 ace 83 + FLAG_TIER_KANTO_5_G123; Blue R3 ace 83 + FLAG_TIER_KANTO_8_G123 | PASS (C_janine_blue_r3.log) |

## Not tested
- The Kanto gym rematch scripts that now also set FLAG_TIER_KANTO_n_G12 / _G123 (Brock, Misty, Surge, Erika, Sabrina, Blaine): build-checked only.
- Trainer-card pip rendering (flags verified, drawing not re-checked).
- Old Kanto pre-round-2 rematch ladder (E4 _2 / rival rematch, Giovanni-era scripts) with the new cap scaling: build-checked only.
- A full walk from the Indigo entrance (door/entry-close behaviour per room) was not done; rooms were entered by warp with the scene var set.
- Visual check of the new sprites (Will/Karen/Lance etc. use existing object graphics, see open items).
