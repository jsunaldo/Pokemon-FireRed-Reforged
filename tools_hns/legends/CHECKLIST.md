# Johto legendaries (v3-legends) acceptance checklist

Gate macro: `FLAG_LEGENDS_JOHTO_LEAGUE_CLEARED` in include/constants/legends.h (currently FLAG_SYS_GAME_CLEAR, repoint at merge).
Levels: Ho-Oh 60, Lugia 60 (Crystal Legacy); Celebi 40 (HnS).

Build
- [ ] `make clean && make modern` clean (no warnings from new files)

Static checks
- [ ] ITEM_GS_BALL / ITEM_RAINBOW_WING / ITEM_SILVER_WING are POCKET_KEY_ITEMS, importance 1, slots 240-242 (were unused ITEM_0F0..0F2)
- [ ] flags FLAG_EXT_GENERAL 48..63 and VAR_EXT 56..63 only
- [ ] nothing references HollowIsle_BellTower_Roof / ChitinIsle_Woods (and no Crown Isle region links)
- [ ] every legend battle uses setwildbattle + StartLegendaryBattle (randomizer RCAT_STATIC hook)

Emulator (tools_hns/legends/harness, results in RESULTS.md)
- [ ] Ho-Oh: object hidden without RAINBOW WING; with it, visible; battle at Lv 60; hidden afterwards (fainted/caught) and does not return on re-entry
- [ ] Ho-Oh: fleeing leaves it to reappear on re-entry (Mewtwo pattern)
- [ ] Lugia: same as Ho-Oh with SILVER WING
- [ ] Rainbow Wing given by the Tin Tower 1F sage only when the gate flag is set; once only
- [ ] Silver Wing given by the Pewter old man only when the gate flag is set; once only
- [ ] GS Ball given at Goldenrod Pokecenter only when the gate flag is set; once only
- [ ] Kurt with GS Ball: studies it, returns it, state advances
- [ ] Ilex shrine without state 2: plain text; with state 2: place the ball -> Celebi appears -> battle Lv 40
- [ ] after Celebi caught/fainted the event is finished (shrine plain again, Kurt no longer reacts)
