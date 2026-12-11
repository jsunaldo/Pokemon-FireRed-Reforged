// TEST BUILD ONLY (copied into a throwaway clone by tools_hns/check_trainer_parties.py; never in the shipped ROM).
// A gdb-attached driver sets gSweepCmd = 1 (+ gSweepTap for button taps); the next overworld frame builds EVERY trainer's
// party with CreateNPCTrainerParty under four progress states and records failures into gSweepOut.
#include "global.h"
#include "event_data.h"
#include "main.h"
#include "pokemon.h"
#include "battle.h"
#include "data.h"
#include "constants/flags.h"
#include "constants/species.h"
#include "constants/opponents.h"

extern u8 CreateNPCTrainerParty(struct Pokemon *party, u16 trainerNum);

#define NSTATES 4
struct SweepOut
{
    u32 magic;
    u16 ack, idle;
    u16 checked[NSTATES], mons[NSTATES], fail[NSTATES];
    u16 failId[NSTATES][48], failWhy[NSTATES][48], failMon[NSTATES][48]; // why: 1 party count, 2 species, 3 level, 4 hp==0, 5 hp!=max
    u16 cur;
};
struct SweepOut gSweepOut;
u16 gSweepCmd, gSweepTap;

static void SetAll(bool8 on)
{
    u16 f;
    for (f = FLAG_BADGE01_GET; f <= FLAG_BADGE08_GET; f++) on ? FlagSet(f) : FlagClear(f);
    for (f = FLAG_BADGE_JOHTO_FIRST; f < FLAG_BADGE_JOHTO_FIRST + 8; f++) on ? FlagSet(f) : FlagClear(f);
    for (f = FLAG_BADGE_HOENN_FIRST; f <= FLAG_BADGE_HOENN_LAST; f++) on ? FlagSet(f) : FlagClear(f);
    if (on) { FlagSet(FLAG_E4_TIER3_CLEARED); FlagSet(FLAG_E4_ROUND2_CLEARED); FlagSet(FLAG_DEFEATED_CHAMP); }
    else { FlagClear(FLAG_E4_TIER3_CLEARED); FlagClear(FLAG_E4_ROUND2_CLEARED); FlagClear(FLAG_DEFEATED_CHAMP); FlagClear(FLAG_HARD_MODE); }
}

static void Sweep(u8 st)
{
    u32 id; u16 k;
    for (id = 0; id < MAX_TRAINERS_COUNT; id++)
    {
        u8 want = gTrainers[id].partySize, n;
        u16 why = 0, bad = 0;
        gSweepOut.cur = id;
        if (want == 0) continue;
        gBattleTypeFlags = BATTLE_TYPE_TRAINER;
        n = CreateNPCTrainerParty(gEnemyParty, id);
        gSweepOut.checked[st]++;
        if (n != want) why = 1;
        for (k = 0; k < want && k < 6 && !why; k++)
        {
            u16 sp = GetMonData(&gEnemyParty[k], MON_DATA_SPECIES), lv = GetMonData(&gEnemyParty[k], MON_DATA_LEVEL);
            u16 hp = GetMonData(&gEnemyParty[k], MON_DATA_HP), mh = GetMonData(&gEnemyParty[k], MON_DATA_MAX_HP);
            gSweepOut.mons[st]++;
            bad = k;
            if (sp == 0 || sp > NUM_SPECIES) why = 2;
            else if (lv < 1 || lv > 100) why = 3;
            else if (hp == 0) why = 4;
            else if (hp != mh) why = 5;
        }
        if (why)
        {
            if (gSweepOut.fail[st] < 48) { u16 i = gSweepOut.fail[st]; gSweepOut.failId[st][i] = id; gSweepOut.failWhy[st][i] = why; gSweepOut.failMon[st][i] = bad; }
            gSweepOut.fail[st]++;
        }
    }
    gBattleTypeFlags = 0;
    ZeroEnemyPartyMons();
}

void FrlSweep_OverworldFrame(void)
{
    gSweepOut.magic = 0x53574550;
    gSweepOut.idle = 1;
    if (!gSweepCmd)
        return;
    gSweepCmd = 0;
    Sweep(0);                       // state 0: the save as loaded
    SetAll(FALSE); Sweep(1);        // 1: min (no badges, no E4 flags)
    SetAll(TRUE);  Sweep(2);        // 2: max (24 badges, E4 round 2 + 3, champion)
    FlagSet(FLAG_HARD_MODE); Sweep(3); // 3: max + Hard Mode
    gSweepOut.ack++;
}

u16 FrlSweep_FilterKeys(u16 keyInput)
{
    static u8 sFrames;
    if (gSweepTap)
    {
        keyInput |= gSweepTap & 0x3FF;
        if (++sFrames >= 2) { sFrames = 0; gSweepTap = 0; }
    }
    return keyInput;
}
