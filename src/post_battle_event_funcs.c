#include "global.h"
#include "script_pokemon_util.h"
#include "event_data.h"
#include "credits.h"
#include "overworld.h"
#include "hall_of_fame.h"
#include "load_save.h"
#include "item.h"
#include "constants/heal_locations.h"
#include "constants/items.h"

bool8 EnterHallOfFame(void)
{
    bool8 ribbonState;
    bool8 *r7;
    int i;
    bool8 gaveAtLeastOneRibbon;
    HealPlayerParty();
    if (FlagGet(FLAG_SYS_GAME_CLEAR) == TRUE)
    {
        gHasHallOfFameRecords = TRUE;
    }
    else
    {
        gHasHallOfFameRecords = FALSE;
        FlagSet(FLAG_SYS_GAME_CLEAR);
    }
    if (GetGameStat(GAME_STAT_FIRST_HOF_PLAY_TIME) == 0)
    {
        SetGameStat(GAME_STAT_FIRST_HOF_PLAY_TIME, (gSaveBlock2Ptr->playTimeHours << 16) | (gSaveBlock2Ptr->playTimeMinutes << 8) | gSaveBlock2Ptr->playTimeSeconds);
    }
    SetContinueGameWarpStatus();
    SetContinueGameWarpToHealLocation(VarGet(VAR_HLEAGUE_STATE) == 6 ? HEAL_LOCATION_HOENN_EVER_GRANDE_LEAGUE : HEAL_LOCATION_PALLET_TOWN); // v3: the Hoenn League continues in the League lobby
    gaveAtLeastOneRibbon = FALSE;
    for (i = 0, r7 = &ribbonState; i < PARTY_SIZE; i++)
    {
        if (GetMonData(&gPlayerParty[i], MON_DATA_SANITY_HAS_SPECIES) && !GetMonData(&gPlayerParty[i], MON_DATA_SANITY_IS_EGG))
        {
            if (!GetMonData(&gPlayerParty[i], MON_DATA_CHAMPION_RIBBON))
            {
                *r7 = TRUE;
                SetMonData(&gPlayerParty[i], MON_DATA_CHAMPION_RIBBON, &ribbonState);
                gaveAtLeastOneRibbon = TRUE;
            }
        }
    }
    if (gaveAtLeastOneRibbon == TRUE)
    {
        IncrementGameStat(GAME_STAT_RECEIVED_RIBBONS);
        FlagSet(FLAG_SYS_RIBBON_GET);
    }
    // Reforged: every Hall of Fame entry hands over the AURORA TICKET if the
    // player doesn't have it yet (vanilla rev 0 only gave it by Mystery Gift).
    // (The MYSTIC TICKET used to come from Steven after the Crown League; the Crown League is gone in v3.
    // Navel Rock / Birth Island are retired in a later v3 job.)
    if (!FlagGet(FLAG_RECEIVED_AURORA_TICKET) && !CheckBagHasItem(ITEM_AURORA_TICKET, 1))
    {
        AddBagItem(ITEM_AURORA_TICKET, 1);
        FlagSet(FLAG_ENABLE_SHIP_BIRTH_ISLAND);
        FlagSet(FLAG_RECEIVED_AURORA_TICKET);
    }
    SetMainCallback2(CB2_DoHallOfFameScreen);
    return FALSE;
}

bool8 SetCB2WhiteOut(void)
{
    SetMainCallback2(CB2_WhiteOut);
    return FALSE;
}
