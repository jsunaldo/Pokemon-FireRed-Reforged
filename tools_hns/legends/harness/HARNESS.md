# Legends headless harness

Copy of the route-trainer harness (wt-rt/tools_hns/rt/harness), paths pointed at wt-legends and the scratchpad dir `.../scratchpad/legends`.
- `make_clone.sh`: clean rebuild of a scratch clone with the frl_jtest.c test hook (test build only, never shipped).
- `run_legends.py`: Ho-Oh and Lugia (hidden without wing / visible with it / Lv 60 species check / flee leaves it / win removes it).
- `run_events.py`: wings (gate), GS BALL (gate), Kurt, Ilex shrine -> Celebi Lv 40, flee retry, finished state.
- `jt.start()` waits for port 2345 (shared with other agents), launches the instant it frees, then verifies via lsof that the listener is OUR mGBA pid and retries otherwise; `jt.stop()` kills only its own pid.
- Needs `base.sav` (copied from another harness scratch dir) in the scratch dir, otherwise boot() cannot get past the title.
