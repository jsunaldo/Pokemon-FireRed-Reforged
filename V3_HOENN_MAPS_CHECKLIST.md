# Hoenn outdoor maps (Emerald Legacy) acceptance checklist

Branch `v3-hoenn-maps`, worktree `wt-hmaps`. Scope: 50 maps = 16 towns/cities + Route 101-134 (surface only, no Underwater_*).
Written before building; ticked at the end of the job.

- [ ] 1. `make clean && DEVKITARM=/opt/devkitpro/devkitARM make modern -j10` builds clean; ROM size before/after reported.
- [ ] 2. Per-map pixel diff, Emerald-semantics render (Emerald's own files) vs FR-semantics render of the converted files, all 50 maps: 0 differing pixels (or every difference explained); at least 10 spot-checked.
- [ ] 3. Per-block behaviour / layer type / encounter bits of every map verified against the converted attribute files (0 mismatches); every remapped or lost behaviour logged.
- [ ] 4. Every secondary tileset within FR's 384 tile / 384 metatile limits and <= 6 palettes (pruned to used tiles; split where needed); no unconverted palette >12.
- [ ] 5. Connections: every Hoenn<->Hoenn connection reciprocal with offsets that line up; at least 10 walked in mGBA.
- [ ] 6. Headless mGBA smoke test: warp into each of the 50 maps, no crash, screenshot each.
- [ ] 7. No vanilla FR map content changed; only registrations (map_groups, layouts, wild table, event_scripts include, tileset headers, one flags.h include).
- [ ] 8. Flags: item balls and cut trees use FLAG_EXT_GENERAL 1024..1279 only; the one extra flag (1280) is the shared trainer-placeholder hide flag; no collisions with existing names.
- [ ] 9. EWRAM unchanged (no new buffers).
- [ ] 10. CREDITS_HOENN.md lists the Emerald Legacy assets now used.
- [ ] 11. Reports written: stub warps (real Emerald destinations), trainers, NPCs, item balls, hidden items (not ported), dropped scripts, unmapped sprites, mechanics gaps, behaviour remap.
