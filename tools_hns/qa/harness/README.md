# v3 QA integration harness

Emulator integration pass for v3 (branch `v3-qa`). Same approach as the per-feature harnesses (mGBA GDB stub + a TEST-BUILD-ONLY mailbox in
`frl_jtest.c`, never part of the shipped ROM), merged into one driver:

- `frl_jtest.c`: mailbox commands. 1 fresh Lv100 party, 2 warp, 3 turn, 4/5 set/clear flag, 8 money, 9 save, 10 trainer card, 11 Fly map, 12 VarSet,
  13 Town Map, 14 forget trainer, 15 read caps (Kanto/Johto/Hoenn badges, GetLevelCap, GetProgressLevelCap), 17 give/take item, 18 run a script label,
  19 give mon, 20 read money/coins, 21 set coins, 22 `Randomizer_BuildTables`, 23 count a species in party/PC, 24 party species, 25 set party level,
  26 field moves on slot 0, 27 keep party slot 0 only. `gJT.watch[]`/`wres[]` poll two flags + two vars every overworld frame, also while a script runs.
- `jt.py`: driver; `jt.start(2352)` launches the PRIVATE mGBA copy on gdb port 2352 (`QA_CL` selects the scratch clone). `shot(name)` renders the live
  PPU state (BG regs from `sGpuRegBuffer`, palettes, VRAM, OAM) with `ppu.py`; mode-0 BGs, windows and regular sprites (not affine sprites).
- `qa.py`: helpers (goto, flags/vars, caps, battles, bag/menu detection). `walk.py`: closed-loop BFS walker over the reach tool's map rules
  (Johto maps + the Indigo Plateau rooms), re-plans every key, presses A on blocked script tiles (surf prompt, whirlpool).
- `runs/`: the test scripts (t01..t13), `runq.sh` runs a list of them back to back.
- Build: `make_clone.sh` (clean rebuild of a scratch clone with the hook); for a quick rebuild after a data/script fix, copy the changed file into the clone and
  `make modern` there (incremental). Paths inside the scripts point at the session scratchpad (`H`, `WT`).

Findings and evidence: `V3_QA_RESULTS.md` at the worktree root, screenshots and logs in `tools_hns/qa/evidence/`.
