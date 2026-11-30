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
| MAPSEC ids (`region_map_sections.json`) | 205 + NONE | 251 + NONE (203-3 unused SEVII_ISLE_22..24 removed, +49 Johto ids). The u8 limit is 252 (0xFD-0xFF are `METLOC_*`): 1 spare id, +8 when the Crown Isles go. |
| Hoenn MAPSEC ids | 0-87 reserved, no names | unchanged ids; names/positions for 54 of them in `region_map_hoenn.h` (separate table: the Kanto tables are indexed from `KANTO_MAPSEC_START`) |
| Region map layouts (`struct RegionMap.layouts`, heap) | 4+1 pages x 1200 B | 6+1 pages (+2400 B of heap, nothing static) |
| Region map tiles | 320 FR tiles | + 351 ext tiles at tile 320 (end tile 671 of 960 usable; 512-518 reserved for the Fly background) |
| Region map BG palettes | banks 0-4 | + banks 5-6 Johto, 7-9 Hoenn |
| Region map windows | 5 | 6 (page label, `WIN_PAGE_LABEL`, 16x2 tiles at base block 0x164) |
| Fly icon / dungeon icon arrays | 25 / 25 | unchanged (the new pages build their own set) |
| Region-map section grids | Kanto + 3 Sevii | + `sRegionMapSections_Johto`, `sRegionMapSections_Hoenn` (22x15 x 2 layers each) |
| Dungeon "preview" screens | Kanto/Sevii | Johto dungeons have none yet (A does nothing on them) |
