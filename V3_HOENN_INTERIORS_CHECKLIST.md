# Hoenn interiors and caves (Emerald Legacy) acceptance checklist

Branch `v3-hoenn-interiors`, worktree `wt-hint`. Scope: every interior, cave and dungeon map reachable by warp from the 50 Hoenn outdoor maps
(plus Mt. Pyre exterior/summit, Mt. Chimney, Safari Zone areas), transitively. 226 maps + the `HoennOutOfRegionStub`.
Written before building; ticked at the end of the job. Generator: `tools_hns/hoenn_interiors.py` (re-runnable).

- [ ] 1. `make clean && DEVKITARM=/opt/devkitpro/devkitARM make modern -j10` builds clean; ROM size before/after reported; EWRAM unchanged.
- [ ] 2. Per-map pixel diff, Emerald-semantics render vs FR-semantics render of the converted files, all 226 maps: 0 differing pixels.
- [ ] 3. Per-block behaviour / layer type / encounter bits verified against the converted attribute files (0 mismatches); lossy behaviours listed.
- [ ] 4. Every secondary tileset within FR's 384 tile / 384 metatile limits and <= 6 palettes (pruned; split where needed).
- [ ] 5. Warp graph: every warp resolves to a real map and a valid warp index; every Emerald-reciprocal pair still reciprocal; every out-of-scope door
       goes to the ONE stub map; each choice logged.
- [ ] 6. Headless mGBA: warp into every map (227 incl. stub), no crash, game ticks, screenshot each.
- [ ] 7. 20 door/cave warp pairs walked in both directions (15 town doors + 5 cave floors).
- [ ] 8. No vanilla FR map content changed; only registrations (layouts.json, map_groups.json, wild_encounters.json, event_scripts.s, tileset
       graphics/metatiles/headers includes, flags.h include) plus the 50 Hoenn outdoor maps' warps / connections / hidden items.
- [ ] 9. Flags: only FLAG_EXT_GENERAL 1300..1599 (new); no collision with existing names or numbers.
- [ ] 10. Map groups <= 127 maps each; no new EWRAM; MAPSEC ids all < 256 (every interior reuses an existing Hoenn MAPSEC).
- [ ] 11. CREDITS_HOENN.md updated.
- [ ] 12. Reports written: scope + out-of-scope, stub warps, trainers, NPCs, item balls, hidden items, dropped scripts, sprites, mechanics gaps.

## Evidence (2026-11-30)
EVIDENCE_PLACEHOLDER
