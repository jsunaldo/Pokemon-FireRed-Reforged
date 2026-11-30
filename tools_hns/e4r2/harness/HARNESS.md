# E4 round 2 headless harness

Derived from the route-trainer harness (wt-rt). Test build only: `make_clone.sh` rsyncs this worktree into a scratch clone, patches in
`frl_jtest.c` (hook: gJT mailbox + key injection) and builds it. Extra hook command here: **16** = read progress cap / level cap / Hoenn
badge count / "four E4 r2 members beaten".
- `jt.py`: mGBA gdb stub driver. The stub port 2345 is shared with other agents; `start()` waits for the port and now refuses to attach unless the
  listener on 2345 is its own mGBA (another agent's emulator grabbing the port first caused resets/timeouts). Kill only your own PID.
- `run_e4r2.py`: helpers (`stage()` sets badges/flags, `fight_npc()`, `finish_battle()`, `caps()`).
- `main_ab.py` ladder (A), `main_cd.py` / `main_c2.py` / `main_lance.py` Indigo rooms (B), `main_ef.py` rematch posts (C).
- Gotchas: `command()` only acks when the overworld is idle, so never call it while a script runs. A-tap spacing under 0.3 s can skip dialogue.
  The champion room's scene starts from warp tile (6,19), not (6,15).
Paths: edit `H` in jt.py/consts.py/make_clone.sh (scratch dir) and `WT`.
