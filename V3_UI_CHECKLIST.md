# v3.0 UI acceptance checklist (branch v3-ui)

Scope: trainer card badge pages (Kanto / Johto / Hoenn, L/R, rematch-tier pips) and Fly to any region
(Fly map L/R pages KANTO, SEVII, JOHTO, HOENN; Johto MAPSECs, name popups and 10 Johto fly points; Hoenn placeholder page).
Never push; work only in this worktree. Flags: `FLAG_EXT_GENERAL(64..127)`, `VAR_EXT(64..95)` only.

1. [ ] Clean build: `make clean && DEVKITARM=/opt/devkitpro/devkitARM make modern -j8`.
2. [ ] Flag layout documented (flags.h + V3_UI_RESULTS.md): 8 Hoenn badge flags, per-leader rematch-tier flags (Kanto/Johto/Hoenn x Gen1-2/Gen1-3).
3. [ ] `FLAG_GOT_JOHTO_TICKET` / `FLAG_GOT_HOENN_TICKET` are defines (placeholder in a shared header, guarded with #ifndef).
4. [ ] Headless mGBA (harness copied from wt-jcore, edits for my own scratch dir):
   - [ ] 4a. Trainer card, no Johto ticket: only Kanto badges, L/R does nothing (screenshot).
   - [ ] 4b. Johto ticket + 2 Johto badge flags + 1 tier flag: L/R shows the JOHTO page with exactly 2 badges and the pips (screenshot); R again -> HOENN (empty) ; wraps.
   - [ ] 4c. Fly map (Kanto -> Johto page with L/R), Fly to Violet after its fly flag is set: arrive in Violet City (screenshot of the map and of the arrival).
   - [ ] 4d. Entering a Johto town shows its real name popup (screenshot).
   - [ ] 4e. Fly map with no tickets: single Kanto/Sevii behaviour unchanged (screenshot).
5. [ ] Johto maps have real MAPSECs (no MAPSEC_NONE left on the 217 Johto maps), outdoor/dungeon maps show name popups.
6. [ ] Johto fly flags set on first visit (10 towns), persisted in VAR_EXT(64) bits.
7. [ ] Hoenn page: Emerald art, placeholder sections and fly points, hidden until `FLAG_GOT_HOENN_TICKET`.
8. [ ] RAM: before/after `.map` EWRAM/IWRAM usage; ROM size delta. No static EWRAM growth.
9. [ ] Credits: HnS trainer card badges + region map in CREDITS_HNS.md; Emerald art noted.
10. [ ] Report: what was built, flag layout, graphics sources, screenshots, expansions (MAPSEC table, region map layouts), problems.
