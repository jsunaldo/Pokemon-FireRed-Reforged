# Johto Team Rocket arc (v3-rocket) acceptance checklist

Written before building. Tick with evidence in RESULTS.md.

- [x] 1. Build: `make clean && DEVKITARM=/opt/devkitpro/devkitARM make modern -j10` is clean (no warnings from new files).
- [x] 2. Slowpoke Well: no Rocket objects/trainers/scripts anywhere in SlowpokeWell_B1F/B2F or Azalea; Kurt + 2-3 Azalea NPCs say the Rockets attacked recently and a trainer named Gold stopped them. Text says Rocket disbanded only recently.
- [x] 3. Lake of Rage: Red Gyarados (shiny Lv 30) battle gives RED SCALE; then Lance + Giovanni-in-disguise appear; Lance's talk, yes/no, "help" => both leave (warp-away), Mahogany scene set. Refusal path loops. Text adjusted (player knows Lance and Giovanni).
- [x] 4. Mahogany: Lance scene fires on entering the shop after Lake of Rage; Ariana seen fleeing (no battle); Lance returns (the WHIRL PADDLE now comes from Prof. Elm in New Bark Town); shop-to-hideout warp is sealed (hideout unreachable); shop NPC explains.
- [x] 5. Whirlpool: Route 41 whirlpools block the water; with Paddle in bag, interacting crosses; without it, a hint message. 
- [x] 6. Radio Tower: after Mahogany, Rockets take over Radio Tower (Rocket grunts appear in 1F..4F, tower closed behaviors); 5F has Archer/Ariana/Executive battles, Card Key given at the top, Giovanni appears at the end and is battled (CL team), Rocket disbands; tower returns to normal after.
- [x] 7. Trainer ids allocated above 1152, scaled like Johto route trainers; CL teams.
- [x] 8. Flags/vars only in FLAG_EXT 16..39, VAR_EXT 40..55; documented.
- [x] 9. Headless mGBA runs for each of 3-6, with log evidence.
- [x] 10. ROM size reported; no EWRAM growth.

See RESULTS.md for evidence (items 3-6 each exercised in-emulator; a few untested sub-paths are listed there).
