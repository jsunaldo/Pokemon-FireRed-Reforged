// Johto core TEST BUILD ONLY (never in the shipped ROM). A GDB-attached driver writes a command into gJT;
// CB1_Overworld runs it when the overworld is idle. gJTKeys/gJTTap inject buttons (bit 15 of gJTKeys = battle autopilot).
#include "global.h"
#include "event_data.h"
#include "event_object_movement.h"
#include "field_player_avatar.h"
#include "fieldmap.h"
#include "overworld.h"
#include "pokemon.h"
#include "script.h"
#include "script_pokemon_util.h"
#include "item.h"
#include "battle.h"
#include "battle_main.h"
#include "main.h"
#include "constants/flags.h"
#include "constants/items.h"
#include "constants/moves.h"
#include "constants/species.h"
#include "johto_core.h"
#include "money.h"
#include "save.h"
#include "field_fadetransition.h"
#include "coins.h"
#include "pokemon_summary_screen.h"
#include "random.h"
#include "constants/pokemon.h"

struct JT
{
    u32 magic;
    u8 cmd, ack, idle, script;
    u8 mapGroup, mapNum, facing, battle;
    s16 px, py;
    u16 args[6];
    u16 res[8];
    u16 badges;      // bitmask of the 8 Johto badge flags
    u16 johtoCount;
    u32 money;
    u16 eSpecies[6], eLevel[6];   // enemy party, refreshed every battle frame
    u16 eFirst[6];                // enemy levels frozen when the battle first starts (first battle frame)
    u16 pHp[6], pMax[6];
    u16 itemId, itemCount;
    u32 tick;
};
struct JT gJT;
u16 gJTKeys, gJTTap;
u8 gJTNick[16], gJTOT[16];
static u8 sWasBattle;

static void Setup(void)
{
    static const u16 sMons[PARTY_SIZE] = { SPECIES_MEWTWO, SPECIES_DRAGONITE, SPECIES_TYRANITAR, SPECIES_LAPRAS, SPECIES_GYARADOS, SPECIES_ALAKAZAM };
    u16 move = MOVE_ICE_BEAM, pp = 16, i, j;

    FlagSet(FLAG_SYS_POKEMON_GET); FlagSet(FLAG_SYS_POKEDEX_GET);
    ZeroPlayerPartyMons(); gPlayerPartyCount = 0;
    for (i = 0; i < PARTY_SIZE; i++)
    {
        ScriptGiveMon(sMons[i], 100, 0, 0, 0, 0);
        for (j = 0; j < MAX_MON_MOVES; j++)
        {
            SetMonData(&gPlayerParty[i], MON_DATA_MOVE1 + j, &move);
            SetMonData(&gPlayerParty[i], MON_DATA_PP1 + j, &pp);
        }
    }
    gSaveBlock2Ptr->optionsBattleStyle = OPTIONS_BATTLE_STYLE_SET;
    gSaveBlock2Ptr->optionsTextSpeed = OPTIONS_TEXT_SPEED_FAST;
    gSaveBlock2Ptr->optionsBattleSceneOff = TRUE;
    SetMoney(&gSaveBlock1Ptr->money, 500000);
}

void FrlTest_OverworldFrame(void)
{
    u16 i, b = 0;
    s16 x, y;

    gJT.magic = 0x4A545354;
    gJT.tick = gMain.vblankCounter2;
    gJT.mapGroup = gSaveBlock1Ptr->location.mapGroup;
    gJT.mapNum = gSaveBlock1Ptr->location.mapNum;
    PlayerGetDestCoords(&x, &y);
    gJT.px = x - MAP_OFFSET; gJT.py = y - MAP_OFFSET;
    gJT.facing = GetPlayerFacingDirection();
    for (i = 0; i < NUM_JOHTO_BADGES; i++)
        if (FlagGet(FLAG_BADGE_JOHTO_FIRST + i))
            b |= 1 << i;
    gJT.badges = b; gJT.johtoCount = GetJohtoBadgeCount();
    gJT.money = GetMoney(&gSaveBlock1Ptr->money);
    { u16 n = 0; while (n < 99 && CheckBagHasItem(gJT.itemId, n + 1)) n++; gJT.itemCount = n; }
    for (i = 0; i < PARTY_SIZE; i++)
    {
        gJT.pHp[i] = GetMonData(&gPlayerParty[i], MON_DATA_HP);
        gJT.pMax[i] = GetMonData(&gPlayerParty[i], MON_DATA_MAX_HP);
    }
    gJT.idle = !ArePlayerFieldControlsLocked() && !ScriptContext_IsEnabled();
    gJT.script = ScriptContext_IsEnabled();
    if (!gJT.idle || gJT.cmd == 0)
        return;
    switch (gJT.cmd)
    {
    case 1: Setup(); break;
    case 2:
        VarSet(VAR_TEMP_1, 0);
        SetWarpDestination(gJT.args[0], gJT.args[1], -1, gJT.args[2], gJT.args[3]);
        DoWarp();
        ResetInitialPlayerAvatarState();
        break;
    case 3: ObjectEventTurn(&gObjectEvents[gPlayerAvatar.objectEventId], gJT.args[0]); break;
    case 4: FlagSet(gJT.args[0]); break;
    case 5: FlagClear(gJT.args[0]); break;
    case 6: // wound the whole party to 1 HP
        for (i = 0; i < PARTY_SIZE; i++) { u16 one = 1; SetMonData(&gPlayerParty[i], MON_DATA_HP, &one); }
        break;
    case 7: FlagClear(gJT.args[0]); break;
    case 9: gJT.res[0] = TrySavingData(SAVE_NORMAL); break;
    case 10: VarSet(gJT.args[0], gJT.args[1]); break;                       // VarSet
    case 11: gJT.res[0] = FlagGet(gJT.args[0]); gJT.res[1] = VarGet(gJT.args[1]); break; // read flag / var
    case 12: if (gJT.args[2]) AddBagItem(gJT.args[0], gJT.args[1]); else RemoveBagItem(gJT.args[0], gJT.args[1]); break;
    case 13: // run `call <ptr in args[0..1]>; end`
    {
        extern const u8 EventScript_GiveHoennTicket[];
        static u8 sTmp[8];
        const u8 *p = EventScript_GiveHoennTicket;
        sTmp[0] = 0x04; sTmp[1] = (u32)p; sTmp[2] = (u32)p >> 8; sTmp[3] = (u32)p >> 16; sTmp[4] = (u32)p >> 24; sTmp[5] = 0x02;
        ScriptContext_SetupScript(sTmp);
        break;
    }
    case 14: FlagClear(TRAINER_FLAG_ID(gJT.args[0])); break; // forget a defeated trainer
    case 15: gJT.res[0] = GetKantoBadgeCount(); gJT.res[1] = GetLevelCap(); gJT.res[2] = FlagGet(TRAINER_FLAG_ID(gJT.args[0])); break;
    case 16: ZeroMonData(&gPlayerParty[PARTY_SIZE - 1]); gPlayerPartyCount = PARTY_SIZE - 1; break; // test hook: free the last party slot
    case 20: // clear party
        ZeroPlayerPartyMons(); gPlayerPartyCount = 0; break;
    case 21: // give mon: args[0]=species args[1]=level args[2]=gender (0 any, 1 male, 2 female) args[3]=held item; res[0]=party count
    {
        struct Pokemon *m = &gPlayerParty[gPlayerPartyCount];
        u16 tries = 0; u8 want = gJT.args[2];
        do {
            CreateMon(m, gJT.args[0], gJT.args[1], 32, FALSE, 0, OT_ID_PLAYER_ID, 0);
            tries++;
        } while (want && tries < 500 && GetMonGender(m) != (want == 1 ? MON_MALE : MON_FEMALE));
        SetMonData(m, MON_DATA_HELD_ITEM, &gJT.args[3]);
        gPlayerPartyCount++;
        gJT.res[0] = gPlayerPartyCount; gJT.res[1] = tries; break;
    }
    case 22: // set slot args[0] moves to args[1..4] (PP 20)
    {
        u16 pp = 20, k;
        for (k = 0; k < 4; k++) { SetMonData(&gPlayerParty[gJT.args[0]], MON_DATA_MOVE1 + k, &gJT.args[1 + k]); SetMonData(&gPlayerParty[gJT.args[0]], MON_DATA_PP1 + k, &pp); }
        break;
    }
    case 23: // inspect slot args[0]: species,item,level,gender,hpIV,atkIV,defIV,spdIV
    {
        struct Pokemon *m = &gPlayerParty[gJT.args[0]];
        gJT.res[0] = GetMonData(m, MON_DATA_SPECIES); gJT.res[1] = GetMonData(m, MON_DATA_HELD_ITEM); gJT.res[2] = GetMonData(m, MON_DATA_LEVEL);
        gJT.res[3] = GetMonGender(m); gJT.res[4] = GetMonData(m, MON_DATA_HP_IV); gJT.res[5] = GetMonData(m, MON_DATA_ATK_IV);
        gJT.res[6] = GetMonData(m, MON_DATA_DEF_IV); gJT.res[7] = GetMonData(m, MON_DATA_SPEED_IV);
        GetMonData(m, MON_DATA_NICKNAME, gJTNick); GetMonData(m, MON_DATA_OT_NAME, gJTOT);
        break;
    }
    case 24: // inspect slot args[0]: spAtkIV,spDefIV,otId(low16),metLoc,move1..4
    {
        struct Pokemon *m = &gPlayerParty[gJT.args[0]];
        gJT.res[0] = GetMonData(m, MON_DATA_SPATK_IV); gJT.res[1] = GetMonData(m, MON_DATA_SPDEF_IV); gJT.res[2] = GetMonData(m, MON_DATA_OT_ID);
        gJT.res[3] = GetMonData(m, MON_DATA_MET_LOCATION);
        gJT.res[4] = GetMonData(m, MON_DATA_MOVE1); gJT.res[5] = GetMonData(m, MON_DATA_MOVE2); gJT.res[6] = GetMonData(m, MON_DATA_MOVE3); gJT.res[7] = GetMonData(m, MON_DATA_MOVE4);
        break;
    }
    case 28: ShowPokemonSummaryScreen(gPlayerParty, gJT.args[0], gPlayerPartyCount - 1, CB2_ReturnToField, PSS_MODE_NORMAL); break;
    case 25: SetCoins(gJT.args[0]); break;
    case 26: gJT.res[0] = GetCoins(); gJT.res[1] = gPlayerPartyCount; gJT.res[2] = VarGet(VAR_JOHTO_TRADES_DONE); break;
    case 27: // personality + otId (full) of slot args[0] -> res[0..3]
    {
        struct Pokemon *m = &gPlayerParty[gJT.args[0]];
        u32 pv = GetMonData(m, MON_DATA_PERSONALITY), ot = GetMonData(m, MON_DATA_OT_ID);
        gJT.res[0] = pv; gJT.res[1] = pv >> 16; gJT.res[2] = ot; gJT.res[3] = ot >> 16; break;
    }
    case 8: SetMoney(&gSaveBlock1Ptr->money, gJT.args[0] | (gJT.args[1] << 16)); break;
    }
    gJT.cmd = 0;
    gJT.ack++;
}

u16 FrlTest_FilterKeys(u16 keyInput)
{
    static u8 sTick, sTapFrames;
    u32 b, i;
    u8 inBattle = gMain.callback2 == BattleMainCB2;

    keyInput |= gJTKeys & 0x3FF;
    if (gJTTap)
    {
        keyInput |= gJTTap & 0x3FF;
        if (++sTapFrames >= 2) { sTapFrames = 0; gJTTap = 0; }
    }
    gJT.battle = inBattle;
    if (inBattle)
    {
        for (i = 0; i < 6; i++)
        {
            gJT.eSpecies[i] = GetMonData(&gEnemyParty[i], MON_DATA_SPECIES);
            gJT.eLevel[i] = GetMonData(&gEnemyParty[i], MON_DATA_LEVEL);
            if (!sWasBattle)
                gJT.eFirst[i] = gJT.eLevel[i];
        }
        sWasBattle = TRUE;
    }
    else
        sWasBattle = FALSE;
    if (!(gJTKeys & 0x8000) || !inBattle)
        return keyInput;
    for (b = 0; b < MAX_BATTLERS_COUNT; b++)
    {
        if (b >= 2 && !(gBattleTypeFlags & BATTLE_TYPE_DOUBLE))
            break;
        if (b & 1) { if (gBattleMons[b].hp > 1) gBattleMons[b].hp = 1; }
        else { gBattleMons[b].hp = gBattleMons[b].maxHP; gBattleMons[b].status1 = 0; }
    }
    if (++sTick & 4)
        keyInput |= A_BUTTON;
    return keyInput;
}
