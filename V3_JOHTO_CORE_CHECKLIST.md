# v3.0 Johto core acceptance checklist (branch v3-johto-core)

Scope: Pokemon Centers, Marts + Goldenrod Dept Store (+elevator), Cianwood Pharmacy (Leftovers), the 8 Johto gyms
(leaders + gym trainers) with badge-count level scaling, 8 Johto badge flags. Never push; work only in this worktree.

1. [x] Clean build: `make clean && DEVKITARM=/opt/devkitpro/devkitARM make modern -j8`.
2. Headless mGBA checks (harness: scratchpad jcore/ = victor's GDB protocol + a gJT test hook; see tools_hns/jcore/HARNESS.md):
   - [x] 2a. Heal at 3 different Centers (Violet, Goldenrod, Cianwood): party wounded to 1 HP, talk to nurse, HP full.
   - [x] 2b. PC at a Center opens (script starts).
   - [x] 2c. Buy one item at 3 Marts: Violet, Cherrygrove, Olivine Cafe clerk (LEFTOVERS only, price 5000).
   - [x] 2d. Dept Store elevator: step in at 1F, floor menu opens, ride 1F -> 3F -> B1F, arrive on the right floor.
   - [x] 2e. Falkner first (0 Johto badges): enemy ace level read from gEnemyParty = 66; Zephyr flag set.
   - [x] 2f. A different leader second (Whitney, 1 badge): ace = 67; Plain flag set; count = 2.
   - [x] 2g. Gym trainer scaled to ace-7 (Abe at 0 badges: 59).
   - [x] 2h. Johto badge flags are in the extended range (FLAG_EXT_GENERAL 0-7) and read back set.
3. [x] No vanilla Kanto content changes except shared C code (git diff --stat vs v3 shows only: constants, shared C, Johto maps/layouts, new data).
4. [x] Every Johto gym is statically traversable from the entrance to a tile next to its leader (tools_hns/jcore/jcore_reach.py).
5. [x] Report: what works, scaling design, CL -> FR team mappings, simplified puzzles, test evidence, problems.

## Results (2026-11-29)
All checks passed in the final headless run: docs/v3_johto_core_test/final_run.log + results.json.
Static gym reachability: tools_hns/jcore/jcore_reach.py. CL->FR trainer mapping: tools_hns/jcore/trainers_report.md; marts: tools_hns/jcore/maps_report.md.
