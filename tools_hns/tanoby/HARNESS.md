# Tanoby Chambers harness (v3-tanoby)

`run_tanoby.py` (PORT env, default 2350): before/after the Tanoby Key gate, catch tracking (GiveMonToPlayer path, hook cmd 70), party + PC scan
(cmds 71/72/73), researcher milestones 7/14/21/28 incl. full-bag pending (cmds 75/76), all 7 wall prizes (incomplete / complete / once / full bag),
phantom Entei (absent / present / reachable on foot / trainer battle, Lv 70 / lose keeps it / win removes it + Sacred Ash once / full bag keeps the ball),
Entei story flags untouched, save -> reload. Screenshots go to `<scratch>/tanoby/shots/` (uses the sGpuRegBuffer shadow regs, IO scroll regs are write-only).
- `make_clone.sh` builds the test clone (frl_jtest.c hook, test build only; the shipped ROM has 0 FrlTest symbols). Paths: edit `H` in jt.py/ht.py/make_clone.sh.
- Needs `base.sav` (any booted-to-overworld save) in the scratch dir; mGBA copies live in `<scratch>/mgports/mgba_<port>.app`.
- A real ball throw is not driven (battle-menu key taps are unreliable); the catch hook sits in GiveMonToPlayer, which Cmd_givecaughtmon calls.
- Prizes (final set): 7 letters MASTER BALL, 14 ABILITY CAPSULE, 21 GOLD BOTTLE CAP, each wall a BOTTLE CAP, phantom win SHINY CHARM + SACRED ASH.
  Table at the top of data/scripts/tanoby_unown.inc; if you swap one, update CHAMBERS / the milestone checks here.
- `item_tests()` (end of run_tanoby.py): items are used through the REAL UI (hook cmd 80 opens the bag; A, A, A, stat row, B to leave) and state is read back
  with hook cmds 81-85 (IVs/ability/stats). Shiny charm: 1M `RollPlayerPersonality` trials with/without the charm (cmd 88, expect ~122 vs ~366 shinies) plus
  seed-replay patterns (cmds 89/90) proving the reroll count is exactly 2 extra. Needs item ids 378-381 and ITEM_NAME_LENGTH 16 (names up to 15 chars).
