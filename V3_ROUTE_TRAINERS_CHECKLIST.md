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
(filled in at the end)
