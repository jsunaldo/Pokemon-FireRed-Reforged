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

#endif // GUARD_CONSTANTS_LEGENDS_H
