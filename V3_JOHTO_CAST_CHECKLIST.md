# v3 Johto cast checklist (branch v3-johto-cast)

Gold (New Bark Town outside his house for the first battle, then the Mt. Silver Pokémon Center for any-time rematches), Silver (Dragon's Den Cavern, below the shrine), Prof. Elm (New Bark lab).
Rematch-style: ace = GetLevelCap(), rest keep their gaps. Trainers 1510-1512, flags FLAG_EXT_GENERAL 28-33, no vars needed.

## Build / data
- [ ] `make clean && DEVKITARM=/opt/devkitpro/devkitARM make modern -j10` clean
- [ ] trainers 1510/1511/1512 present in gTrainers (fit under MAX_TRAINERS_COUNT)
- [ ] Silver = CL RIVAL2 team 3 (Feraligatr variant): species, items, moves match parties.asm
- [ ] Gold has Typhlosion, Feraligatr, Meganium + 3 PROPOSED extras (Aipom, Politoed, Raichu)
- [ ] Elm = Corsola, Sudowoodo, Togetic, Crobat, Espeon, Porygon2 (ace last)
- [ ] scripts + text .included in data/event_scripts.s; LOCALID_CAST_* used; no em-dash/ellipsis characters

## Emulator (tools_hns/cast/harness)
- [ ] Gold: talk fires dialogue then battle; enemy levels read from gEnemyParty
- [ ] Silver: same
- [ ] Elm: same
- [ ] Ace level == GetLevelCap() at TWO different cap values (Hard Mode on, Kanto badges 0 vs 8 -> 12 vs 65, plus uncapped 100)
- [ ] Gaps below the ace preserved (Gold, Elm); Silver flat
- [ ] Repeat battle: win -> immediate re-talk shows cooldown, no battle; leave map and re-enter -> battle again; ace level again at cap
- [ ] NPCs reachable (no blocking of Well entrance / shrine door)
