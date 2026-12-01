# v3 QA3 runs (Hoenn legends, Dewford, Johto water, scenes)

Test-build-only harness (mGBA GDB stub + a TEST-BUILD-ONLY `gJT` mailbox in `frl_jtest.c`, never part of the shipped ROM).
Derived from `tools_hns/qa/harness` and the Hoenn legends harness; paths point at the session scratchpad `.../scratchpad/qa3` and the private mGBA on port 2350.

- `frl_jtest.c`: adds mailbox commands 28 (set the party from species ids), 29 (set a party slot's four moves) and 30 (read the flash level) to the earlier set.
- `make_clone.sh`: clean rebuild of a scratch clone of `wt-qa3` with the hook.
- `tq.py <test>`: sky, regice, tomb, tomb2, sealed, flashes, johto, johto_nb, raikou. A BFS walker over the reach tool's Hoenn/Johto world follows real paths (warps, arrow warps, rock prompts).
  Palette polling (`BG palette` deviation) detects the legendary tint flashes; encounters are recorded per battle while shuttling on water.
- Dewford / Sootopolis / Fortree use `tools_hns/htrain/harness/run_hpuz.py` unchanged (paths re-pointed to the scratchpad `qa3hp`).

Results: `V3_QA3_RESULTS.md` at the worktree root.
