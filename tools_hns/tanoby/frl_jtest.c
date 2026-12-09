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
#include "battle_setup.h"
#include "random.h"
#include "pokemon_storage_system.h"

#include "battle_setup.h"
#include "random.h"
extern u8 CreateNPCTrainerParty(struct Pokemon *party, u16 trainerNum);
extern const u32 gExperienceTables[][MAX_LEVEL + 1];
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
    u16 live[4];  // updated every overworld frame, also while a script runs: [0] E4R2 cleared, [1] Hoenn ticket flag, [2] ticket in bag, [3] FLAG_DEFEATED_CHAMP
};
struct JT gJT;
u16 gJTKeys, gJTTap;
u16 gJTBall; // clone-only: ball item to throw at the next action selection (0 = off)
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
    case 70: // give an Unown of letter args[0] through GiveMonToPlayer (the catch/gift path); res[0] = MON_GIVEN_TO_*
    {
        struct Pokemon tmp; u32 pers;
        do { pers = (Random() << 16) | Random(); } while (GET_UNOWN_LETTER(pers) != gJT.args[0]);
        CreateMon(&tmp, SPECIES_UNOWN, 5, 32, TRUE, pers, OT_ID_PLAYER_ID, 0);
        gJT.res[0] = GiveMonToPlayer(&tmp);
        break;
    }
    case 71: // Unown letter args[0] straight into PC box args[1] slot args[2] (no GiveMonToPlayer: simulates old saves / trades)
    {
        u32 pers;
        do { pers = (Random() << 16) | Random(); } while (GET_UNOWN_LETTER(pers) != gJT.args[0]);
        CreateBoxMon(GetBoxedMonPtr(gJT.args[1], gJT.args[2]), SPECIES_UNOWN, 5, 32, TRUE, pers, OT_ID_PLAYER_ID, 0);
        break;
    }
    case 72: // Unown letter args[0] straight into party slot args[1]
    {
        u32 pers;
        do { pers = (Random() << 16) | Random(); } while (GET_UNOWN_LETTER(pers) != gJT.args[0]);
        CreateMon(&gPlayerParty[gJT.args[1]], SPECIES_UNOWN, 5, 32, TRUE, pers, OT_ID_PLAYER_ID, 0);
        gPlayerPartyCount = CalculatePlayerPartyCount();
        break;
    }
    case 73: // clear every PC box
    {
        u8 bx, ps;
        for (bx = 0; bx < TOTAL_BOXES_COUNT; bx++)
            for (ps = 0; ps < IN_BOX_COUNT; ps++)
                memset(GetBoxedMonPtr(bx, ps), 0, sizeof(struct BoxPokemon));
        break;
    }
    case 74: // wild Unown battle, letter args[0], Lv args[1] (real battle; the driver throws a ball)
    {
        u32 pers;
        do { pers = (Random() << 16) | Random(); } while (GET_UNOWN_LETTER(pers) != gJT.args[0]);
        ZeroEnemyPartyMons();
        CreateMon(&gEnemyParty[0], SPECIES_UNOWN, gJT.args[1], 32, TRUE, pers, OT_ID_PLAYER_ID, 0);
        StartScriptedWildBattle();
        break;
    }
    case 75: // fill the Items pocket with 1 each of ids 13..100 (except args[0]) until args[0] no longer fits
        for (i = 13; i <= 100; i++)
            if (i != gJT.args[0]) AddBagItem(i, 1);
        gJT.res[0] = CheckBagHasSpace(gJT.args[0], 1);
        break;
    case 76: // undo 75
        for (i = 13; i <= 100; i++)
            if (i != gJT.args[0]) RemoveBagItem(i, 1);
        gJT.res[0] = CheckBagHasSpace(gJT.args[0], 1);
        break;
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
    case 16: gJT.res[0] = GetProgressLevelCap(); gJT.res[1] = GetLevelCap(); gJT.res[2] = GetHoennBadgeCount(); gJT.res[3] = E4Round2FourBeaten(); break;
    case 17: gJT.res[0] = GetHoennBadgeCount(); gJT.res[1] = GetProgressLevelCap(); gJT.res[2] = FlagGet(TRAINER_FLAG_ID(gJT.args[0])); gJT.res[3] = FlagGet(FLAG_E4_TIER3_CLEARED); break;
    case 18: FlagSet(TRAINER_FLAG_ID(gJT.args[0])); break;
    case 41: // party slot args[0]: moves -> res[0..3], species res[4], level res[5], party count res[6]
        for (i = 0; i < 4; i++) gJT.res[i] = GetMonData(&gPlayerParty[gJT.args[0]], MON_DATA_MOVE1 + i);
        gJT.res[4] = GetMonData(&gPlayerParty[gJT.args[0]], MON_DATA_SPECIES);
        gJT.res[5] = GetMonData(&gPlayerParty[gJT.args[0]], MON_DATA_LEVEL);
        gJT.res[6] = CalculatePlayerPartyCount();
        break;
    case 43: // set the party: args[0..5] = species (0 = empty), all Lv 50, full HP
        ZeroPlayerPartyMons(); gPlayerPartyCount = 0;
        for (i = 0; i < PARTY_SIZE; i++)
            if (gJT.args[i])
                ScriptGiveMon(gJT.args[i], 50, 0, 0, 0, 0);
        break;
    case 44: // slot args[0] gets moves args[1..4]
    {
        u16 k, pp = 20;
        for (k = 0; k < 4; k++)
        {
            SetMonData(&gPlayerParty[gJT.args[0]], MON_DATA_MOVE1 + k, &gJT.args[1 + k]);
            SetMonData(&gPlayerParty[gJT.args[0]], MON_DATA_PP1 + k, &pp);
        }
        break;
    }
    case 45: // run `call <ptr args[0] | args[1]<<16>; end`
    {
        static u8 sTmp2[8];
        u32 p2 = gJT.args[0] | ((u32)gJT.args[1] << 16);
        sTmp2[0] = 0x04; sTmp2[1] = p2; sTmp2[2] = p2 >> 8; sTmp2[3] = p2 >> 16; sTmp2[4] = p2 >> 24; sTmp2[5] = 0x02;
        ScriptContext_SetupScript(sTmp2);
        break;
    }
    case 46: gJT.res[0] = GetCoins(); gJT.res[1] = gSaveBlock1Ptr->money & 0xFFFF; break;
    case 47: SetCoins(gJT.args[0]); break;
    case 60: // build trainer args[0]'s party exactly like battle start; levels -> res[0..5], count res[6], first species res[7]
        { u32 sv = gBattleTypeFlags; gBattleTypeFlags = BATTLE_TYPE_TRAINER;
        ZeroEnemyPartyMons();
        gJT.res[6] = CreateNPCTrainerParty(&gEnemyParty[0], gJT.args[0]);
        gBattleTypeFlags = sv; }
        for (i = 0; i < PARTY_SIZE; i++) gJT.res[i] = GetMonData(&gEnemyParty[i], MON_DATA_LEVEL);
        gJT.res[7] = GetMonData(&gEnemyParty[0], MON_DATA_SPECIES);
        break;
    case 61: // slot args[0] -> level args[1], exp = table[level] - args[2]
    {
        u16 sp = GetMonData(&gPlayerParty[gJT.args[0]], MON_DATA_SPECIES);
        u32 e = gExperienceTables[gSpeciesInfo[sp].growthRate][gJT.args[1]] - gJT.args[2];
        u8 lv = gJT.args[1] - (gJT.args[2] ? 1 : 0);
        SetMonData(&gPlayerParty[gJT.args[0]], MON_DATA_LEVEL, &lv);
        SetMonData(&gPlayerParty[gJT.args[0]], MON_DATA_EXP, &e);
        CalculateMonStats(&gPlayerParty[gJT.args[0]]);
        { u16 hp = GetMonData(&gPlayerParty[gJT.args[0]], MON_DATA_MAX_HP); SetMonData(&gPlayerParty[gJT.args[0]], MON_DATA_HP, &hp); }
        break;
    }
    case 62: // slot args[0]: level res[0], exp lo res[1], exp hi res[2]
    {
        u32 e = GetMonData(&gPlayerParty[gJT.args[0]], MON_DATA_EXP);
        gJT.res[0] = GetMonData(&gPlayerParty[gJT.args[0]], MON_DATA_LEVEL); gJT.res[1] = e; gJT.res[2] = e >> 16;
        gJT.res[3] = GetLevelCap();
        break;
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
        gJT.live[0] = gBattleTypeFlags & 0xFFFF; gJT.live[1] = gBattleTypeFlags >> 16; gJT.live[2] = gTrainerBattleOpponent_A;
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
    if ((gJTKeys & 0x4000) && inBattle)   // lose mode: the whole player side faints (white-out test)
    {
        u16 zero = 0;
        for (i = 0; i < PARTY_SIZE; i++)
            SetMonData(&gPlayerParty[i], MON_DATA_HP, &zero);
        for (b = 0; b < MAX_BATTLERS_COUNT; b += 2)
            gBattleMons[b].hp = 0;
    }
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
