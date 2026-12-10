# Ambient NPC audit, 2026-12-10 (branch v3-npcfix)

Scope: all 69 maps with a `v3-npc ambient NPCs` block (every script and text, signs and one-liners included). Route39_Barn and
Route39_FarmHouse skipped (another agent). Johto timeline: the JOHTO TICKET comes from Celio after the Champion win and Network Machine,
so Johto is always post-Kanto-Champion; "KANTO's CHAMPION" lines are correct. Johto story state that exists: VAR_ROCKET_ARC
(0..6, 6 = Rocket disbanded), FLAG_BADGE_JOHTO_*, FLAG_JOHTO_SUDOWOODO_GONE (Route 36 tree fought).

## Changed lines (9 NPCs, 7 maps)
| Map | Label | Before | After | Reason |
|---|---|---|---|---|
| GoldenrodCity | CooltrainerF | "TEAM ROCKET really did disband" always | if VAR_ROCKET_ARC >= 6 (ROCKET_ARC_DISBANDED): same; else "GOLDENROD's RADIO TOWER has so many programs." | disband is said while the Rockets hold the Radio Tower |
| GoldenrodCity | Woman | "her crying gave me a headache" always | if FLAG_BADGE_JOHTO_PLAIN: same; else "WHITNEY is the GYM LEADER here. They say her MILTANK is a handful." | crying only follows the player's win |
| Mahoganytown | Gramps | "MAGIKARP have returned to LAKE OF RAGE" always | if VAR_ROCKET_ARC >= 3 (Mahogany hideout done): same; else "LAKE OF RAGE is up north of here. It's famous for its MAGIKARP." | hideout-cleared text before the hideout |
| VioletCity | Youngster | "I saw a wiggly tree up ahead!" always | tree still there (FLAG_JOHTO_SUDOWOODO_GONE unset): same; else "The wiggly tree up ahead is gone! I guess it was a POKéMON all along." | tree object disappears after the fight |
| Gate_GoldenrodCity_Route35 | Lady | "A strange tree is blocking the road on ROUTE 36" always | same while tree present; else "That strange tree on ROUTE 36 is gone. It was a POKéMON!" | same |
| Gate_GoldenrodCity_Route35 | Fisher | "150 in KANTO" | "151 in KANTO" | FRLG Kanto dex is 151 |
| CherrygroveCity_House1 | Baldingman | "Collecting BADGES all over JOHTO, are you?" | "Taking on JOHTO's GYMS, are you?" | presumed badges already collected (first town) |
| Route32 | BaldingMan | "Your experiences in VIOLET CITY should be useful" | "Your experience from your travels should be useful on this road." | presumed Violet already visited |
| CianwoodCity | Youngster | "With a FLY WHISTLE, you can get back to OLIVINE instantly." | "A FLY WHISTLE lets you zip back to any town you've already visited." | presumed owning it and a Olivine-only fly point |

Texts of the gated NPCs: the original text is kept as the "after" branch; the new "before" text is `<Text>_Pre`.

## Reviewed and OK (lines per map; flavor, tips, signs, gym talk, gifts that are self-contained)
AzaleaTown_House1 4 (Slowpoke back: matches Azalea's own "Rockets left the Well" text, brief premise) | BlackthornCity 2 (already RISING-gated) |
CherrygroveCity 5 | CherrygroveCity_House1 1 | House2 1 | House3 2 | CianwoodCity 8 (ChucksWife already STORM-gated; PICKAXE/boulders and
Safari sign exist) | CianwoodHouse1 1 | CianwoodHouse2 2 (WHIRL PADDLE exists) | CliffEdgeGate 1 (Johto Safari exists) | EcruteakCity 7 |
EcruteakCity_House1 2 | House2 1 | Theater 3 | Gate_AzaleaTown_IlexForest 2 | Gate_EcruteakCity_Route38 1 | Gate_EcruteakCity_Route42 1 |
Gate_GoldenrodCity_Route35 0 left | Gate_NationalPark 1 | Gate_Route29_Route46 2 | Gate_Route31_VioletCity 2 | Gate_RuinsOfAlph_Route32 1 |
Gate_RuinsOfAlph_Route36 2 | GoldenrodCity 14 of 16 (Name Rater, Game Corner ICE BEAM tutor, Radio Tower, Underground, Bike Shop all exist) |
GoldenrodCity_BikeShop 1 | DepartmentStoreBasement 3 | DS 1F 3 | 2F 2 | 3F 2 | 4F 2 | 5F 1 | 6F 1 | 7F 4 | GameCorner 8 | House2 2 | House3 2 |
UndergroundEntrance 2 | Mahoganytown 4 (shop exists) | NationalPark_Normal 2 (heal script is real) | NewBarkTown 3 | NewBarkTown_House1 2 | House2 2 |
OlivineCity 2 | Cafe 2 | Gym 2 | House2 2 | House3 4 (Shell Bell) | Lighthouse 2 | PortOutside 2 | Route26_House1 2 | Route27_House 3 (TM37) |
Route28_House 3 | Route29 5 | Route30 4 | Route30_House 3 | Route30_MrPokemonsHouse 6 (RED SCALE is obtainable at Lake of Rage) | Route31 5 |
Route32 8 (TM05 Roar gift OK) | Route33 1 | Route39 4 | Route40 2 (Trainer Hill exists) | RuinsOfAlph_Outside 6 | VioletCity 4 |
VioletCity_House1 1 | House2 2 | TrainerSchool 2.

Considered and left: Azalea "SLOWPOKE are back" and Goldenrod "new RADIO TOWER" (consistent with the story premise), Blackthorn
"never lost except to LANCE" (already badge-gated), Route 39 "giant PIDGEY shadow" (vague flavor).

## Generator
Specs for the 7 maps were edited in `tools_hns/npc/specs/` and the same asm pasted into the scripts.inc blocks, so a rerun matches. A rerun
is still discouraged: `apply.py` also reformats map.json and flags.h; it used to delete everything after the block when a block sits
mid-file (fixed: tail is kept). Noted in `tools_hns/npc/BRIEF.md`.

## Checks
Clean `make clean; make modern` OK; FrlTest symbols 0; check_ext_ids OK; check_key_pocket OK (68/80); check_map_edges 0 hits.
No in-game test (the new branches use the same VAR_ROCKET_ARC / badge / Sudowoodo flags already read by other scripts).
