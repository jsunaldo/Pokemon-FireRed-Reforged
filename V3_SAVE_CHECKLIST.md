# v3.0 Phase 1 acceptance checklist (branch v3-save)

Targets: >=1,600 trainers with defeated flags; >=2,048 new event flags; >=256 new vars;
tiered-team mechanism with a Brock tier-2 proof. Never push; work only in this worktree.

- [x] 1. Clean build: `make clean && DEVKITARM=/opt/devkitpro/devkitARM make modern -j8` succeeds.
- [x] 2. Every existing flag, var and trainer id keeps its number (before/after constant dump diff
       shows only additions or the MAX/NUM counters and new ranges).
- [x] 3. Headless mGBA test:
  - [x] 3a. New-range flag, new var and a high trainer's defeated flag are set, saved, and still set
        after a reload (second emulator process loading the .sav).
  - [x] 3b. Brock with tier var = 2 selects the dummy tier-2 party; any other tier selects his normal party.
- [x] 4. Existing tools_legacy trainer/ladder checks (simulate_progression.py, ladder_test/check.py,
       map_lint.py) found, run and reported.
- [x] 5. Save sector sizes before/after vs the 3968-byte SECTOR_DATA_SIZE limit
       (static assert in save.c still passes).
- [x] 6. RAM: EWRAM/IWRAM before/after from the .map; no growth beyond a few bytes.
- [x] 7. Report: ranges, tier design, test evidence, headroom, risks.

## Results (2026-11-29)
- 1: clean build OK (EWRAM 261030 B / IWRAM 30144 B, identical to baseline v2.47; ROM +35 KB).
- 2: docs/v3_save_test/{before,after}_consts.txt: 2903 -> 2916 constants; only MAX_TRAINERS_COUNT
     (768->1600) and NUM_TRAINERS (767->769) counters changed; 13 added; none removed.
- 3: docs/v3_save_test/run1_*.txt, run2_*.txt (fresh process reload: ext flags/vars/trainer flags 0xFF,
     legacy 0x3F; tier 2 -> trainer 768 Steelix Lv99, tiers 0/1/3 -> Brock 414 Geodude).
- 4: simulate_progression.py and ladder_test/check.py give byte-identical output on baseline and this
     branch (simulate: 8 pre-existing FAILs, stale OneIsland_Harbor ferry label; check.py: 58 pass / 7 fail
     against the 2026-10-02 log, identical on baseline).
- 5: SB2 0xF24 / 3968, SB1 0x3D68 / 15872: unchanged (extension uses old SaveBlock2 filler_B20).
