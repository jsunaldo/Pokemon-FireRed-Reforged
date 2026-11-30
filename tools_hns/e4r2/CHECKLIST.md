# E4 round 2 + rematch infrastructure: verification checklist

Harness: `harness/` (mGBA gdb stub + test-hook ROM). Results: `RESULTS.md`, raw log `harness/evidence.log`.
Flags are set through the test hook (cmd 4/5 = flag set/clear, cmd 16 = progress cap / level cap / Hoenn badges).

## A. Level ladder (cmd 16, no battle)
- [x] A1 before game clear: progress cap = Kanto gym ladder (0 badges 12, 8 badges 65)
- [x] A2 game clear, Johto badges 0..7: progress cap 66..73
- [x] A3 8 Johto badges, four E4 r2 members not beaten: 78; all four beaten: 80
- [x] A4 E4 round 2 cleared: Hoenn badges 0..7 -> 81..88; 8 -> 93
- [x] A5 FLAG_E4_TIER3_CLEARED -> 100
- [x] A6 Hard Mode ON: GetLevelCap == progress cap at each stage above; Hard Mode OFF: 100

## B. Round 2 gate
- [x] B1 game clear + 7 Johto badges: Indigo room 1 is still the Kanto Lorelei flow (no E4 r2 battle)
- [x] B2 8 Johto badges: room 1 -> WILL battle; Will ace 74
- [x] B3 KOGA (room 2) ace 75, BRUNO (room 3) ace 76, KAREN (room 4) ace 77
- [x] B4 LANCE (champion room) ace 80; beating Lance sets FLAG_E4_ROUND2_CLEARED, gives ITEM_HOENN_TICKET + FLAG_GOT_HOENN_TICKET, warps to the Hall of Fame
- [x] B5 after clear: room NPCs show their cleared lines, no battle
- [x] B6 FLAG_JOHTO_CIRCUIT_CLEARED is gone from src/data/include; round 3 rematches read FLAG_E4_ROUND2_CLEARED

## C. Rematch posts (ace == current cap, rest keeps gaps)
- [x] C1 Red at Mt. Silver summit: hidden before E4 r2 cleared; after: battle, ace 100
- [x] C2 Lorelei (Four Island house): shown from round 2 era; ace == cap (78 before the four, 80 after, 81 after clear = round-3 team)
- [x] C3 Agatha (Pokemon Tower 7F): same
- [x] C4 Janine (Fuchsia Gym, game clear): Koga gone, Janine leads; ace == cap (e.g. 69 with 3 Johto badges); sets FLAG_TIER_KANTO_5_G12
- [x] C5 Blue (Viridian Gym, game clear): ace == cap; sets FLAG_TIER_KANTO_8_G12
- [x] C6 after E4 r2 cleared Janine/Blue use the round-3 (Gen 1-3) teams and set the G123 pips
