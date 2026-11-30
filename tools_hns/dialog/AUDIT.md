# Johto dialogue and story-consistency audit (v3-dialog)

Scope: every `.string` in the 219 Johto map scripts (`data/maps/<map>/scripts.inc`, files added since v2.23),
plus `data/scripts/johto_babies.inc`. Story rules checked against: the player is the KANTO CHAMPION (knows
Oak, Bill, Lance, Giovanni, Blue; did the Sevii/Celio quest) arriving by S.S. Aqua with a full team; Team
Rocket disbanded recently; Elm and Birch give no starters; Gold already saved Slowpoke Well, Silver is a thief
rival; Bug-Catching Contest and the Day Care are closed; HM moves are key items.

Finding that shapes the audit: HnS's plain NPC chatter (New Bark residents, Elm's lab aides, Mom, Pokegear
callers, Violet/Azalea/Goldenrod townspeople, most house interiors) was NOT ported. Johto map scripts contain
only trainers, gyms, signs, shops/centers, and a handful of set pieces. That is why there are no lines about
Elm's starter speech, the rival stealing from Elm, Mom's Pokegear, or the radio card. Those scripts do not
exist yet; when someone writes them, apply the rules above.

Fix status: FIXED = edited in this branch. OTHER = lives in a map or script owned by a parallel agent, left alone.
OK = reviewed, left on purpose.

## Hits fixed (22)

| # | Map | Quote | Problem | Fix |
|---|---|---|---|---|
| 1 | NewBarkTown (mailbox sign) | "{PLAYER}'S HOUSE" | The player is not from New Bark | Sign now reads "GOLD'S HOUSE" (Johto's hero) |
| 2 | NewBarkTown_PlayersHouse_2F | "{PLAYER} played with the NES. ... It's time to go!" | Player is not leaving home for the first time | "An NES with a game still in it. GOLD must play this a lot." |
| 3 | BlackthornCity_Gym (Clair) | "Aren't you headed to the POKeMON LEAGUE? Don't you know where it is? From here, go to NEW BARK TOWN. Then SURF east." | Directions for a new trainer; the Champion knows the League | "Aren't you headed back to the LEAGUE? ... You're KANTO's CHAMPION, after all. That's exactly why I wanted to face you." |
| 4 | BlackthornCity_PokemonCenter | "make it forget an HM move" | HM moves are key items now | "forget an old move" |
| 5 | Route27 (Fisher) | "You've taken your first step into KANTO. Check your POKeGEAR MAP" | Player is from Kanto; no Pokegear | "You've just stepped back into KANTO. Funny, you look like you already know your way around." |
| 6 | Route34 (Brandon, Seen) | "I just got my POKeMON back from DAY-CARE." | Day Care is closed | "I used to leave my POKeMON at the DAY-CARE before it closed." |
| 7 | Route34 (Brandon, After) | "My POKeMON came back with new moves." | Day Care is closed | Added "Now the DAY-CARE is shut for good." |
| 8 | Route34 (Todd, After) | "Maybe I should take one to DAY-CARE" | Day Care is closed | "The DAY-CARE closed, so maybe I should just use some items..." |
| 9 | Route35 (Arnie, After) | "My VENONAT won me the Bug-Catching Contest at the NATIONAL PARK." | Contest is dropped | "...won the Bug-Catching Contest, back when the NATIONAL PARK still held it." |
| 10 | Route26 (Gaven, After) | "VICTORY ROAD is tough. Practically nobody goes there!" | Champion has been through it | Added "Then again, you look like you've already been through it." |
| 11 | OlivineCity_Lighthouse (Denis) | "My POKeMON learned how to use FLY in CIANWOOD." | FLY is a key item, no move teaching | "My bird POKeMON can carry me anywhere in the sky." |
| 12 | Route38 (Toby, After) | "train in CIANWOOD CITY to teach my POKeMON how to FLY" | No teaching HM moves | "...so my bird POKeMON can soar farther than ever." |
| 13 | SproutTower_3F (Neal) | "The ELDER's HM lights even pitch-black darkness." | HM gone (Flash is the Lantern) | "The ELDER's light shines even in pitch-black darkness." |
| 14 | Route39 (Jaime, After) | "I met UMBREON at night right here" | No day/night cycle | "I met an UMBREON right here on ROUTE 39." |
| 15 | IlexForest (Wayne, After) | "fell out of the tree when I used HEADBUTT" | Headbutt trees are not ported | "darted out of the trees here" |
| 16 | UnionCave_1F (Bill, After) | "On weekends, you can hear strange roars" | No weekday events | "Now and then ..." |
| 17 | UnionCave_1F (Larry, After) | "Every Friday, you can hear POKeMON roars" | No weekday events | "Once in a while ..." |
| 18 | UnionCave_B2F (Emma, After) | "Just once a week, a POKeMON comes to the water's edge." | No weekday events | "Once in a while ..." |
| 19 | OlivineCity_PortInside (Cooltrainer F) | "There are lots of POKeMON in KANTO. I wish I could go..." | S.S. Aqua now sails Vermilion to Olivine | "I hear the S.S.AQUA sails there again. I'd love to go someday!" |
| 20 | VioletCity_TrainerSchool (Twin) | "I'm not a GBA kid ... In this game, the EXP. SHARE is balanced ..." | HnS meta text about its own Exp. Share option, breaks the fourth wall, wrong for this game | Type-chart blackboard line ("FIRE beats GRASS ...") |
| 21 | AzaleaTown_Gym (Bugsy) | "the move CUT is actually a BUG-type move" | CUT is the Machete now, and it is NORMAL type | "the move FURY CUTTER is a BUG-type move that grows stronger every time it hits" |
| 22 | GoldenrodCity_FlowerShop (owner) | "Maybe if you manage to defeat gym leader WHITNEY, it might be okay." (badge gate) | Task: SQUIRTBOTTLE has no badge requirement | Gate and no-badge text removed; "You look like a capable trainer. Take this SQUIRTBOTTLE" |

Also done by request: Bill's house (new dialogue, no Eevee gift), Route 34 Day-Care Man (new NPC, Togepi egg, flag
FLAG_JOHTO_GOT_TOGEPI_EGG = FLAG_EXT_GENERAL(44)), Eevee as a 1% wild slot on Route 37, Togepi wild slot removed from
Ruins of Alph (slot restored to Unown Lv 4-6).

Total hits found by the audit: 22 fixed, 4 left for other agents (below), 7 left on purpose (below).

## Left for other agents (owner map, issue)

| Map | Line | Note |
|---|---|---|
| MahoganyTown_PokemonCenter | PokefanM: "What's this? TEAM ROCKET has come back? I saw some men in black at LAKE OF RAGE..." | Fits the Rocket arc only if it comes AFTER the player knows Rocket is gone; "come back" is right for a recent disbanding. Rocket-arc agent should confirm the flag gate. |
| LakeOfRage | CooltrainerF / SuperNerd red GYARADOS and "mass outbreak" lines | Part of the Lake of Rage arc; make sure Lance and Giovanni-in-disguise text treats both as known to the player. |
| MahoganyTown_Shop / MahoganyHideout_B1F..B3F | No NPC text ported yet | Hideout is sealed; the blocking NPC and Lance "it's handled" text belong to the Rocket arc agent. |
| NewBarkTown_Lab, AzaleaTown_KurtsHouse, SlowpokeWell_*, GoldenrodCity_RadioTower_*, TinTower_*, WhirlIslands_*, IndigoPlateau | No scripts yet | Elm gives no starter; Gold already saved Slowpoke Well; Rocket disbanded only recently. |

## Reviewed and left on purpose (OK)

- Route32 Liz "I'm on the phone": a trainer on a phone call, needs no Pokegear.
- Route35 Camper Ivan / Firebreather Walt (radio): the radio exists in Johto; no call-in needed.
- Route35 Officer Dirk "Danger lurks in the night!": flavor, not a rule.
- MtMortar_1F_North / 2F (Markus, Hugh): partners describe a SEADRA with WATERFALL and a SLOWPOKE with STRENGTH as battle moves; fine.
- Route31 Bug Catcher Wade tutorial ("catch one with six, it goes to your BOX"): still true.
- VioletCity_Gym Falkner "By using a TM ...": mild tutorial voice, harmless for a Champion.
- BlackthornCity_PokemonCenter Gentleman about INDIGO PLATEAU: neutral.

## Hoenn dialogue: things to fix when Hoenn is ported

The Hoenn maps currently in the tree (LittlerootTown, Route101) still carry stock Emerald tutorial NPC text ("If
you go outside and go in the grass, wild POKeMON will jump out!", "There's a POKeMON CENTER in OLDALE TOWN").
Everything below applies when the Emerald Legacy scripts come over.

1. **Birch and the starter framing.** Birch gives no starter. Cut the Route 101 rescue, the bag choice, and the
   "your first POKeMON" lines (Birch, Mom, Dad, Wally's capture lesson). Birch's lab text becomes the Emerald
   recap, then the Brendan/May tag battle (see REGIONS_PLAN: Brendan Treecko line, May Torchic line, Birch Mudkip line).
2. **May / Brendan as rivals.** Emerald makes them friendly rivals who start with the player. The player is a
   returning Champion who has already completed Emerald, so every "we started together" line becomes
   recap/catch-up. Their route meetings (Route 103, 110, Mauville bike shop, Lilycove) turn into one stationary
   fight each: Brendan at the Cave of Origin entrance, May at the Lilycove Contest Hall.
3. **Magma / Aqua active vs disbanded.** The game is set AFTER a normal Emerald playthrough. NPC lines that worry
   about Team Magma/Aqua ("they stole the meteorite", "Aqua is robbing the museum") must be past tense or removed.
   Maxie and Archie wait at the Mt. Pyre summit; the hideouts, Seafloor Cavern and plot-only dungeons are skipped
   with one blocking NPC and one in-world sentence each (REGIONS_PLAN: skipped areas).
4. **Steven.** Steven is the Champion of the Hoenn League (Emerald Legacy), not a Mossdeep recluse. The Sootopolis
   plan has him fly the player in on Skarmory after the 7th badge; every "meet Steven in Granite Cave / Mossdeep"
   delivery-quest line needs to point at that. Wallace leads the Sootopolis gym; Juan stands in as a trainer.
5. **Dive.** Not in v3 (Sootopolis is reached by Steven's Skarmory). Strip "Dive" teaching lines (Mr. Briney
   Dive-Man tip, Seafloor / Route 126 divers, Dive TM text) or point them at the key item the plan adds later.
6. **Contests closed.** Contests stay cut; the Lilycove Contest Hall remains only as May's spot. Every contest NPC
   (Pokemon Fan Club talk, Contest Hall receptionists, "enter the contest!" lines, Ribbon Lady, Pokeblock
   blender and Berry guru tied to contests) must explain the contests are closed, as the Johto Bug-Catching
   Contest NPCs do.
7. **Wally.** Emerald's Wally catching a Ralts with the player, the Petalburg gym hand-off and his Victory Road
   fight are tutorial beats. Wally waits at the end of Victory Road with Emerald Legacy's team; the Route 102
   capture lesson text goes. Teams at rematch level cap.
8. **HM wording.** All HM teach/need lines (Cut at Rustboro, Flash at Dewford, Surf at Petalburg, Strength at
   Mt. Pyre, Waterfall) use the key-item names: Machete, Lantern, Raft, Push Brace, Ascender, Pickaxe,
   Flight Whistle, Whirl Paddle. Rock Smash Pickaxe in Granite Cave, Dewford Flash Lantern.
9. **Day/night and weekday lines** (Shoal Cave tide, Lottery "daily", Trendy Phrase etc.): the shared rule with
   Johto: no clock-driven text.
10. **Dates and time.** "Three years ago" Magma/Aqua, "last week" Rocket or "just started my journey" lines need
    to be re-anchored to a Kanto Champion arriving after the Hoenn story.
