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
#include "coins.h"
#include "pokemon_storage_system.h"
#include "event_data.h"
#include "save.h"
#include "field_fadetransition.h"
#include "trainer_card.h"
#include "region_map.h"
#include "constants/vars.h"
#include "constants/opponents.h"
#include "randomizer.h"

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
    u16 watch[4];   // [0],[1] flag ids / [2],[3] var ids to watch (written by the driver)
    u16 wres[4];    // FlagGet/VarGet of the watched ids, refreshed every overworld frame (also while a script runs)
};
struct JT gJT;
u16 gJTKeys, gJTTap;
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
    gJT.wres[0] = FlagGet(gJT.watch[0]); gJT.wres[1] = FlagGet(gJT.watch[1]); gJT.wres[2] = VarGet(gJT.watch[2]); gJT.wres[3] = VarGet(gJT.watch[3]);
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
    case 10: ShowPlayerTrainerCard(CB2_ReturnToField); break;
    case 11: SetMainCallback2(CB2_OpenFlyMap); break;
    case 12: VarSet(gJT.args[0], gJT.args[1]); break;
    case 13: InitRegionMapWithExitCB(REGIONMAP_TYPE_NORMAL, CB2_ReturnToField); break;
    case 14: FlagClear(TRAINER_FLAG_ID(gJT.args[0])); break; // forget a defeated trainer
    case 15: gJT.res[0] = GetKantoBadgeCount(); gJT.res[1] = GetLevelCap(); gJT.res[2] = FlagGet(TRAINER_FLAG_ID(gJT.args[0]));
             gJT.res[3] = GetProgressLevelCap(); gJT.res[4] = GetJohtoBadgeCount(); gJT.res[5] = GetHoennBadgeCount(); break;
    case 16: gJT.res[0] = FlagGet(gJT.args[0]); gJT.res[1] = VarGet(gJT.args[1]); break;
    case 17: if (gJT.args[2]) AddBagItem(gJT.args[0], gJT.args[1]); else RemoveBagItem(gJT.args[0], gJT.args[1]); break;
    case 18: // run `call <ptr args[0] | args[1]<<16>; end`
    {
        static u8 sTmp[8];
        u32 p = gJT.args[0] | ((u32)gJT.args[1] << 16);
        sTmp[0] = 0x04; sTmp[1] = p; sTmp[2] = p >> 8; sTmp[3] = p >> 16; sTmp[4] = p >> 24; sTmp[5] = 0x02;
        ScriptContext_SetupScript(sTmp);
        break;
    }
    case 19: ScriptGiveMon(gJT.args[0], gJT.args[1], 0, 0, 0, 0); break;
    case 20: gJT.res[0] = GetMoney(&gSaveBlock1Ptr->money) & 0xFFFF; gJT.res[1] = GetMoney(&gSaveBlock1Ptr->money) >> 16; gJT.res[2] = GetCoins(); break;
    case 21: SetCoins(gJT.args[0]); break;
    case 22: Randomizer_BuildTables(); break;
    case 23: // count species args[0] in party (res[0]) and in the PC boxes (res[1])
    {
        u16 b, p, n = 0, m = 0;
        for (i = 0; i < PARTY_SIZE; i++) if (GetMonData(&gPlayerParty[i], MON_DATA_SPECIES_OR_EGG) == gJT.args[0]) n++;
        for (b = 0; b < TOTAL_BOXES_COUNT; b++) for (p = 0; p < IN_BOX_COUNT; p++) if (GetBoxMonDataAt(b, p, MON_DATA_SPECIES_OR_EGG) == gJT.args[0]) m++;
        gJT.res[0] = n; gJT.res[1] = m; break;
    }
    case 25: // all party mons to level args[0], full HP
        for (i = 0; i < PARTY_SIZE; i++)
        {
            u8 lv = gJT.args[0]; u16 hp; u16 sp = GetMonData(&gPlayerParty[i], MON_DATA_SPECIES);
            u32 exp;
            if (sp == SPECIES_NONE) continue;
            exp = gExperienceTables[gSpeciesInfo[sp].growthRate][lv];
            SetMonData(&gPlayerParty[i], MON_DATA_EXP, &exp);
            SetMonData(&gPlayerParty[i], MON_DATA_LEVEL, &lv);
            CalculateMonStats(&gPlayerParty[i]);
            hp = GetMonData(&gPlayerParty[i], MON_DATA_MAX_HP);
            SetMonData(&gPlayerParty[i], MON_DATA_HP, &hp);
        }
        break;
    case 26: // party[0] = Ice Beam / Surf / Waterfall / Rock Smash (field moves for the walks)
    {
        u16 mv[4] = { MOVE_ICE_BEAM, MOVE_SURF, MOVE_WATERFALL, MOVE_ROCK_SMASH }, k;
        for (k = 0; k < 4; k++) SetMonData(&gPlayerParty[0], MON_DATA_MOVE1 + k, &mv[k]);
        break;
    }
    case 27: // keep only party slot 0
        for (i = 1; i < PARTY_SIZE; i++) ZeroMonData(&gPlayerParty[i]);
        gPlayerPartyCount = CalculatePlayerPartyCount();
        break;
    case 24: // party species 0..5 -> res[0..5]; res[6] = party count
        for (i = 0; i < PARTY_SIZE; i++) gJT.res[i] = GetMonData(&gPlayerParty[i], MON_DATA_SPECIES_OR_EGG);
        gJT.res[6] = CalculatePlayerPartyCount(); break;
    case 28: // set the party: args[0..5] = species (0 = empty), all Lv 50, full HP, no moves changed beyond default
    {
        ZeroPlayerPartyMons(); gPlayerPartyCount = 0;
        for (i = 0; i < PARTY_SIZE; i++)
            if (gJT.args[i])
                ScriptGiveMon(gJT.args[i], 50, 0, 0, 0, 0);
        break;
    }
    case 29: // slot args[0] gets moves args[1..4]
    {
        u16 k, pp = 20;
        for (k = 0; k < 4; k++)
        {
            SetMonData(&gPlayerParty[gJT.args[0]], MON_DATA_MOVE1 + k, &gJT.args[1 + k]);
            SetMonData(&gPlayerParty[gJT.args[0]], MON_DATA_PP1 + k, &pp);
        }
        break;
    }
    case 30: gJT.res[0] = gSaveBlock1Ptr->flashLevel; break;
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
