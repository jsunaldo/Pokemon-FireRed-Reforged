# Hoenn dialogue and story-consistency audit (v3-hoenn-dialog)

Scope: every `.string` in the 277 Hoenn map scripts (`data/maps/<map>/scripts.inc`) plus `data/maps/hoenn_common_scripts.inc`
(1,797 labelled texts, about 400 of them NPC, sign and shop lines; the rest are trainer lines). Rules: AUDIT.md section
"Hoenn dialogue" plus the story brief (Kanto Champion arriving by S.S. Tidal; post-Emerald Hoenn; Magma/Aqua disbanded;
Wallace leads Sootopolis, Juan is a gym trainer, Steven is Champion; no starters, contests on hiatus, no Dive, HMs are
key items: Machete, Raft, Push Brace, Lantern, Pickaxe, Ascender, Flight Whistle).

Finding that shapes the audit: 263 Hoenn NPCs and 208 signs (all of the `NpcStub` / `SignStub` objects) still said
"HOENN placeholder. This person is not scripted yet." Those two shared texts now carry neutral, story-safe lines
(also fixed in `tools_hns/hoenn_batch.py` so a regen keeps them). Per-NPC chatter for them is still unwritten.

Status: FIXED = edited in this branch. OTHER = owned by another agent, left alone. OK = reviewed, left on purpose.
All fixes keep each box within 36 columns, with no em-dashes or ellipsis characters.

## Hits fixed (76 texts)

| # | Map / label | Quote | Problem | Fix |
|---|---|---|---|---|
| 1-7 | MtPyre_Summit: Grunt1 and Grunt2 Intro/Defeat/PostBattle, AquaGruntOnGuard | "TEAM MAGMA and TEAM AQUA both want this place"; "TEAM MAGMA won't give up!" | Active Magma/Aqua plot | Ex-members: Grunt1 is a lingering ex-Magma guard, Grunt2 a remorseful ex-Aqua ("I helped wake KYOGRE, and I'm not proud"), the guard NPC an ex-Aqua watcher. Trainer data unchanged |
| 8-17 | MossdeepCity_SpaceCenter_1F Grunt1-4, 2F Courtney | "we've come to access your satellites!"; "meddle in TEAM MAGMA's affairs?" | Active Magma plot | Ex-Magma staff and security who now protect the center; Courtney "MAXIE disbanded us, so I landed here" |
| 18-28 | Route119_WeatherInstitute_1F/2F Grunt1-5, Shelly | "We of TEAM AQUA definitely need it!"; "TEAM MAGMA blunder about" | Active Aqua plot | Ex-Aqua, now honest work or regretful; Shelly "TEAM AQUA is finished" |
| 29 | Route102 Allen intro | "Did you just become a TRAINER? We're both beginners!" | Player is the Kanto Champion | "The KANTO CHAMPION on ROUTE 102? I'm just a beginner." |
| 30 | Route103 Pete post | "I'd want to SURF on it" | Surf | "cross the water with it" |
| 31 | Route110 Trick House Sally | "CUT we just learned!" | HM move | "MACHETE we just got" |
| 32-33 | Route119 Chris intro/post | "caught while SURFING", "Go for a SURF" | Surf | RAFT wording |
| 34 | Route120 Colin post | "The move FLY is convenient" | HM move | FLIGHT WHISTLE |
| 35-37 | Route121 Vanessa post, Marcel intro/post | "I'm going to a CONTEST in LILYCOVE", "entering them in CONTESTS" | Contests open | "when CONTESTS start up again / return" |
| 38 | Route124 Spencer post | "refer to the POKeNAV's MAP" | No Pokenav | TOWN MAP |
| 39 | Route124 Chad post | "there's a DIVE spot around here" | No Dive | "something old and strange sleeps deep around here" |
| 40-41 | Route128 Wayne intro/post | "POKeMON that knows WATERFALL ... I don't have the SOOTOPOLIS GYM BADGE" | HM move | ASCENDER |
| 42 | Route134 Kelvin post | "how are we supposed to SURF" | Surf | RAFT |
| 43 | FortreeCity_DecorationShop | "when I decorate my SECRET BASE" | Secret Bases | Dolls just get dirty |
| 44 | DewfordTown_PokemonCenter_1F | "move learned from a HIDDEN MACHINE (HM)" | HMs are key items | LANTERN and RAFT still work when fainted |
| 45 | LilycoveCity (Contest Hall man) | "well-raised POKeMON will come from all over" (CONTESTS open) | Contests open | "CONTESTS are on hiatus for now" |
| 46-49 | LilycoveCity_ContestLobby (4 NPCs) | "Master Rank CONTESTS, here I come", "Today, victory is mine!" | Contests open | Hiatus wording |
| 50 | LilycoveCity_DepartmentStore_1F | "reward for winning a CONTEST" | Contests | "its CONTEST wins" (past) |
| 51 | MossdeepCity | "the GYM there ... he was mentored by JUAN" | Ambiguous leader | "I hear WALLACE was mentored by a trainer named JUAN" |
| 52-53 | OldaleTown_House1 / House2 | "when you get more POKeMON", "you'll be able to go farther away from here" | Tutorial voice for a new trainer | Neutral tips |
| 54 | PetalburgCity | "Are you maybe... A rookie TRAINER?" | Player is the Champion | "Are you a TRAINER?" |
| 55 | Route110 sign | "TEAM AQUA was here! ... TEAM MAGMA rules!" | Active teams | Old scrubbed graffiti, "Both are long gone" |
| 56 | PacifidlogTown | "If you decide to SURF" | Surf | RAFT |
| 57-58 | RustboroCity CuttersHouse; PokemonCenter_1F | "POKeMON use CUT"; "gave me an HM ... teach my POKeMON CUT" | HM teach | MACHETE |
| 59 | Route118 | "a POKeMON that knows SURF" | Surf | RAFT |
| 60-61 | Route119 | "an HM move called FLY"; "make a SECRET BASE" | HM; Secret Bases | FLIGHT WHISTLE; plain grass line |
| 62 | FortreeCity_PokemonCenter_1F | "you have a POKeNAV ... MATCH CALL" | No Pokenav / Match Call | TRAINER CARD, DEVON gear |
| 63 | Route113 tip | "get more phone calls" | Match Call | "find rare POKeMON and items" |
| 64-68 | SlateportCity x2, Verdanturf x3 | "a BATTLE TENT was built", "must be going to the BATTLE TENT" | Tent is shut (hoenn_closed.inc: closed for renovation) | All say closed for renovation |
| 69 | SlateportCity_OceanicMuseum_2F | "ship under construction at STERN'S" | S.S. Tidal sails | "ferry built at STERN'S SHIPYARD" |
| 70 | RustboroCity_DevonCorp_1F | "POKeNAV systems" | No Pokenav | "other gear" |
| 71-72 | Hoenn_Text_NpcStub / SignStub (263 NPCs, 208 signs) | "HOENN placeholder. This person is not scripted yet." | Placeholder in shipped text | Neutral peaceful-Hoenn line / "nothing of interest here" |

Counts: 76 texts across 37 map/scripts files.

## Left for other agents (not edited)

| Owner area | Line | Note |
|---|---|---|
| Gym leaders: DewfordTown_Gym, RustboroCity_Gym, LavaridgeTown_Gym_1F, FortreeCity_Gym, MauvilleCity_Gym, MossdeepCity_Gym, PetalburgCity_Gym, SootopolisCity_Gym_1F | Badge speeches: "use the HM move FLASH / CUT / STRENGTH / FLY / SURF / WATERFALL outside of battle", Mauville "ROCK SMASH", Mossdeep "HM move DIVE" | Rewrite with Lantern, Machete, Push Brace, Flight Whistle, Raft, Ascender, Pickaxe. The Dive line must go (no Dive in v3). Gym Guides say "CHAMPION-bound" to a player who is already Champion |
| PetalburgCity_Gym (Norman) | NormanIntro is already Champion-aware. The Wally hand-off and "Dad" family beats were not seen | Confirm Wally is not a beginner there |
| Birch lab, Littleroot, PlayersHouse_2F | "ADVENTURE RULE NO. 1" notebook, "GameCube" and "BIRCH spends days in lab" | Excluded; fine, but the notebook reads as new-player text |
| Route121_SafariZoneEntrance (Reed) | Already Champion-aware | OK |
| Route117_PokemonDayCare | Sign, "I left my POKeMON at the DAY CARE" NPC | Johto's Day Care is closed; decide whether Hoenn's is too, then adjust sign and NPC |
| Record Corner, Mauville Colosseum, Trainer Fan Club lines | Mention features that may not exist | Decide which Hoenn side features ship |
| Contest Hall interior (LilycoveCity_ContestLobby) | Now says hiatus; May is the only active NPC | OK once the closed-door blockers are final |

## Reviewed and left on purpose (OK)

- Mt. Pyre 1F/2F mourners, Meteor Falls John/Jay, Mt. Pyre Dez/Luke: unaffected flavor.
- Fortree "gigantic POKeMON in the sky" and Pacifidlog "sky POKeMON": reads as Rayquaza, fits.
- Fortree House 3 "he might even be stronger than the GYM LEADER": about Steven, harmless.
- Petalburg House 2 Norman lines, Rustboro school and flat NPCs, Safari Zone NPCs: no story conflict.
- Victory Road trainers ("aiming to become CHAMPION"), Route 129 Clarence: generic.
- Sootopolis gym trainers (Wallace leader, Juan teacher): consistent with the brief.
- Meteor Falls Nicolas "the CHAMPION even visits": fits Steven.
