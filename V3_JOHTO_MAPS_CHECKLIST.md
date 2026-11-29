# Johto outdoor maps (Heart & Soul) acceptance checklist

Branch `v3-johto-maps`, worktree `wt-jmaps`. Scope: 36 maps = 10 towns + Route 26-48 + Route 26 North + Lake of Rage (+ low-tide variant).
Written before building.

- [ ] 1. `make clean && DEVKITARM=/opt/devkitpro/devkitARM make modern -j8` builds clean.
- [ ] 2. Per map pixel diff, HnS-semantics render vs FR-semantics render of the converted files: 0 differing pixels or every difference explained. One contact sheet per area.
- [ ] 3. Connections: every Johto<->Johto connection reciprocal with offsets that line up (from data); 5 sample connections walked in mGBA.
- [ ] 4. Headless mGBA smoke test, one emulator at a time: warp into each of the 36 maps, no crash, one screenshot each.
- [ ] 5. No vanilla FR map content changed; only registrations (map_groups, layouts, wild table, event_scripts include, tileset headers).
- [ ] 6. ROM size and new tileset count reported.
- [ ] 7. CREDITS_HNS.md lists every additional HnS asset now used (HnS README wording only).
- [ ] 8. Palette indexes above 12 are relocated or flagged, never silently corrupted.
- [ ] 9. Sprite map, dropped-script JSON, warp JSON (real HnS destinations) written; unmapped behaviours and sprites listed.
