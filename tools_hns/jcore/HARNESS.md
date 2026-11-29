# Johto core headless harness

- `harness/make_clone.sh`: rsyncs this worktree into a scratch clone, patches in `frl_jtest.c` (a TEST-BUILD-ONLY mailbox + key injector,
  hooked from `CB1_Overworld` and `ReadKeys`), and does a CLEAN rebuild there (rsync keeps stale mtimes). The shipped tree never contains the hook.
- `harness/jt.py`: mGBA GDB-stub client (protocol from the Victor ladder harness, `/private/tmp/frl-victor/run/ladder.py`) + helpers.
- `harness/run_tests.py`: the acceptance run (heal, PC, marts, elevator, gym ace levels). Evidence goes to `jt.log` and `results.json`.
- mGBA 0.10.5 has no port option: `-g` always listens on 2345, shared with other agents' runs, so `jt.start()` polls `lsof` until the port is free,
  then launches ITS OWN mGBA and kills only that PID. First run plays the intro once and writes `base.sav`; later runs press Continue.
- Paths inside the scripts point at the session scratchpad; edit `H`/`WT` to reuse.
