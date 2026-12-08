# Edge-case harness (beta 50 / 51 fixes)

- `slots_rbet.py` (beta 50): at the Mauville slot machine R always bets the max (tops the wager up to 3) in the default Options Button Mode
  "Help" (`BM=0`), also `BM=1` (LR) / `BM=2` (L=A); DOWN bets 1; A with no bet does nothing; rounds deduct exactly 3; payouts are table sums.
- `saveloc.py` (beta 51): patches SaveBlock1 location / continueGameWarp / lastHealLocation in sector 1 of the test save (checksum recomputed), boots
  through the title Continue and checks where the player lands: valid location untouched; out-of-range location (group 2 map 99 = removed Crown
  Isles, or a group past the table) -> continueGameWarp -> lastHealLocation -> Pallet Town (6,8). The quest-log return path
  (CB2_EnterFieldFromQuestLog) uses the same helper but is not driven here.
- `frl_jtest.c` = standard FrlTest hook + cmds 41/43/44/45 (party/move setup, run a script pointer), 46/47 (read/set coins). `make_clone.sh` builds a git-archive clone of the v3 worktree.
- Paths: edit `H` in jt.py/ht.py/consts.py/make_clone.sh. `PORT` env = mGBA port.
