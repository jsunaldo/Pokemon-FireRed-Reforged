#include "global.h"
#include "event_data.h"
#include "constants/maps.h"
#include "constants/species.h"
#include "constants/flags.h"
#include "constants/vars.h"
#include "pokemon.h"

// v3.0 Hoenn legendaries (branch v3-hoenn-legends): the two Braille puzzles of Emerald that need code rather than script.
// Ported from Emerald Legacy's src/braille_puzzles.c; the field-move puzzles (Dig, Rock Smash, Flash) are plain scripts.

// Sealed Chamber back wall: Wailord first in the party, Relicanth last.
bool8 HLeg_CheckWailordRelicanth(void)
{
    u8 count = CalculatePlayerPartyCount();

    if (count < 2)
        return FALSE;
    if (GetMonData(&gPlayerParty[0], MON_DATA_SPECIES_OR_EGG, NULL) != SPECIES_WAILORD)
        return FALSE;
    return GetMonData(&gPlayerParty[count - 1], MON_DATA_SPECIES_OR_EGG, NULL) == SPECIES_RELICANTH;
}

// Island Cave (Regice): after reading the Braille wall the player must step on every tile of the cave's perimeter lap (and only those),
// then return to the wall. 36 tiles tracked in three vars as bit sets (16 + 16 + 4).
static const u8 sRegicePathCoords[][2] =
{
    {4, 21}, {5, 21}, {6, 21}, {7, 21}, {8, 21}, {9, 21}, {10, 21}, {11, 21}, {12, 21}, {12, 22}, {12, 23}, {13, 23},
    {13, 24}, {13, 25}, {13, 26}, {13, 27}, {12, 27}, {12, 28}, {4, 29}, {5, 29}, {6, 29}, {7, 29}, {8, 29}, {9, 29},
    {10, 29}, {11, 29}, {12, 29}, {4, 28}, {4, 27}, {3, 27}, {3, 26}, {3, 25}, {3, 24}, {3, 23}, {4, 23}, {4, 22},
};

// Returns 0 = nothing, 1 = lap completed (open the entrance), 2 = stepped off the path (puzzle failed).
// Called per step from TryStartStepCountScript (field_control_avatar.c) while VAR_HLEG_REGICE_ACTIVE is 1.
u16 HLeg_RegiceStep(void)
{
    u8 i;
    u8 x = gSaveBlock1Ptr->pos.x;
    u8 y = gSaveBlock1Ptr->pos.y;

    if (FlagGet(FLAG_HLEG_REGICE_DONE))
        return 0;
    for (i = 0; i < ARRAY_COUNT(sRegicePathCoords); i++)
    {
        if (x != sRegicePathCoords[i][0] || y != sRegicePathCoords[i][1])
            continue;
        if (i < 16)
            VarSet(VAR_HLEG_REGICE_STEPS_1, VarGet(VAR_HLEG_REGICE_STEPS_1) | (1 << i));
        else if (i < 32)
            VarSet(VAR_HLEG_REGICE_STEPS_2, VarGet(VAR_HLEG_REGICE_STEPS_2) | (1 << (i - 16)));
        else
            VarSet(VAR_HLEG_REGICE_STEPS_3, VarGet(VAR_HLEG_REGICE_STEPS_3) | (1 << (i - 32)));
        if (VarGet(VAR_HLEG_REGICE_STEPS_1) != 0xFFFF || VarGet(VAR_HLEG_REGICE_STEPS_2) != 0xFFFF || VarGet(VAR_HLEG_REGICE_STEPS_3) != 0xF)
            return 0;
        // a full lap: done once the player is back at the Braille wall
        return (x == 8 && y == 21) ? 1 : 0;
    }
    // not on the lap path: the wall mouth row y == 20 and the tiles right at the wall start are not part of the lap either
    return 2;
}
