#ifndef GUARD_FIELD_TOOLS_H
#define GUARD_FIELD_TOOLS_H

// FireRed Reforged: HM replacement key items. Holding the tool for a field move
// (LANTERN/MACHETE/FLY WHISTLE/PUSH BRACE/RAFT/PICKAXE/ASCENDER) lets the player
// use that move with no party Pokemon knowing it. The item ids are laid out in
// FIELD_MOVE_* order, so ITEM_LANTERN + FIELD_MOVE_x is the tool for that move.
#define NUM_FIELD_TOOLS 7

u16 FieldTool_GetItem(u8 fieldMove);
bool8 FieldTool_HasForMove(u16 move);
u8 FieldTool_GetLeadMon(void);
void FieldTool_GrantMissing(void);

#endif // GUARD_FIELD_TOOLS_H
