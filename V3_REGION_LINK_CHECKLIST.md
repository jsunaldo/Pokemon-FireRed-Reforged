# v3.0 region link acceptance checklist (branch v3-region-link)

Scope: Johto ticket from Celio, S.S. Aqua (Vermilion <-> Olivine), Hoenn ticket hook, Crown Isles removal, Leftovers price.
Ranges used: FLAG_EXT_GENERAL(128..191), VAR_EXT(96..127). Never push; work only in this worktree.

1. [ ] Clean build: `make clean && DEVKITARM=/opt/devkitpro/devkitARM make modern -j8`.
2. Headless mGBA checks (harness copied from wt-jcore/tools_hns/jcore/harness/ into tools_hns/link/harness/):
   - [ ] 2a. Celio gives the JOHTO TICKET after the Sapphire (flags set through the hook, then Celio's script triggered).
   - [ ] 2b. Vermilion -> Olivine plays the ferry scene (DoSeagallopFerryScene) and lands at the Olivine port.
   - [ ] 2c. The return trip Olivine -> Vermilion works (same ferry scene).
   - [ ] 2d. Without the ticket, the Vermilion sailor refuses.
   - [ ] 2e. The Crown Isles route no longer exists (no CROWN ISLES menu entry, no Crown maps in map_groups).
   - [ ] 2f. The Four Island mart has no Leftovers.
   - [ ] 2g. The Celadon chef shows the new Olivine cafe line after his Leftovers line.
   - [ ] 2h. EventScript_GiveHoennTicket gives the HOENN TICKET and sets the flag (hook for the later E4 round 2 work).
3. [ ] mGBA GDB port 2345 shared: wait for it to be free, kill only our own PID.
4. [ ] Grep proves no dangling references to removed maps (MAP_*, map names, layouts, scripts, wild tables, heal locations).
5. [ ] Report: what changed, the removed list, flags/items used, test evidence, problems.
