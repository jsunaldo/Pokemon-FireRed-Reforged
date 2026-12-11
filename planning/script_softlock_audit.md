# Script softlock audit (2026-12-10)

Trigger: reading a Ruins of Alph chamber wall panel (bg sign) left the text box on screen. The script was `msgbox X, MSGBOX_DEFAULT` + `end`.

## Engine facts (verified in src/)
- `MSGBOX_DEFAULT` (Std_MsgboxDefault) = message + waitmessage + waitbuttonpress only: the box stays up. `MSGBOX_NPC` = lock + faceplayer + ... + release; `MSGBOX_SIGN` = lockall + ... + releaseall; `MSGBOX_AUTOCLOSE` = ... + release; `MSGBOX_YESNO` leaves the box open (caller must close).
- `ScrCmd_end` only calls `StopScript`. Only `closemessage`, `release`, `releaseall` (all call `HideFieldMessageBox`) or a map change close the box.
- `lock` / `lockall` freeze objects (`FreezeObjects_*`); only `release` / `releaseall` (`UnfreezeObjectEvents`) or a warp/field transition (fade-in unfreezes) un-freeze them. `end` does not.
- Giving an item (`giveitem`, Std_ObtainItem -> EventScript_ObtainedItem) ends with `msgbox Text_PutItemAway` (DEFAULT): the box is open afterwards, so the caller must `release`.

## Checker: tools_hns/check_script_softlock.py
Parses every script file (all `.include`d data/maps/*.inc, data/maps/*/scripts.inc, data/scripts/*.inc, data/event_scripts.s), reads the real gStdScripts table and simulates the real std script bodies. DFS over every control-flow path (goto/call/return/goto_if_*/call_if_*/case/trainerbattle continuation/fall-through, call depth 16) with state (message box open, player locked). Entry points: every object / bg / coord event script from map.json, every map script table entry (ON_FRAME_TABLE, WARP_INTO_MAP_TABLE) and ON_TRANSITION / ON_LOAD / ON_RESUME / ON_RETURN_TO_FIELD scripts (these run immediately: any text or lock is flagged). Trainer scripts start locked.

Findings: `box_open_at_end`, `locked_at_end`, `text_in_immediate`, `falls_off` are REAL (exit 1, unless in tools_hns/script_softlock_ignore.json with a reason). MAYBE (only with `--maybe`): dynamic jumps, and `default_end`.
Model limit: both branches of every condition are explored, so an `end` that is the default arm of an exhaustive `switch/case` run (or of two compare-gotos on one variable, or `goto_if_set F` + `goto_if_unset F`) is treated as unreachable and reported as MAYBE `default_end` only. That pattern is how vanilla FRLG/Emerald write exhaustive dispatch; ~164 such sites exist (state at that `end` would be bad only if the value domain were not covered).
Ignore list (2 entries, both the same vanilla script): TwoIsland_House_EventScript_ChooseMoveToTeach - trailing `end` unreachable because a HAS_*mushroom flag is always set by the check before it.

## Results
- Naive 2-line scan (commit 10771691f) fixed 13: Ruins of Alph chamber panels x5 (bg signs) + B1F NPCs x3, Rustboro DevonEmployee2 + Man2, Pacifidlog Girl, Cycling Road North/South clerks. The new checker re-finds all 13 when that commit is reverted (verified).
- New real bugs found by path simulation (all in one Hoenn-port NPC): Mauville Game Corner Porygon prize girl ended `closemessage; end` with the player still locked (`lock` at entry) in three places: ChoosePokemonPrizeMessage (claim), GotPorygonPrize (already claimed), PorygonUpgradePrize. Fixed by adding `release` before `end`.
- 4842 entry scripts simulated, 0 REAL after fixes. 0 text_in_immediate, 0 falls_off. Kanto vanilla scripts: 0 flagged after modelling the exhaustive-switch convention (no vanilla edits).
- RuinsOfAlph_PuzzleAndRewardChambers/* was not touched here (already fixed in 10771691f).

## mGBA verification (scratchpad/softlock/shots/)
Talk, run the dialogue out, then press the d-pad and confirm the position changes and the box is gone: all PASS: hiker_alph_b1f (RuinsOfAlph_B1F_EventScript_Hiker), rustboro_man2, cycling_clerk_north, pacifidlog_girl, mauville_porygon_claimed, mauville_porygon_upgrade. Negative control (Hiker reverted to MSGBOX_DEFAULT in the test clone) FAILS: the box stays on screen after the script ends (NEGCTRL_buggy_box_stuck.png). Note that an NPC with `MSGBOX_DEFAULT` leaves the player able to walk (no lock) but with the box stuck on screen; a locked script (Porygon prize) leaves the player frozen.
