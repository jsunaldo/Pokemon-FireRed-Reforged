# v3 route trainers + badge scaling: acceptance checklist

Branch `v3-route-trainers` (worktree wt-rt), from `v3`. Never pushed. Written before building.
Reserved: FLAG_EXT_GENERAL(192..255), VAR_EXT(128..159). Trainer ids: 1000..1399 (above Johto core 769..804).

1. [ ] Clean build: `make clean && DEVKITARM=/opt/devkitpro/devkitARM make modern -j8`.
2. [ ] Grep proof: every trainer object in `hns_johto/dropped_scripts.json` is either restored (object + script + table row) or on the skip list with a reason (`tools_hns/rt/rt_report.md`). Check script `tools_hns/rt/rt_check.py`.
3. [ ] Johto route trainers: placement from HnS (x, y, sight, facing, movement); teams from Crystal Legacy by class+name, else HnS; Gen 1-3 only; substitutions listed.
4. [ ] Johto badge scaling: top mon = (65 + JohtoBadges + 1) - 8; relative gaps kept; implemented via `BossLevel`.
5. [ ] Kanto route-trainer scaling rule: written, implemented, early routes (before badge 2) unchanged; gyms/E4/rival/bosses untouched; formula + before/after table (5 trainers x 2 badge counts).
6. [ ] Hard Mode: route scaling never exceeds the current level cap.
7. [ ] Headless mGBA (harness from wt-link/tools_hns/link): 2 Johto route trainers at 0 and at 3 Johto badges, levels from `gEnemyParty` match the formula.
8. [ ] Headless mGBA: 2 Kanto route trainers at 2 badge counts.
9. [ ] Headless mGBA: at least one sight trigger starts a battle.
10. [ ] Report: counts, formulas, Kanto table, evidence, problems.

## Results
1. [x] Clean build passes (`make clean && DEVKITARM=/opt/devkitpro/devkitARM make modern -j8`), twice (before and after the Hard Mode clamp change).
2. [x] `python3 -B tools_hns/rt/rt_check.py`: 221 HnS trainer objects = 156 restored + 65 skipped with a reason, 0 holes. Skip list and reasons: `tools_hns/rt/rt_report.md`.
3. [x] Placement from HnS (x, y, sight, facing, movement); all 156 sit on passable tiles. Teams: 148 objects Crystal Legacy (class+name; Ruth, Beverly, Jamie and Darin matched by name across a class HnS renamed), 8 objects (6 trainers: Devin, Grant, Thom & Kae, Duff & Eda, Nard, Richardo) HnS teams; 1 species substitution (Dudunsparce -> Dunsparce).
4. [x] Johto: `JohtoRouteScaleLevel`, top = 65 + JohtoBadges + 1 - 8.
5. [x] Kanto: `KantoRouteScaleLevel`, top = next-gym-ace(KantoBadges) - 3 from 2 badges; list in `src/data/route_trainer_scaling.h` (200 base + 73 rematch raise-only). Table: `tools_hns/rt/kanto_table.md`.
6. [x] Hard Mode: top mon clamped to `GetLevelCap()`; test hardmode_clamp.
7. [x] Johto Mikey (Route 30) 0 badges [56,58], 3 badges [59,61]; Alan (Route 36) 0 badges [58,58], 3 badges [61,61]; all equal the formula.
8. [x] Kanto Keigo and Elijah (Route 6): 1 badge unchanged [18,18]; 2 badges [21,21]; 5 badges [47,47].
9. [x] Sight triggers fired on every run (Mikey dist 3 / range 2, Alan 4/5, Keigo 6/5, Elijah 4/3).
10. Report: see the hand-back message. Evidence: `tools_hns/rt/harness/` (scripts) and the scratchpad jt.log files.
