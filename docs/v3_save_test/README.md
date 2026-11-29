Throwaway test hook (never ship). To reproduce: copy the tree to /private/tmp/save_test, add
frl_savetest.c to src/, make CB2_Overworld (overworld.c) and CreateNPCTrainerParty (battle_main.c)
non-static, call `FrlSaveTest_Keys()` from ReadKeys() in main.c, build, then
`python3 t.py rom.gba 30` twice against the same .sav (needs a real v2.x Continue-able save).
Run 1 sets/saves/reloads and probes tiers; run 2 (fresh process) verifies from disk.
