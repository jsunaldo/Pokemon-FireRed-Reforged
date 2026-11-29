// HOENN SPIKE TEST BUILD ONLY - never part of the branch. Driven over mGBA's GDB stub.
#include "global.h"
#include "main.h"
#include "overworld.h"
#include "field_fadetransition.h"
#include "script_pokemon_util.h"
#include "field_player_avatar.h"
#include "script.h"
#include "task.h"
#include "event_data.h"
#include "pokemon.h"
#include "battle.h"
#include "battle_main.h"
#include "constants/maps.h"

struct HoennTest
{
    u32 magic;          // 'HOEN'
    u8 cmd, ack, idle, script;       // 4..7
    u8 group, num, locked, wg;       // 8..11  (wg: warp target group)
    u8 wn, pad1, pad2, pad3;         // 12..15 (wn: warp target map num)
    s16 wx, wy;                      // 16..19
    u32 tick;                        // 20
};
u16 gHoennKeys;         // held keys injected by the driver (bit 15 = battle autopilot)
u16 gHoennTap;          // one-shot tap held exactly 2 frames
struct HoennTest gHoennTest;

void HoennTest_OverworldFrame(void)
{
    gHoennTest.magic = 0x4E4F4548;
    gHoennTest.group = gSaveBlock1Ptr->location.mapGroup;
    gHoennTest.num = gSaveBlock1Ptr->location.mapNum;
    gHoennTest.idle = !ArePlayerFieldControlsLocked() && !ScriptContext_IsEnabled();
    gHoennTest.locked = ArePlayerFieldControlsLocked();
    gHoennTest.script = ScriptContext_IsEnabled();
    gHoennTest.tick = gMain.vblankCounter2;
    if (gHoennTest.cmd == 1 && gHoennTest.idle)
    {
        HealPlayerParty();
        VarSet(VAR_TEMP_1, 0);
        SetWarpDestination(gHoennTest.wg, gHoennTest.wn, -1, gHoennTest.wx, gHoennTest.wy);
        DoWarp();
        ResetInitialPlayerAvatarState();
        gHoennTest.cmd = 0;
        gHoennTest.ack++;
    }
}

u16 HoennTest_FilterKeys(u16 keyInput)
{
    static u8 sTick;
    u32 b;

    keyInput |= gHoennKeys & 0x3FF;
    if (gHoennTap)
    {
        static u8 sTapFrames;
        keyInput |= gHoennTap & 0x3FF;
        if (++sTapFrames >= 2)
        {
            sTapFrames = 0;
            gHoennTap = 0;
        }
    }
    if (!(gHoennKeys & 0x8000) || gMain.callback2 != BattleMainCB2)
        return keyInput;
    for (b = 0; b < MAX_BATTLERS_COUNT; b++)
    {
        if (b >= 2 && !(gBattleTypeFlags & BATTLE_TYPE_DOUBLE))
            break;
        if (b & 1)
        {
            if (gBattleMons[b].hp > 1)
                gBattleMons[b].hp = 1;
        }
        else
        {
            gBattleMons[b].hp = gBattleMons[b].maxHP;
            gBattleMons[b].status1 = 0;
        }
    }
    if (++sTick & 4)
        keyInput |= A_BUTTON;
    return keyInput;
}
