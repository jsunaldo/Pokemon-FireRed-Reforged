#ifndef GUARD_CONSTANTS_LEGENDS_H
#define GUARD_CONSTANTS_LEGENDS_H

#include "constants/flags.h"

// v3.0 Johto legendaries (Ho-Oh, Lugia, Celebi's GS BALL event) unlock after Elite Four round 2.
// This is the ONLY gate the legendary events use, so it can be repointed in one line.
#define FLAG_LEGENDS_JOHTO_LEAGUE_CLEARED FLAG_E4_ROUND2_CLEARED  // GS Ball, Rainbow/Silver Wing: after E4 round 2 (Lance)

#define LEGENDS_HOOH_LEVEL   60  // Crystal Legacy
#define LEGENDS_LUGIA_LEVEL  60  // Crystal Legacy
#define LEGENDS_CELEBI_LEVEL 40  // Heart & Soul
#define BEAST_STORY_LEVEL    60  // Suicune, Raikou, Entei: Crystal Legacy (InitRoamMons / Tin Tower Suicune) and Heart & Soul both use 40

// v3.0 Deoxys space trip (Mossdeep Space Center -> SpaceAsteroid). The launch unlocks after the Hoenn League.
// FLAG_HOENN_LEAGUE_CLEARED is being added on branch v3-hoenn-trainers; until it lands on v3 this single
// gate stands in for it. Every Deoxys-trip check uses ONLY this macro.
#define FLAG_DEOXYS_GATE FLAG_HOENN_LEAGUE_CLEARED  // Space Center launch after the Hoenn League

// Hoenn legendaries sit on the post-League ladder (caps: Hoenn 81-88, League 93/95, then 100).
#define LEGENDS_DEOXYS_LEVEL 80

#endif // GUARD_CONSTANTS_LEGENDS_H
