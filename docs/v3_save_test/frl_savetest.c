// THROWAWAY TEST HOOK (never ship): exercises v3.0 save expansion + tiered teams.
#include "global.h"
#include "event_data.h"
#include "battle.h"
#include "battle_setup.h"
#include "save.h"
#include "quest_log.h"
#include "pokemon_storage_system.h"
#include "load_save.h"
#include "pokemon.h"
#include "constants/opponents.h"
#include "constants/species.h"
#include "constants/flags.h"
#include "constants/vars.h"

u8 CreateNPCTrainerParty(struct Pokemon *party, u16 trainerNum);
#define MAGIC 0x53415645
EWRAM_DATA u32 gSaveTest[40] = {0};
EWRAM_DATA static u32 sFrame = 0;
EWRAM_DATA static u8 sScript[32] = {0};

enum { R_MAGIC, R_PHASE, R_DONE, R_SAVE_STATUS, R_SET_OK, R_CLEARED_OK, R_RELOAD_OK, R_LEGACY_OK,
       R_T_NORMAL_OPP, R_T_NORMAL_SPECIES, R_T2_OPP, R_T2_SPECIES, R_T2_LEVEL, R_T3_OPP, R_T0_OPP, R_T2_FLAG768, R_T2_FLAG414,
       R_BOOT_VERIFY, R_ROMSIZE_TRAINERS, R_OOB, R_SB2SIZE, R_SB1SIZE, R_FLAGVAL_ADDR };

static void FrlSaveTest_Run(void);
static u32 CheckAll(void)
{
    u32 ok = 0;
    ok |= FlagGet(FLAG_EXT_GENERAL(0)) ? 1 : 0;
    ok |= FlagGet(FLAG_EXT_GENERAL(1234)) ? 2 : 0;
    ok |= FlagGet(FLAG_EXT_GENERAL(2047)) ? 4 : 0;
    ok |= VarGet(VAR_EXT(255)) == 0xBEEF ? 8 : 0;
    ok |= VarGet(VAR_TEAM_TIER) == 2 ? 16 : 0;
    ok |= HasTrainerBeenFought(1599) ? 32 : 0;
    ok |= HasTrainerBeenFought(768) ? 64 : 0;
    ok |= VarGet(VAR_EXT(0)) == 2 ? 128 : 0;
    return ok; // 0xFF when everything is present
}

static u32 CheckLegacy(void)
{
    u32 ok = 0;
    ok |= FlagGet(FLAG_DEFEATED_BROCK) ? 1 : 0;
    ok |= HasTrainerBeenFought(TRAINER_LEADER_BROCK) ? 2 : 0;
    ok |= HasTrainerBeenFought(766) ? 4 : 0;
    ok |= FlagGet(0x4F0) ? 8 : 0;
    ok |= VarGet(0x40A0) == 0x1234 ? 16 : 0;
    ok |= VarGet(0x40A1) == 0x4321 ? 32 : 0;
    return ok; // 0x3F
}

static void TierProbe(u16 tier, u32 *oppOut, u32 *speciesOut, u32 *lvlOut)
{
    u8 *p = sScript;
    VarSet(VAR_TEAM_TIER, tier);
    p[0] = 0; // TRAINER_BATTLE_SINGLE
    *(u16 *)(p + 1) = TRAINER_LEADER_BROCK;
    *(u16 *)(p + 3) = 0; // LOCALID_NONE
    *(u32 *)(p + 5) = 0; *(u32 *)(p + 9) = 0;
    BattleSetup_ConfigureTrainerBattle(p);
    *oppOut = gTrainerBattleOpponent_A;
    gBattleTypeFlags = BATTLE_TYPE_TRAINER;
    CreateNPCTrainerParty(gEnemyParty, gTrainerBattleOpponent_A);
    *speciesOut = GetMonData(&gEnemyParty[0], MON_DATA_SPECIES);
    *lvlOut = GetMonData(&gEnemyParty[0], MON_DATA_LEVEL);
}

extern void CB2_Overworld(void);
EWRAM_DATA static u32 sOwFrames = 0;
u16 FrlSaveTest_Keys(u16 keys)
{
    u32 *r = gSaveTest;
    sFrame++;
    if (r[R_DONE])
        return 0;
    if (gMain.callback2 != CB2_Overworld)
    {
        sOwFrames = 0;
        return ((sFrame % 40) < 3) ? A_BUTTON : 0; // mash A through title / Continue
    }
    if (gQuestLogPlaybackState != 0)
        sOwFrames = 0;
    else if (++sOwFrames == 240)
        FrlSaveTest_Run();
    return 0;
}

static void FrlSaveTest_Run(void)
{
    u32 *r = gSaveTest;
    r[R_MAGIC] = MAGIC;
    r[R_SB2SIZE] = sizeof(struct SaveBlock2);
    r[R_SB1SIZE] = sizeof(struct SaveBlock1);
    r[R_ROMSIZE_TRAINERS] = gSaveFileStatus; r[R_FLAGVAL_ADDR] = CheckAll(); r[23] = (u32)gSaveBlock2Ptr; r[24] = (u32)gSaveBlock1Ptr; r[25]=gSaveBlock1Ptr->flags[0x500/8];
    r[26] = CheckLegacy();
    if (CheckAll() == 0xFF)
    {
        // second process: everything came back from the .sav at boot
        r[R_PHASE] = 2;
        r[R_BOOT_VERIFY] = 0xFF;
        r[R_RELOAD_OK] = CheckAll();
        r[R_LEGACY_OK] = CheckLegacy();
        r[R_DONE] = 1;
        return;
    }
    r[R_PHASE] = 1;
    InitEventData();
    FlagSet(FLAG_EXT_GENERAL(0)); FlagSet(FLAG_EXT_GENERAL(1234)); FlagSet(FLAG_EXT_GENERAL(2047));
    VarSet(VAR_EXT(255), 0xBEEF);
    VarSet(VAR_TEAM_TIER, 2);
    SetTrainerFlag(1599); SetTrainerFlag(768);
    FlagSet(FLAG_DEFEATED_BROCK); SetTrainerFlag(TRAINER_LEADER_BROCK); SetTrainerFlag(766);
    FlagSet(0x4F0); VarSet(0x40A0, 0x1234); VarSet(0x40A1, 0x4321);
    r[R_SET_OK] = CheckAll();
    r[R_SAVE_STATUS] = TrySavingData(SAVE_NORMAL);
    InitEventData();
    r[R_CLEARED_OK] = CheckAll(); // expect 0
    LoadGameSave(SAVE_NORMAL);
    r[R_RELOAD_OK] = CheckAll();
    r[R_LEGACY_OK] = CheckLegacy();
    // out-of-range trainer/flag handling must not crash or alias
    FlagSet(0x1500); FlagSet(0x3FFF);
    r[R_OOB] = (FlagGet(0x1500) == 0) && (FlagGet(0x3FFF) == 0) && !HasTrainerBeenFought(1600) && !HasTrainerBeenFought(5000);
    // tiered teams, through the real script entry point
    TierProbe(0, &r[R_T_NORMAL_OPP], &r[R_T_NORMAL_SPECIES], &r[R_T2_LEVEL]);
    TierProbe(2, &r[R_T2_OPP], &r[R_T2_SPECIES], &r[R_T2_LEVEL]);
    { u32 s, l; TierProbe(3, &r[R_T3_OPP], &s, &l); }
    { u32 s, l; TierProbe(1, &r[R_T0_OPP], &s, &l); }
    // defeating the tier-2 dummy sets ITS flag, not Brock's
    ClearTrainerFlag(768); ClearTrainerFlag(TRAINER_LEADER_BROCK);
    { u32 s, l; TierProbe(2, &r[R_T2_OPP], &s, &l); } // re-resolve
    SetBattledTrainerFlag();
    r[R_T2_FLAG768] = HasTrainerBeenFought(768);
    r[R_T2_FLAG414] = HasTrainerBeenFought(TRAINER_LEADER_BROCK);
    r[R_DONE] = 1;
}
