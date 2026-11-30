# v3.0 UI results (branch v3-ui)

Trainer card region badge pages with rematch pips, and Fly to any region (L/R region pages on the Fly map and Town Map).

## Flag / var layout (v3-ui range)

`FLAG_EXT_GENERAL(64..127)` (= flags 0x940..0x97F) and `VAR_EXT(64..95)` (= vars 0x4140..0x415F). Nothing else is touched.

| Flags | Meaning |
|---|---|
| 64-71 | The 8 Hoenn badges (`FLAG_BADGE_HOENN_STONE` .. `FLAG_BADGE_HOENN_RAIN`, Emerald order). Placeholders until the Hoenn gyms land. |
| 72-87 | Kanto rematch tiers: 72-79 Gen 1-2 tier beaten, badge slots 1-8; 80-87 Gen 1-3 tier beaten, slots 1-8 |
| 88-103 | Johto rematch tiers: 88-95 Gen 1-2 (Falkner .. Clair), 96-103 Gen 1-3 |
| 104-119 | Hoenn rematch tiers: 104-111 Gen 1-2 (Roxanne .. Wallace), 112-119 Gen 1-3 |
| 120-125 | spare |
| 126-127 | PLACEHOLDER `FLAG_GOT_JOHTO_TICKET` / `FLAG_GOT_HOENN_TICKET`, guarded by `#ifndef` (the region-link agent owns the real ones; delete the placeholders when its branch merges) |

Formula (`include/constants/flags.h`): `FLAG_TIER_G12(region, n) = FLAG_EXT_GENERAL(72 + region*16 + n)`,
`FLAG_TIER_G123(region, n) = FLAG_EXT_GENERAL(72 + region*16 + 8 + n)`, region 0 Kanto / 1 Johto / 2 Hoenn, n = badge slot 0-7
(same order as that region's badge flags). Named versions `FLAG_TIER_<KANTO|JOHTO|HOENN>_<1-8>_<G12|G123>` exist for scripts.
The tier-team code sets the flag when the player wins that tier's team; the card reads them (1 pip = Gen 1-2 tier, 2 pips = Gen 1-3 tier).

| Vars | Meaning |
|---|---|
| `VAR_UI_JOHTO_FLY` = VAR_EXT(64) | bit n = Johto town n (MAPSEC_NEW_BARK_TOWN + n, 10 towns) visited; each is a Fly destination |
| `VAR_UI_HOENN_FLY` = VAR_EXT(65) | bit n = `sHoennFlyTowns[n]` visited (16 Hoenn towns, placeholders) |
| `VAR_UI_JOHTO_DUNGEON` = VAR_EXT(66) | bit n = Johto dungeon n (MAPSEC_DARK_CAVE + n) visited |
| VAR_EXT(67..95) | spare |

The visit bits are set in C (`RegionMap_NoteVisit`, called from `RunOnTransitionMapScript`), so no map script has to call
`setworldmapflag`. Fly visits did not get real flags because the whole range has room for 64 flags and the tier/badge layout uses 56.

## What was built

### Trainer card badge pages (`src/trainer_card.c`)
- The badge strip lives on the card FRONT (bottom, tiles 4-27, rows 16-17), not the back; the pages are there.
- L/R flips KANTO -> JOHTO -> HOENN (wraps). Pages exist only for the tickets owned: Johto from `FLAG_GOT_JOHTO_TICKET`, Hoenn from
  `FLAG_GOT_HOENN_TICKET`. With no ticket only Kanto shows and L/R pages nothing (the vanilla Help System still answers L/R then;
  once there is more than one page the card switches the Help System's L/R toggle off, see "Help System" below). Link cards stay Kanto-only.
- Each page loads its own 128x16 badge sheet into the card's existing `badgeTiles` buffer (no new buffer) and its palette
  into BG palette 3: Kanto = FR's `badges.png`, Johto = HnS's `badges.png` (`graphics/trainer_card/badges_johto.png`, copied unchanged),
  Hoenn = pokeemerald's `badges.png` (`badges_hoenn.png`, copied unchanged). All three share one 16-colour palette.
- Earned badges are drawn, unearned stay blank (as FR). Under an earned badge: 1 gold pip = Gen 1-2 rematch tier beaten, 2 pips =
  Gen 1-3 tier beaten. The pips are three tiny 8x8 tiles (96 bytes in ROM, tiles 224-226 of the card charblock, which were free).
- A small region label (`KANTO` / `JOHTO` / `HOENN`) with `L R` button glyphs is printed above the strip in the card's small font
  (window pixel (144,106)); it is reprinted every time the front is drawn.

### Fly / Town Map pages (`src/region_map.c`)
- Pages: KANTO, SEVII 1-3, SEVII 4-5, SEVII 6-7, JOHTO, HOENN. L/R cycles the unlocked ones (Sevii by the existing
  `FLAG_SYS_SEVII_MAP_*`, Johto/Hoenn by their ticket, or because the player is standing in that region). It works in both the Fly map and the Town Map.
  The label `<page>  L R PAGE` is printed in a new top-bar window at the top left.
- A page change fades out, swaps the BG0 tilemap, rebuilds that page's Fly/dungeon icons (the Johto/Hoenn pages build only their own
  icons, so the 64-sprite budget is not stretched) and fades in. The Fly map's old Switch button (shown after the E4 rematch) is gone; L/R replaces it.
  The Town Map keeps its Switch menu on the Kanto/Sevii pages.
- Johto page: HnS's real Johto map, 10 Fly towns, 23 route sections, Lake of Rage, 15 dungeon icons. Hoenn page: Emerald's map, placeholder sections and
  16 Fly towns that can never be "visited" until the Hoenn port fills `sHoennFlyDestinations` and sets bits in `VAR_UI_HOENN_FLY`.
- Fly destinations (Johto): Cherrygrove, Violet, Azalea, Goldenrod, Ecruteak, Olivine, Cianwood, Mahogany, Blackthorn land at their Pokemon Center
  heal spots (existing `HEAL_LOCATION_JOHTO_*`); New Bark lands south of the player's house door (20,12) because it has no heal spot.
- Real MAPSECs: all 217 Johto maps now have one (`tools_hns/ui/johto_mapsecs.py`), 100 of them (towns, routes, dungeons and cave floors) show the
  map-name popup with the real name from `hns_johto/map_meta.json` / HnS. Interiors share their town's MAPSEC (no popup when you walk in).

### Help System
`RunHelpSystemCallback` opens the Help overlay on L or R in single player. On the card (when it has pages) and on the region map
(when it has pages) the toggle is switched off with `HelpSystem_DisableToggleWithLRButtons()` (value 2 of the existing
`gHelpSystemToggleWithRButtonDisabled`) and restored on close. No new RAM.

## Expansions and fixed-size tables

| Table | Before | After |
|---|---|---|
| MAPSEC ids (`region_map_sections.json`) | 205 + NONE (`MAPSEC_NONE` = 205) | 251 + NONE (`MAPSEC_NONE` = 251): 3 unused `SEVII_ISLE_22..24` removed, +49 Johto ids. The u8 limit is 252 (0xFD-0xFF are `METLOC_*`): 1 spare id left, +8 when the Crown Isles go. |
| Hoenn MAPSEC ids | 0-87 reserved, no names | unchanged ids; names/positions for 54 of them in `region_map_hoenn.h` (separate table: the Kanto tables are indexed from `KANTO_MAPSEC_START`) |
| Region map layouts (`struct RegionMap.layouts`, heap) | 4+1 pages x 1200 B | 6+1 pages (+2400 B of heap, nothing static) |
| Region map tiles | 320 FR tiles | + 448 ext slots at tile 320 (end tile 768 of 960 usable; tiles 512-575 are reserved blanks because BG1's charblock, used by the Fly background and the Town Map open/close animation, starts at tile 512) |
| Region map BG palettes | banks 0-4 | + banks 5-6 Johto, 7-9 Hoenn |
| Region map windows | 5 | 6 (page label, `WIN_PAGE_LABEL`, 16x2 tiles at base block 0x164) |
| Fly icon / dungeon icon arrays | 25 / 25 | unchanged (the new pages build their own set) |
| Region-map section grids | Kanto + 3 Sevii | + `sRegionMapSections_Johto`, `sRegionMapSections_Hoenn` (22x15 x 2 layers each) |
| Dungeon "preview" screens | Kanto/Sevii | Johto dungeons have none yet (A does nothing on them) |

## Graphics sources
- Johto badges: `pokemonHnS/graphics/trainer_card/badges.png` -> `graphics/trainer_card/badges_johto.png` (unchanged copy, credited in `CREDITS_HNS.md`).
- Hoenn badges: `pokeemerald/graphics/trainer_card/badges.png` -> `graphics/trainer_card/badges_hoenn.png` (unchanged copy). Palettes: the same 16-colour palette is in all three sheets; each page loads the palette of its own PNG into BG palette 3.
- Rematch pips: three new 8x8 tiles drawn in C (no PNG).
- Johto Fly page: `pokemonHnS/graphics/pokenav/region_map/johtomap.{png,bin}` (Emerald-style 8bpp affine map) + HnS `region_map_layout_johto.h` section grid. Re-tiled to FR's 4bpp text-BG format by `tools_hns/ui/make_region_pages.py`: cut from 28 to 22 cells wide (6 plain columns dropped; Indigo Plateau, Route 26 and the east end of Route 27/28 stay), palette banks 5-6 (18 colours).
- Hoenn Fly page: `pokeemerald/graphics/pokenav/region_map/map.{png,bin}`, resampled 28 -> 22 cells with a mode filter (deleting columns tore the shading), 20 colours, palette banks 7-9.

## Acceptance (headless mGBA, harness `tools_hns/ui/harness/`, evidence in `docs/v3_ui_test/`)
All 9 stages pass (`docs/v3_ui_test/results.json`).

| Check | Result | Screenshot |
|---|---|---|
| Card with no tickets: Kanto only, label `KANTO` without L/R glyphs, 2 badges + 1 pip (Gen 1-2 tier flag) | ok | `1_card_kanto_noticket.png` |
| R with no ticket: no page change (the vanilla Help System answers) | ok | `2_card_noticket_after_R_vanilla_help.png` |
| Johto ticket + 2 Johto badge flags + tier flags (Falkner Gen 1-2, Bugsy Gen 1-3): R shows the JOHTO page with exactly 2 badges, 1 pip and 2 pips, label `JOHTO L R`; R again wraps to KANTO (2 pages) | ok | `5_..`, `6_card_johto.png`, `7_..` |
| Hoenn ticket: R,R reaches HOENN (1 badge, 2 pips); L goes back to JOHTO | ok | `8_card_hoenn.png`, `9_..` |
| Fly map with no ticket: Kanto page only, no label, L/R does nothing | ok | `3_..`, `4_..` |
| Entering New Bark and Violet: real name popups | ok | `10_popup_newbark_*.png`, `11_popup_violet_*.png` |
| Town Map opened in Violet: opens on the JOHTO page with the player icon, R goes to HOENN | ok | `12_..`, `13_..` |
| Fly from Pallet: Kanto page, R -> JOHTO page, cursor to Violet, A: lands at Violet's Pokemon Center (VioletCity (39,46)) | ok | `14_..` - `17_fly_arrived_violet.png` |
| Fly map opened in Violet opens on JOHTO with the player icon and the New Bark fly icon; R -> HOENN, R -> KANTO (wrap) | ok | `18_..` - `20_..` |

The Fly flags of the test run were set by the real first-visit hook (the test warped into New Bark and Violet), not by the harness.

## RAM / ROM
Same build recipe (`make clean && DEVKITARM=/opt/devkitpro/devkitARM make modern -j8`), `.elf` section sizes:

| | before (v3 e34b0138c) | after |
|---|---|---|
| `ewram` | 261,030 B (99.57% of 256 KiB) | 261,030 B, unchanged (no static buffer added) |
| `iwram` | 30,144 B | 30,144 B, unchanged |
| ROM end (highest section end) | 0x08BB171C = 12,261,148 B | 0x08BB5D7C = 12,279,164 B (+18,016 B: ext tiles/tilemaps/palettes ~11 KB, code ~4.4 KB, badge sheets ~0.5 KB, tables) |
| Heap (not in the .map) | | region map +2.4 KB while open (6 page layouts); trainer card +11 B |

## Problems / things to know
- The task said the Kanto badges are on the card's back; they are on the front (the strip under the stats). Pages are there.
- `FLAG_GOT_JOHTO_TICKET` / `FLAG_GOT_HOENN_TICKET` are PLACEHOLDERS at `FLAG_EXT_GENERAL(126/127)` guarded by `#ifndef`: `v3-region-link` has no commit with them yet. When it merges, its definitions win if they come before the `#ifndef` block (flags.h) - otherwise delete my two defines. If it picks different numbers, saves made before that are not affected (nothing sets the placeholders).
- Fly "visited" is not a flag: the 64-flag range is used up by 8 Hoenn badges + 48 tier flags (56), so first-visit Fly state is bit-packed in 3 vars (see layout). `setworldmapflag` scripts are not needed.
- Hoenn page is a placeholder: Emerald art, 54 named sections, 16 towns that stay "not visited" until `sHoennFlyDestinations` (region_map.c) is filled and `VAR_UI_HOENN_FLY` bits get set. Hoenn MAPSEC ids are the reserved 0-87 ones; the Hoenn port should assign them in `map.json` (`RegionMap_NoteVisit` already records the 16 towns).
- The Fly map previously gained the Town Map's Switch button once `FLAG_E4_REMATCH_CLEARED` was set (to reach the Crown Isles). That is replaced by L/R pages: Sevii pages now appear on the Fly map as soon as the Sevii map flags are set (only visited towns are selectable), which also lets Fly go Sevii <-> Kanto. The Crown Isles removal is another agent's job; their MAPSEC/Fly code in `region_map.c` is untouched.
- 1 free MAPSEC id remains (u8 limit). If the Johto Safari Zone needs its own name, it needs a spare id (free ones appear when the Crown Isles go).
- Johto dungeons have no A-button preview screens; the Johto Town-Map dungeon icons use the "not visited" look until the dungeon is entered (VAR_UI_JOHTO_DUNGEON bit).
- The Johto map is the HnS art without the far-west column (Safari Zone label) and without the east end of Routes 27/28; Route 26 and Indigo Plateau are kept at the right edge. Kanto sections inside HnS's grid (Pallet Town etc.) are not on the Johto page.
- Mechanism notes for the next agent: the page tilemaps (`graphics/region_map/{johto,hoenn}.bin`) reuse FR's frame (cols/rows outside the 22x15 map and the cancel button); regenerate everything with `tools_hns/ui/make_region_pages.py` then `tools_hns/ui/johto_mapsecs.py` (both idempotent).
