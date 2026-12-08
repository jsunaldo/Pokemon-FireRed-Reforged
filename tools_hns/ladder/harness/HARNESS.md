# Level-ladder harness (beta 51 ladder)

`ladder.py` checks GetProgressLevelCap() at every stage, trainer party levels at battle start (the real `CreateNPCTrainerParty`, called through
hook command 60) and the Hard Mode exp block in a real battle. **Every expected number is parsed from the game source** (src/pokemon.c,
src/johto_core.c, src/data/route_peak_table.h), so a ladder shift needs no edit here. `python3 ladder.py [caps|parties|battle ...]`.

- `frl_jtest.c` = standard FrlTest hook + cmd 16 (progress cap, GetLevelCap, Hoenn badges, E4R2 four beaten), 60 (build a trainer's party, levels
  -> res[0..5], count res[6]), 61/62 (set / read a party mon's level + exp). `make_clone.sh` also makes `CreateNPCTrainerParty` non-static in the CLONE only.
- Merges the earlier one-off ladder.py + ladder_b.py. Their Falkner/Clair/Morty trainer names were wrong (`TRAINER_JOHTO_LEADER_*`), which made the
  b44 regression show the Johto leaders at 87/88 (they were reading rematch-era Hoenn data).
- Paths: edit `H` in jt.py/ht.py/consts.py/make_clone.sh and `WTR` in ladder.py.
