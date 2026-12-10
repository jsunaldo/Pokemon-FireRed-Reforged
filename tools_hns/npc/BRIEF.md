# Ambient NPC port: brief for spec writers

Worktree: `/Users/jsun/Library/CloudStorage/Dropbox/Claude/FireRed Legacy/wt-npc` (branch v3-npc). Python 3.9. Do NOT run make, git commit, or edit
any file except `tools_hns/npc/specs/<Map>.json` (one file per map you own). Do not touch map.json / scripts.inc yourself: `apply.py` does that later.

## Goal
Johto's maps were ported from Heart & Soul (HnS) but its non-trainer NPC chatter was dropped. For each of YOUR maps, write a spec that restores the
characterful NPCs with FireRed-valid scripts and story-consistent text.

## Tools (run from tools_hns/npc/)
- `python3 dump.py MapName ...` prints each dropped candidate: sprite, x,y, tile (meta,collision,elevation), HnS movement, hide flag, and the HnS script
  with every reachable label and decoded text. Also lists the objects that already exist in the FR map. HnS x,y are valid on this layout (layouts are copied
  verbatim) - keep them unless the tile is blocked (collision != 0) or overlaps an existing object/warp.
- `python3 validate.py specs/MapName.json` must print 0 errors for every spec you write. It checks walkable tile + elevation, overlaps, label/symbol existence,
  the 16-object cap, 36-char lines, forbidden characters, Gen 4+ species, story-rule words.
- HnS source: `../../../pokemonHnS/data/` ; Crystal Legacy text: `~/Pokemon Legacy Sources/Pokemon_Crystal_Legacy/maps/*.asm` (use where HnS is odd).
- FR constants: `include/constants/{items,flags,vars,species,event_objects,event_object_movement}.h`. Examples of FR scripts: `data/maps/CeruleanCity_House4/scripts.inc`.

## Spec format (JSON)
```
{"map":"Route31",
 "objects":[{"gfx":"OBJ_EVENT_GFX_FAT_MAN","x":20,"y":18,"movement":"MOVEMENT_TYPE_FACE_DOWN","rx":0,"ry":0,"script":"Route31_EventScript_FatMan"}],
 "asm":"<assembly text appended to the map's scripts.inc: scripts then texts>",
 "gifts":[{"npc":"Route31_EventScript_FatMan","item":"ITEM_ORAN_BERRY","qty":1,"flag":"FLAG_JNPC_ROUTE31_FATMAN"}],
 "skips":[{"index":3,"script":"Route31_EventScript_X","why":"phone number"}]}
```
- Every candidate dumped for your map must appear either in `objects` (restored) or `skips` (with a short reason). Existing FR objects are untouched.
- gfx: use the "(FR: ...)" name from dump.py as `OBJ_EVENT_GFX_<name>`. movement must be a real `MOVEMENT_TYPE_*` from event_object_movement.h
  (HnS names mostly exist; rx/ry are the movement range). Optional: "elevation" (default = tile elevation), "local_id" (a `LOCALID_<MAP>_<WHO>`; only if your script needs it, avoid).
- asm: scripts use TAB indentation, `Label::` for scripts, `Label:` for text, text uses `.string "...\n"` lines ending `$`, `\p` = new page, `\l` = scroll line,
  max 36 characters per displayed line (validate enforces), 2 lines per page. Use `{PLAYER}` where HnS used it if needed. Keep POKéMON with the é like the rest of the game.
- Plain NPC: `Map_EventScript_X::\n\tmsgbox Map_Text_X, MSGBOX_NPC\n\tend` (MSGBOX_NPC does lock/faceplayer/release itself). Multi-step/branching: `lock`, `faceplayer`, ..., `release`, `end`.
- Names: script labels `<Map>_EventScript_<Who>`, texts `<Map>_Text_<Who>...` and they must be globally unique (validate checks undefined only; do not reuse a label that exists).
- Gifts: `checkitemspace ITEM, qty` (VAR_RESULT FALSE = no room), `giveitem ITEM, qty` (prints its own message), then `setflag FLAG_JNPC_<MAP>_<WHO>`, and gate at the top with
  `goto_if_set FLAG_JNPC_..., Label_Done`. Flag names MUST start with `FLAG_JNPC_` (apply.py allocates numbers 256..383). No new VARs. Gifts must be small
  (potions, berries, repels, balls, vitamins at most 1, TMs only if an FR TM exists and the move is Gen 1-3). Convert HnS Gen 4+ items to the closest FR item or drop the NPC.
- You may test existing FR/Johto flags (e.g. `FLAG_BADGE_JOHTO_ZEPHYR`, `FLAG_SYS_GAME_CLEAR`) if grep proves they exist. Never use HnS-only flags/vars (FLAG_ADVENTURE_STARTED, VAR_*_STATE...).
  Pick the END-STATE branch of HnS plot-gated NPCs that suits our story (below); if no branch fits, skip.

## Story rules (authoritative file: wt-npc/tools_hns/dialog/AUDIT.md, read it; plus ../../../REGIONS_PLAN.md)
- The player is the KANTO CHAMPION visiting Johto by ship (S.S. Aqua to Olivine). Not a new trainer: no "your first POKéMON", no tutorials aimed at beginners (rewrite the tone as
  townsfolk recognizing or not recognizing a strong trainer, or drop the line). No Mom, no New Bark home, no Pokégear/phone numbers/radio-card features.
- Team Rocket disbanded recently. Gold already saved Slowpoke Well. Silver is a thief rival. Elm gives no starter. The Day Care and the Bug-Catching Contest are closed.
- HMs are key items (Machete, Raft, Push Brace, Lantern, Pickaxe, Ascender, Flight Whistle, Whirl Paddle): no "teach CUT/FLASH/SURF/STRENGTH/FLY/WATERFALL", no HM-move text as if learnable.
- No day/night or weekday (no RTC): use the daytime branch if the text is just flavor; skip weekday/night/clock-gated NPCs (log "clock").
- Species Gen 1-3 only (swap or drop Gen 4+ mentions). No em-dashes (—, –) or ellipsis (…): use ", " or "..." ONLY IF three plain dots read naturally; prefer rewording.
- Do NOT restore: phone/Pokégear callers, radio program NPCs, Pokéathlon, Pokéwalker, Pokémon-gift or egg NPCs, apricorn/ball-maker, contest NPCs, mart clerks / nurses (shops and centers are done),
  following-mon-specific text, item balls, overworld-Pokémon objects, trainers, NPCs whose only point is a plot beat (Elm, starter, rival fights, Rocket takeover). Log each as a skip with a reason word (phone, radio, clock, plot, mon-gift, engine, gen4, excluded, none-fits).
- HARD EXCLUSIONS (never restore even if dumped): Kurt's house, Slowpoke Well, Lake of Rage, Mahogany shop/hideout, Radio Tower, Elm's Lab, Dragon's Den, Azalea Town's Gold spot (Gold himself),
  Tin Tower, Whirl Islands, Ilex Forest shrine (Celebi), Goldenrod Pokémon Center, Indigo Plateau, Mt. Silver summit, Route 34 Day-Care Man and Route34_DayCare, Bill's house,
  Goldenrod flower shop, Goldenrod Game Corner prize clerk, Mt. Mortar Karate King, anything Burned Tower / legendary beast (Raikou/Entei/Suicune) related.
- Engine features that exist in FR you may use: items, `special`s already used elsewhere in data/maps/*/scripts.inc (grep before using), `checkflag`. Move tutors only if the tutor script already exists in data/scripts/move_tutors.inc.
- Choose characterful NPCs first (distinct sprite/text, gifts, lore about Johto towns, tips for a veteran). Cap: existing + new objects <= 16 per map (validate enforces).
  Prefer 1-2 line NPCs with real flavor over many bland ones. Rewrite text in-world so it fits a champion visiting; light edits are fine; stay short.
- Gym-guide NPCs (GYM_GUY): in Johto gyms keep them if the advice is still sensible for a veteran; otherwise rewrite as "I'm rooting for you, Champion" style flavor.
- Do not invent real-world facts. This is fiction, but keep consistent with the maps (town names, landmarks).

## Finish
When all your maps have validated specs, report: per map `restored N / skipped M (reasons)`, gifts (map, item, flag), and anything you consider risky. Keep the report short.

## Post-port audit (2026-12-10, branch v3-npcfix)
Specs for GoldenrodCity, Mahoganytown, VioletCity, Gate_GoldenrodCity_Route35, CherrygroveCity_House1, Route32, CianwoodCity were edited
to remove state-presuming lines (see planning/ambient_npc_audit_2026-12-10.md); the spec asm and scripts.inc blocks match. Prefer NOT to rerun
`apply.py` on the whole tree: it also rewrites map.json formatting and flags.h. (It now keeps text after the END marker, which it used to
truncate when a block sat mid-file.) To change a line: edit the spec asm AND paste the same asm into the block in data/maps/<Map>/scripts.inc.
Rule: ambient lines must not presume story events; gate on VAR_ROCKET_ARC / FLAG_BADGE_JOHTO_* / FLAG_JOHTO_SUDOWOODO_GONE or use neutral text.
