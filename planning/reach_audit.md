# Reachability audit (v3-alphout)

## A. Ruins of Alph (outside)

The HnS layout (identical to the HnS map.bin) is split into three walking regions: the centre (both gates, Kabuto, Research Center, Inner Chamber stairs),
the west half (Ho-Oh hut + west Union Cave door) and the south (Omanyte hut, south Union Cave door, Aerodactyl hut).  The regions are joined only by
Union Cave and by Surf over the south pond.  The Crystal map (pokecrystal `RuinsOfAlphOutside`, collision read from `johto_collision.asm`, flooded with walk +
hop ledges + Surf) gives: Kabuto, Ho-Oh, Omanyte, Inner Chamber, Research Center and both Union Cave doors on foot from the Route 32 / 36 gates; **Aerodactyl needs Surf**
(the pond at the south-east); Ho-Oh does not need Surf.

| Door (outside coords -> chamber warp) | Crystal | Ours before (from the gates) | Ours after |
|---|---|---|---|
| (28,11) Kabuto chamber | foot | foot | foot |
| (5,23) Ho-Oh chamber | foot | only via Union Cave west door | foot (new gap, row 26) |
| (7,40) Omanyte chamber | foot | only via Union Cave south door | foot (new path x=4) |
| (34,42) Aerodactyl chamber | Surf | Surf (south pond) | Surf only (v3-alph2, step A below) |
| (21,21) Inner Chamber stairs | foot | foot | foot |
| (36,16) Research Center | foot | foot | foot |
| (13,25) Union Cave west door | foot | not reachable from the gates | foot |
| (14,36) Union Cave south door | foot | not reachable on foot at all (a terrace sealed by one-way ledges; only hop down from the door) | foot (ramp) |
| (38,27) / (20,6) gates | foot | foot | foot |

Edits (existing metatiles only, `tools_hns/alph_outside_fix.py`, idempotent):
* W: row 26, x 14..18 opened to sand through the rock neck (face / top-edge pieces re-capped).
* S: the sealed elevation-4 rock patch (3..5,35..38) becomes a 1-wide sand path x=4 from the grass down to the Omanyte hut's front yard, side walls re-edged.
* T: (14,39),(15,39) gap in the terrace ledge line so the south Union Cave door can be walked to.

* A (v3-alph2): Aerodactyl is Surf-only again.  The raised Omanyte yard / terrace hopped down the x=22 ledge column onto the pond's south shore and the bottom corridor.
  x=22 y 38..41 is now a no-hop lip (new metatile 826 in the Alph secondary tileset = the east-hop lip 150 with behavior 0, same art) and the lip continues down x=22
  through the corridor (y 43..44, y 45 = the walkable tree-skirt tile with the collision bit).  The west half of the corridor stays reachable by hopping
  (row 42 ledges, (9,43), (8,44)); everything east of x=22 (south shore, Aerodactyl hut) needs Surf from the pond's north shore.  `check_reach.py` needs no ignore entry:
  the Aerodactyl door is still reached (by Surf).  Foot check: Kabuto, Ho-Oh, Omanyte, Inner Chamber, Research Center and both Union Cave doors from the gates; Aerodactyl: no foot path.

## B. `tools_hns/check_reach.py` (exit 1 on REAL, ignore file `tools_hns/reach_ignore.json`)

Per map (539 Johto + Hoenn maps): flood from the arrival of every other warp that something targets, every connection edge and every scripted arrival
(`reach/virtual_warps.json`), with `reach/region_reach.World.try_move` (walk, one-way ledges, ice, Surf, Ascender, Cut / Smash / whirlpool / Strength objects passable,
engine elevation rule; Hoenn: strict FRLG warp-tile rule + gym puzzle states).  Classes:

* REAL: a warp that nothing arrives at and no other entry can walk to.  Result: 1 (`Gate_NationalPark` warp 4, the cut Bug Contest door; ignored with that reason).
* MAYBE (listed with `-v`, not failing): `cave-only` (an outdoor-map warp reachable only from the arrival of a cave / dungeon warp: this is the class the old Alph layout fell into;
  Route 47, Bellchime Trail, Mt Silver outdoors, Sky Pillar outside, Ever Grande Victory Road door remain and are plausible by design), `arrival pocket` (a walled-off pocket whose only
  access is its own warp: Tin Tower panels, Whirl Islands, Dark Cave halves, Victory Road / Granite Cave / Meteor Falls ledge pockets, gym warp pads, Lavaridge's vanilla duplicate Pokemon Center
  door (9,2), Regi / Trick House / Sky Pillar puzzles), and `reached only from an arrival nothing targets`.
* Sanity: against the original Alph layout the tool reports Alph warps 2, 3, 7, 8 as MAYBE; after the fix none.

Emulator (mGBA): every door except Aerodactyl walked to and entered from the Gate 32 side; v3-alph2: Aerodactyl entered only after Surfing the south pond.

Not owned by this branch and not touched: `RuinsOfAlph_PuzzleAndRewardChambers`, `Route28` (no REAL on either).

## C. Sudowoodo

See `planning/stand_in_objects.md`.
