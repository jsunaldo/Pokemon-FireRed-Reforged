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

## Beta 51 note (test refresh)
Current runs: `main_g1.py` / `main_g2.py` / `main_g3.py` (round-2 aces + rematch posts on the beta 49 ladder: Will 79 Koga 80 Bruno 81 Karen 82 Lance 85,
cap 83 before the four are beaten, 85 after) and `main_lance.py` (Lance ace read from johto_core.c; flags are judged from snapshots taken before the
Hall of Fame -> credits -> soft reset). `main_ab/cd/c2/ef/final/rest.py` are the superseded pre-beta-49 probes (66+badges ladder, Lance 80): kept for
history, expect FAILs on the old numbers. All main_*.py now exec `run_e4r2.py` from their own directory.
