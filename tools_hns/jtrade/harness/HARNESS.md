# Johto trades + Goldenrod move tutor harness (v3-jtrade)
Copy of the dialog/tanoby harness (mGBA GDB stub + gJT mailbox) with extra test-hook commands in `frl_jtest.c`:
20 clear party, 21 give mon (species, level, gender, item), 22 set moves, 23/24/27 inspect a party mon, 25 set coins, 26 read coins/party count/VAR_JOHTO_TRADES_DONE, 28 open the summary screen.
- `make_clone.sh` builds a CLONE with the hook (the shipped tree never contains FrlTest symbols). Edit `H` in make_clone.sh/jt.py/ht.py/consts.py to your scratch dir.
- `run_jtrade.py`: 4 trades (wrong mon refused, exact mon/nick/OT/item/IVs/OT id/gender/level, done bit set, only once), Emy's male-Dodrio refusal, NPC standing tiles. 21 checks.
- `run_tutor.py`: Goldenrod tutor hidden <7 Johto badges / without Coin Case, teaches each of the 3 moves to a compatible mon for 1000 coins, refuses an incompatible mon (no charge), known move / short on coins / decline = no charge; Rock Slide tutor regression after the TUTOR_MOVE renumbering. 12 checks.
- `reach.py` (run from the repo root): static BFS - NPC not on a warp/coord tile, talkable from the door, door approach tiles free.
- `gen_tutor.py`: regenerates the Flamethrower/Thunderbolt/Ice Beam bits in `src/data/pokemon/tutor_learnsets.h` (rule: Gen 3 TM35/TM24/TM13 compatible OR the move is in the level-up list).
- mGBA port: each agent needs its own patched copy (`scratchpad/mgports/mgba_<port>.app`; port constant is the `movz` at file offset 1330120, re-sign with `codesign --force -s -`).
