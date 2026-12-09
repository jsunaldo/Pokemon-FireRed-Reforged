#ifndef GUARD_FIELD_TOOLS_H
#define GUARD_FIELD_TOOLS_H

// FireRed Reforged: HM replacement key items. Holding the tool for a field move
// (LANTERN/MACHETE/FLY WHISTLE/PUSH BRACE/RAFT/PICKAXE/ASCENDER) lets the player
// use that move with no party Pokemon knowing it. The item ids are laid out in
// FIELD_MOVE_* order, so ITEM_LANTERN + FIELD_MOVE_x is the tool for that move.
#define NUM_FIELD_TOOLS 7

// FireRed Reforged: all seven tools live in one key item, the TOOL CASE (ITEM_TOOL_CASE). A tool is
// "owned" when its HM flag is set and the case is in the bag; the individual tool items are only
// names/ids now (FieldTool_GrantMissing removes any left in an old save's bag).
u16 FieldTool_GetItem(u8 fieldMove);
bool8 FieldTool_IsOwned(u8 fieldMove);
u8 FieldTool_GetOwnedList(u16 *items);   // owned tool item ids in FIELD_MOVE order; returns the count
bool8 FieldTool_HasForMove(u16 move);
u8 FieldTool_GetLeadMon(void);
void FieldTool_GrantMissing(void);

// "Tool only" tracking. gFieldToolItem is the key item doing the field move when no
// party Pokemon knows it (0 = a real Pokemon is doing it). Every entry point that
// can start a field move sets or clears it before anything reads it: checkpartymove,
// FieldUseFunc_FieldTool and the party menu's field-move cursor callback.
extern u16 gFieldToolItem;
extern bool8 gFieldToolAnnounce; // bag use: announce "{PLAYER} used the X!" before the effect
u16 FieldTool_GetItemForMove(u16 move);
void FieldTool_Clear(void);
void FieldTool_BufferUsedMessage(void);
void FieldTool_ClearAnnounce(void);

#endif // GUARD_FIELD_TOOLS_H
