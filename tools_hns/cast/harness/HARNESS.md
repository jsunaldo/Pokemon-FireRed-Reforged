# Johto cast headless harness

Copy of the route-trainer harness (wt-rt/tools_hns/rt/harness). Same test-hook build (frl_jtest.c), paths point at wt-cast.
- `make_clone.sh`: clean rebuild of a scratch clone with the hook (test build only, never shipped). Copy frl_jtest.c, jt.py, consts.py to the scratch dir `H` first.
- `run_cast.py`: acceptance run. Levels from gEnemyParty at battle start; ace == GetLevelCap() at several cap values; repeat battles.
- mGBA's `-g` stub always listens on 2345; `jt.start()` waits until it is free and `jt.stop()` kills only its own PID.
