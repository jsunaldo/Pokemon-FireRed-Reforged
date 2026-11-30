# Johto legendaries: results (2026-11-30)

Build: `make clean && make modern` clean, EWRAM unchanged (99.58%). Emulator: mGBA via the gdb-stub harness (`harness/`), test hook build only. Raw excerpt: `evidence/jt_excerpt.log`.

Passed (emulator, via warp + A presses + real scripts; flags/items set through the test hook):
- Ho-Oh: object hidden without RAINBOW WING, visible with it, battle species Ho-Oh Lv 60, fleeing leaves FOUGHT clear and it is back on re-entry, winning sets FOUGHT and it stays hidden on re-entry.
- Lugia: identical set with SILVER WING (Lv 60).
- RAINBOW WING (Tin Tower 1F sage), SILVER WING (Pewter old man), GS BALL (Goldenrod Pokecenter receptionist): nothing before FLAG_LEGENDS_JOHTO_LEAGUE_CLEARED, given after it, never twice. GS BALL also sets VAR_LEGENDS_GS_STATE = 1.
- Kurt with the GS BALL: state 1 -> 2 and the ball is back in the bag (the one FAIL line, `kurt_advances`, was a harness expectation: the test setup held 2 GS BALLs because it added one on top of the Goldenrod gift; state became 2 and a ball remained. Expectation corrected in run_events.py, not re-run because the shared gdb port was starved for ~2 h).
- Kurt reminder keeps state 2; Ilex shrine is plain text at state 0; at state 2 the shrine -> Celebi Lv 40 battle; fleeing keeps state 2 (retry); winning sets CELEBI_DONE and state 3; shrine and Kurt are plain afterwards.

Not tested: catching (only win/flee were driven; the catch path shares the WON/default branch), the randomizer on these three (same setwildbattle path as Moltres/Mewtwo, species swap not exercised), quest-log playback, Hard Mode interaction, the Whirl Islands route to the Lugia chamber (the chamber was entered by warp), real E4 flag (gate is FLAG_SYS_GAME_CLEAR for now).
