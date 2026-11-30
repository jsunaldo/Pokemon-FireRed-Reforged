# Region link headless harness

Copy of the Johto-core harness (wt-jcore/tools_hns/jcore/harness) with extra test-hook commands in `frl_jtest.c`:
10 = VarSet, 11 = read flag/var into res[0]/res[1], 12 = add/remove bag item, 13 = run `EventScript_GiveHoennTicket`.
- `harness/make_clone.sh`: clean rebuild of a scratch clone with the TEST-BUILD-ONLY hook (never in the shipped tree).
- `harness/run_link.py`: the acceptance run (Celio ticket, Vermilion <-> Olivine, no-ticket refusal, Crown route gone, mart/chef, Hoenn hook).
- `harness/consts.py`: resolves FLAG_/VAR_/ITEM_ values through the C preprocessor.
- mGBA's `-g` stub always listens on 2345; `jt.start()` waits until the port is free and `jt.stop()` kills only its own PID.
- Paths: edit `H` (scratch dir) in jt.py / run_link.py / make_clone.sh.
