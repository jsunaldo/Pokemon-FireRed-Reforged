# rocket2 harness (fled Rockets + Five Island shipping log)

Headless mGBA (GDB stub + the TEST-BUILD-ONLY `gJT` mailbox in `frl_jtest.c`, never in the shipped ROM). Derived from `tools_hns/ladder/harness`
(commands 60 = build a trainer party like battle start, 16/17/18 caps and trainer flags) plus:
- command 63: enemy party species -> res[0..5];
- `gJTHold` / `gJTHeld`: while the battle text box starts with these charmap bytes (0xFF-terminated) the autopilot stops pressing A, so the trainer's defeat speech can be screenshotted;
- `FrlTest_ScriptSnap` (appended to script.c in the clone only): `text_read()`; `sv4()` (gStringVar4) is used to read the msgbox / sight-scene text currently shown.

- `make_clone.sh`: incremental rebuild of the scratch clone (`scratchpad/rocket2/clone`) from this worktree + the hook.
- `run_rocket2.py [static parties hidden battles log rando walk shots]`: the acceptance run. Expectations are parsed from the source (trainer data, `route_peak_table.h`, `johto_core.c`, map.json, `data/scripts/rocket2.inc`).
  static = ids / flag / class / trainer tiles walkable / BFS reachability of every warp with the trainers as obstacles (water + collision);
  parties = levels + species at 0/3/8 Johto badges (the real `CreateNPCTrainerParty`); hidden = trainers absent until the Five Island warehouse is cleared;
  battles = every trainer: sight scene, intro text, team + levels at battle start, defeat speech, flag set, post-battle text, no re-trigger;
  log = the warehouse desk (before / after clearing, all pages, PC unchanged); rando = trainer-randomizer remap is stable and reversible;
  walk = live closed-loop walk from the entry warp to every other warp on each edited map (sight scenes + battles resolved by the autopilot);
  shots = overworld screenshot beside each trainer.
- `ladder_run.py`: the level-ladder suite (`tools_hns/ladder/harness/ladder.py`) pointed at this clone.
- `rocket2_walk.py`: static walkability + BFS helper.
- mGBA's stub port is patched into a private app copy per port (`scratchpad/mgports/mgba_<port>.app`, word at file offset 1330120 = `movz w8,#port`, then `codesign --force --deep -s -`).
- Paths: edit `H` / `WT` in jt.py, ht.py, consts.py, make_clone.sh.
