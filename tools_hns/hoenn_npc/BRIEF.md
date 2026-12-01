# Hoenn townsfolk and signs: decision writers' brief

Worktree: `/Users/jsun/Library/CloudStorage/Dropbox/Claude/FireRed Legacy/wt-hnpc` (branch v3-hoenn-npcs). Python 3.9. Work ONLY on your own file
`tools_hns/hoenn_npc/decisions/chunkN.txt`. Do NOT run `hnpc_apply.py` without `--dry`, do NOT edit any other file, do NOT run make or git.

## What this is
Hoenn's townsfolk and signs were ported with a shared stub text. Emerald Legacy (EL) has the real scripts. For each stub (a "key" like
`Route104:Boy2` = map + script label after `_EventScript_`) you write ONE decision. A tool applies it later.

See your keys: `python3 tools_hns/hoenn_npc/hnpc_dump2.py -t tools_hns/hoenn_npc/chunks/keysN.txt` (prints each stub's EL script outline `S` and every
reachable text `T name: text`, `G` = global EL script not expanded). Full EL source: `/Users/jsun/Library/CloudStorage/Dropbox/Claude/FireRed Legacy/Pokemon_Emerald_Legacy/data/maps/<Map>/scripts.inc`
(renamed maps: FR "HoennX" = EL "X"). Read EL scripts when the outline is not enough.

## Decision file grammar (`decisions/chunkN.txt`)
```
== Map:ScriptLabelSuffix
T <src>                         one msgbox (NPC talks / sign reads)
G ITEM_X QTY | <intro> | <done> [| <noroom>]    one-time gift; flag allocated automatically; <done> = line after already given
S <reason> | <src>              skipped feature: neutral in-story line instead (logged). reasons: pokenav, blender, contest, secretbase, trend, slot, tutor, trade, egg, mirage, clock, decor, record, engine, plot
A <reason>                      raw assembly follows on tab-indented lines (rare: herb-shop pokemart etc.). Replace the stub script wholesale; define your own labels
                                named <Map>_EventScript_<Who>.. and <Map>_Text_<Who>.. ; keep every text line <= 36 chars; end with `end`.
```
`<src>` is either
- `@TextSuffix` = the EL text label named `..._Text_TextSuffix` (as printed by the dump), cleaned automatically (ellipsis char -> `...`, rewrapped if a line is over 36).
  Adjust with edits: `@TextSuffix ;; old => new ;; old2 => new2` (plain string replacements on the text; works on the `\n`-escaped raw text, so match inside a line).
- `=your text`: `|` starts a new page, `/` forces a line break, everything else is auto-wrapped at 36 chars. 2 to 3 short lines per page. No em-dash, no `…`.
Texts can use `{PLAYER}`. Never use `{STR_VAR_*}`, `{KUN}`, `{RIVAL}`, `{POKEBLOCK}` (not supported).
Multi-state EL scripts (flag/var branches): pick the END state that fits our story (post-Emerald) as a single `T`. Only `G` has two texts (before/after).
For flavour NPCs that mostly repeat a mechanic, write your own short in-world line with `=`.

Every key in your keys file needs exactly one entry, EXCEPT the exclusions below (omit them; list them in your report).

Check your work: `python3 tools_hns/hoenn_npc/hnpc_apply.py --dry tools_hns/hoenn_npc/decisions/chunkN.txt` must print 0 errors (it lints texts only; it cannot see `A` blocks, so
count characters there yourself, <= 36 per displayed line).

## Story rules
- The player is the KANTO CHAMPION and has cleared Johto; the game is after Emerald. They are not a beginner: no "new TRAINER", no tutorials aimed at novices (re-voice as locals who may recognise a strong trainer, or give a veteran's tip).
- Hoenn's CHAMPION is STEVEN (the player is the KANTO CHAMPION; EL lines that call the player Hoenn's champion must be rewritten).
- TEAM MAGMA and TEAM AQUA have disbanded (old members may be mentioned in the past tense). WALLACE leads the Sootopolis gym. Brendan, May, Wally, Birch exist.
- No Dive, no POKéNAV or MATCH CALL, no SECRET BASES, no TV/Easy Chat trendy phrases. CONTESTS are on hiatus; the BATTLE FRONTIER and BATTLE TENTS are closed; the S.S. TIDAL ferry runs.
- No starters given; no EGG gifts; no in-game trades; no Pokeblock/Berry Blender; no move tutors/Move Relearner/Move Deleter (these need EL specials FR lacks). Skip them with an `S` neutral line.
- HMs are key items: MACHETE (Cut), RAFT (Surf), PUSH BRACE (Strength), LANTERN (Flash), PICKAXE (Rock Smash), ASCENDER (Waterfall), FLIGHT WHISTLE (Fly). Never say "HM", "HIDDEN MACHINE", "teach CUT/SURF/FLASH..." Rewrite as using the key item. NPCs that gave an HM in EL: do NOT give anything (no `G`); the line becomes advice mentioning the key item.
- No fishing rod gifts either (the player already owns rods). No decorations, no Secret Base talk.
- Gen 1-3 species only. No em-dashes (— –) and no `…` char. FR text lines are 36 chars max.
- Time-of-day/daily scripts (dotimebasedevents, daily berry): there is no clock; convert to a ONE-TIME `G` gift if the item exists in FR (check `include/constants/items.h`), else `S clock`.
- Gifts: only real FR items (grep `include/constants/items.h`; TMs written `ITEM_TM_<MOVE>` are mapped to FR's `ITEM_TMnn_MOVE` automatically; only Gen 1-3 moves). Berries/held items that exist in FR are fine. Skip (`S`) gifts of items FR lacks (e.g. Coin Case stuff, Soot Sack, Cleanse Tag if absent) with a neutral line. No Mystic Ticket/Aurora style event items. Do not give anything for plot, trades or quest chains (Wingull errand, glass workshop, Wailmer pail...).
- Do NOT edit/decide (leave the key out of your file and list it): Birch's lab scene (LittlerootTown_ProfessorBirchsLab, Aide), Brendan/May/Wally/Steven/Maxie/Archie themselves (e.g. MeteorFalls_StevensCave:Steven), REED, Safari Zone gates, closed-area blockers, and the Route 117 Day Care (Route117_PokemonDayCare:*, Route117:NpcStub2 = DaycareMan).
- Littleroot: May's/Brendan's house 2F notebook ("ADVENTURE RULE" new-player text), GameCube, PC and wall-clock signs: fix to fit the story. The notebook becomes veteran-friendly flavour (e.g. a note that the lab's research continues); wall clock = neutral ("It's a wall clock. It keeps good time."); PC = neutral.
- Signs: keep the real EL sign text when it is a place/route/trainer-tip/building sign (adjust only story contradictions). Machines/slots/records/paintings you cannot run: neutral `S` line (paintings: "A painting hangs here." style variants with the EL frame colour are fine as `T`).
- Mauville Game Corner (24 stub signs + NPCs): coins/slots/prize exchange are not ported. Slot machines: `S slot | =The machine is switched off.|The GAME CORNER is quiet for now.` style (vary a little). NPCs there: friendly flavour that does not rely on coins (or `S slot`).
- Skip lines (`S`) must be short (1-3 lines), in-world, and not say "not implemented". Never leave the stub, never write a placeholder. Give distinct lines to distinct NPCs when you can.
- "Gym guide" NPCs: they know the player is the Kanto Champion (no "CHAMPION-bound").
- Keep towns peaceful: remove "TEAM AQUA/MAGMA is doing X now" content; turn it into a past-tense remark or replace the line.
- Write real, characterful text rather than the bland default whenever the EL text works; port EL text verbatim (via `@`) when it needs no change.

## Report (under 120 words)
Counts per command (T/G/S/A), the keys you excluded, each gift (key, item), and anything doubtful.
