#include "global.h"
#include "field_tools.h"
#include "event_data.h"
#include "item.h"
#include "pokemon.h"
#include "constants/flags.h"
#include "constants/items.h"
#include "constants/moves.h"

// Indexed by FIELD_MOVE_FLASH .. FIELD_MOVE_WATERFALL.
static const u16 sFieldToolMoves[NUM_FIELD_TOOLS] =
{
    MOVE_FLASH, MOVE_CUT, MOVE_FLY, MOVE_STRENGTH, MOVE_SURF, MOVE_ROCK_SMASH, MOVE_WATERFALL,
};

// The flag that proves the player already received the matching HM. Waterfall's
// HM is a ground item, so its "picked up" flag is the ball's hide flag.
static const u16 sFieldToolHmFlags[NUM_FIELD_TOOLS] =
{
    FLAG_GOT_HM05, FLAG_GOT_HM01, FLAG_GOT_HM02, FLAG_GOT_HM04, FLAG_GOT_HM03, FLAG_GOT_HM06,
    FLAG_HIDE_FOUR_ISLAND_ICEFALL_CAVE_1F_HM07,
};

u16 FieldTool_GetItem(u8 fieldMove)
{
    return ITEM_LANTERN + fieldMove;
}

bool8 FieldTool_HasForMove(u16 move)
{
    u8 i;

    for (i = 0; i < NUM_FIELD_TOOLS; i++)
    {
        if (sFieldToolMoves[i] == move)
            return CheckBagHasItem(FieldTool_GetItem(i), 1);
    }
    return FALSE;
}

// The first party member that is not an egg; it performs the field-move animation
// when no Pokemon knows the move.
u8 FieldTool_GetLeadMon(void)
{
    u8 i;

    for (i = 0; i < PARTY_SIZE; i++)
    {
        if (GetMonData(&gPlayerParty[i], MON_DATA_SPECIES) == SPECIES_NONE)
            break;
        if (!GetMonData(&gPlayerParty[i], MON_DATA_IS_EGG))
            return i;
    }
    return PARTY_SIZE;
}

// Called on every Continue: saves from before the tools existed (or a bag that was
// full when the tool was handed over) get the tool for every HM already received.
void FieldTool_GrantMissing(void)
{
    u8 i;

    for (i = 0; i < NUM_FIELD_TOOLS; i++)
    {
        if (FlagGet(sFieldToolHmFlags[i]) && !CheckBagHasItem(FieldTool_GetItem(i), 1))
            AddBagItem(FieldTool_GetItem(i), 1);
    }
}
