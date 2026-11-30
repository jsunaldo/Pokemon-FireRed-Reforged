# Hoenn outdoor maps (Emerald Legacy) acceptance checklist

Branch `v3-hoenn-maps`, worktree `wt-hmaps`. Scope: 50 maps = 16 towns/cities + Route 101-134 (surface only, no Underwater_*).
Written before building; ticked at the end of the job.

- [x] 1. `make clean && DEVKITARM=/opt/devkitpro/devkitARM make modern -j10` builds clean; ROM size before/after reported.
- [x] 2. Per-map pixel diff, Emerald-semantics render (Emerald's own files) vs FR-semantics render of the converted files, all 50 maps: 0 differing pixels (or every difference explained); at least 10 spot-checked.
- [x] 3. Per-block behaviour / layer type / encounter bits of every map verified against the converted attribute files (0 mismatches); every remapped or lost behaviour logged.
- [x] 4. Every secondary tileset within FR's 384 tile / 384 metatile limits and <= 6 palettes (pruned to used tiles; split where needed); no unconverted palette >12.
- [x] 5. Connections: every Hoenn<->Hoenn connection reciprocal with offsets that line up; at least 10 walked in mGBA.
- [x] 6. Headless mGBA smoke test: warp into each of the 50 maps, no crash, screenshot each.
- [x] 7. No vanilla FR map content changed; only registrations (map_groups, layouts, wild table, event_scripts include, tileset headers, one flags.h include).
- [x] 8. Flags: item balls and cut trees use FLAG_EXT_GENERAL 1024..1279 only; the one extra flag (1280) is the shared trainer-placeholder hide flag; no collisions with existing names.
- [x] 9. EWRAM unchanged (no new buffers).
- [x] 10. CREDITS_HOENN.md lists the Emerald Legacy assets now used.
- [x] 11. Reports written: stub warps (real Emerald destinations), trainers, NPCs, item balls, hidden items (not ported), dropped scripts, unmapped sprites, mechanics gaps, behaviour remap.

## Evidence (2026-11-30)
- 1: clean `make clean && make modern -j10`, no errors; ROM used 12,344,972 -> 12,744,772 bytes (+399,800, +390 KiB) of the 16 MiB image (linker region 32 MiB); free to 16 MiB 4,432,244 -> 4,032,444.
- 2/3: `docs/hoenn_maps/render_check.json` (50/50 maps 0 px), `behavior_remap.md` (0 block mismatches); 11 FR renders in `render_samples/`.
- 4: `tileset_report.json`: 1 primary + 15 secondaries; max 6 palettes, no merge needed; Mauville and Slateport split in two.
- 5: `checks_conn.json` (112 connections, 0 bad); `walk_results.json` 16/16 walked in mGBA.
- 6: `smoke_results.json` 50/50 + 50 screenshots in `smoke_shots/`; `grass_results.json` Route102/119 wild battles from Emerald Legacy's tables.
- 7: vs merge-base only registrations changed (layouts.json, map_groups.json, wild_encounters.json, hoenn_*.h tileset includes, hoenn_map_scripts.inc, one flags.h include) plus region_map.c (Hoenn Fly table, 16 towns).
- 9: no C data added except a 16x4-byte ROM Fly table.
