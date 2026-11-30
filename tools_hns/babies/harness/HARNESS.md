# Route-trainer headless harness

Copy of the region-link harness (wt-link/tools_hns/link/harness) with two extra test-hook commands in `frl_jtest.c`
(14 = forget a defeated trainer, 15 = read Kanto badge count / level cap / trainer flag). Test build only.
- `make_clone.sh`: clean rebuild of a scratch clone with the hook. `run_rt.py`: the acceptance run (levels from gEnemyParty).
- mGBA's `-g` stub always listens on 2345; `jt.start()` waits until it is free and `jt.stop()` kills only its own PID.
- Paths: edit `H` / `WT` in jt.py, consts.py, run_rt.py and make_clone.sh.
