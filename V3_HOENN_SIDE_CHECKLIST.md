# v3 Hoenn side systems: checklist (branch v3-hoenn-side)

Generators and checks live in `tools_hns/hoenn_side/` (`hoenn_wild.py`, `close_doors.py`, `reach_check.py`, `harness/`).

## 1. Hoenn Safari + REED
- Wild tables: only Gen 3 species in the six Safari areas (`hoenn_wild.py`, checked by `reach_check.py`). Coverage: `python3 tools_hns/babies/coverage_regions.py` -> Hoenn 125/135 covered, 10 legendary events, 0 gaps.
- Gap fills: Treecko (South), Torchic (North), Mudkip (Northwest surf), Feebas (Northwest super rod), Lileep (North rock smash), Anorith (Northeast rock smash), Azurill (Route 104 land 1% slot), Relicanth (Route 134 fishing 4% slot), Castform (Route 119 land 1% slot).
- Gate = `Route121_SafariZoneEntrance` (Emerald layout): SAFARI GAME (500 yen, 30 balls, 600 steps) or, once `FLAG_RANGER_STAMP_HOENN` is set, SAFARI GAME / FREE ROAM. `VAR_SAFARI_WHICH` 3 = Hoenn Safari Game, 4 = Hoenn Free Roam; `data/scripts/safari_zone.inc` routes the exits.
- REED (trainer 2100, gfx HIKER, pic PKMN RANGER M): battle offered after `FLAG_HOENN_LEAGUE_CLEARED`; win sets the Hoenn stamp (and gives the Ranger Pass if missing). Ace at the level cap through `IsCapScaledRematchTrainer`.
- The exit attendant in Safari South moved from the door's landing tile to (31,34): it blocked the arrival path.

## 2. Closed doors
- `close_doors.py` removed every warp into HoennOutOfRegionStub (dest warp ids renumbered) and put a message on the tile: coord trigger + push back (walkable tiles), sign (wall/door tiles), cable-club attendants (Pokemon Center 2F link doors).
- Messages: `data/scripts/hoenn_closed.inc`. Not done, owned by v3-hoenn-cast: `CaveOfOrigin_Entrance` (9,5) and `LilycoveCity_ContestLobby` (9,1) (21,1). After that branch merges run `python3 tools_hns/hoenn_side/close_doors.py --include-reserved` (scripts `Hoenn_Closed_CaveOfOrigin` / `Hoenn_Closed_ContestHall` already exist) and `reach_check.py`.

## 3. Rematch tiers
- Hoenn leaders: after `FLAG_HOENN_LEAGUE_CLEARED` each leader offers a rematch (`data/scripts/hoenn_rematch.inc`). Trainer ids 2101-2108 (`TRAINER_HREMATCH_*`) share the first-fight EL party arrays and own defeated flags; the ace is at `GetProgressLevelCap()` (100), other mons keep their EL gaps. A win sets `FLAG_TIER_HOENN_n_G123` (EXT 112-119): two trainer-card pips, because Hoenn has one rematch tier.
- Hoenn League: after the first clear every later run uses the same teams with aces cap-4 / -3 / -2 / -1 / cap (96 97 98 99 100) (`GetHoennLeagueAce`).

## Ids / flags / vars
- Trainers 2100-2108 (`opponents_hoenn_side.h`, `MAX_TRAINERS_COUNT` = 2150).
- No new flags or vars: reuses `FLAG_RANGER_STAMP_HOENN` (EXT 914), `FLAG_TIER_HOENN_*_G123` (EXT 112-119), `VAR_SAFARI_WHICH` values 3/4.
