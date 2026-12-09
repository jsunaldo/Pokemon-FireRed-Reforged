#include "global.h"
#include "field_tools.h"
#include "event_data.h"
#include "item.h"
#include "string_util.h"
#include "strings.h"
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

EWRAM_DATA u16 gFieldToolItem = 0;
EWRAM_DATA bool8 gFieldToolAnnounce = FALSE;

u16 FieldTool_GetItem(u8 fieldMove)
{
    return ITEM_LANTERN + fieldMove;
}

bool8 FieldTool_IsOwned(u8 fieldMove)
{
    return fieldMove < NUM_FIELD_TOOLS
        && FlagGet(sFieldToolHmFlags[fieldMove])
        && CheckBagHasItem(ITEM_TOOL_CASE, 1);
}

u8 FieldTool_GetOwnedList(u16 *items)
{
    u8 i, n = 0;

    for (i = 0; i < NUM_FIELD_TOOLS; i++)
    {
        if (FieldTool_IsOwned(i))
            items[n++] = FieldTool_GetItem(i);
    }
    return n;
}

bool8 FieldTool_HasForMove(u16 move)
{
    u8 i;

    for (i = 0; i < NUM_FIELD_TOOLS; i++)
    {
        if (sFieldToolMoves[i] == move)
            return FieldTool_IsOwned(i);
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

// Called on every Continue. Saves from before the TOOL CASE hold the seven tools as separate key
// items: take them all out (frees up to six slots, so the one-slot case always fits), then make
// sure anyone who has received an HM has the case. A registered tool moves to the case.
void FieldTool_GrantMissing(void)
{
    u8 i;
    bool8 anyHm = FALSE;

    for (i = 0; i < NUM_FIELD_TOOLS; i++)
    {
        if (CheckBagHasItem(FieldTool_GetItem(i), 1))
            RemoveBagItem(FieldTool_GetItem(i), 1);
        if (FlagGet(sFieldToolHmFlags[i]))
            anyHm = TRUE;
    }
    if (anyHm && !CheckBagHasItem(ITEM_TOOL_CASE, 1))
        AddBagItem(ITEM_TOOL_CASE, 1);
    if (gSaveBlock1Ptr->registeredItem >= ITEM_LANTERN && gSaveBlock1Ptr->registeredItem <= ITEM_ASCENDER)
        gSaveBlock1Ptr->registeredItem = CheckBagHasItem(ITEM_TOOL_CASE, 1) ? ITEM_TOOL_CASE : ITEM_NONE;
}

// The tool item that would do this move, or 0.
u16 FieldTool_GetItemForMove(u16 move)
{
    u8 i;

    for (i = 0; i < NUM_FIELD_TOOLS; i++)
    {
        if (sFieldToolMoves[i] == move)
            return FieldTool_GetItem(i);
    }
    return 0;
}

void FieldTool_Clear(void)
{
    gFieldToolItem = 0;
    gFieldToolAnnounce = FALSE;
}

// Script special. VAR_RESULT = TRUE when the tool (not a Pokemon) is doing the field
// move; STR_VAR_2 then holds the tool's name for "{PLAYER} used the {STR_VAR_2}!".
void FieldTool_ClearAnnounce(void)
{
    gFieldToolAnnounce = FALSE;
}

void FieldTool_BufferUsedMessage(void)
{
    if (gFieldToolItem != 0)
    {
        StringCopy(gStringVar2, ItemId_GetName(gFieldToolItem));
        gSpecialVar_Result = TRUE;
    }
    else
    {
        gSpecialVar_Result = FALSE;
    }
}
