# Johto interior and dungeon maps (Heart & Soul) acceptance checklist

Branch `v3-johto-interiors`, worktree `wt-jint`. Written before building.

Scope: every Johto interior/dungeon map reachable from the 36 outdoor maps by warp, plus maps reached by a dropped outdoor
connection that are Johto (Mt Silver, Olivine port, Bellchime Trail, Ruins of Alph outside, Ilex Forest), expanded transitively.
Out of scope: Kanto, Battle Frontier, HnS dev/debug/hub maps, night/roof-night duplicates no warp reaches, Safari Zone (not in the brief; listed).

- [ ] 1. `make clean && DEVKITARM=/opt/devkitpro/devkitARM make modern -j8` builds clean.
- [ ] 2. Per-map pixel diff, HnS-semantics render vs FR-semantics render of converted files: 0 differing pixels or each difference explained. Contact sheets grouped by city / dungeon.
- [ ] 3. Warp graph check from data: every Johto warp resolves to a real ported map and a valid warp index; every pair reciprocal where HnS's own pair is; no Kanto placeholder remains; one-way HnS warps listed; out-of-Johto warps all point at ONE named stub, listed.
- [ ] 4. Headless mGBA (one emulator at a time): warp into every ported interior, no crash, screenshot each; walk 15 sample doors end to end outdoor<->interior (1 gym, 2 dungeon floors via ladder/stairs, 1 Pokemon Center, the Dept Store elevator area).
- [ ] 5. No vanilla FR map content changed (diff of vanilla paths is registrations only; name/ID clashes renamed, never overwritten).
- [ ] 6. Palettes 13-15 handled by the converter's relocate/merge; every merge reported with colour distance. Every tileset within 384 secondary tiles / 384 metatiles, palettes 0-12; over-limit ones pruned.
- [ ] 7. Events: plain msgbox NPCs and signs kept; trainers, plot, gym puzzles, item balls dropped and appended to hns_johto/dropped_scripts.json in the existing format; gym/dungeon mechanics listed for later.
- [ ] 8. CREDITS_HNS.md updated (HnS README wording only).
- [ ] 9. ROM size reported.
