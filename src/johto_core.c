#include "global.h"
#include "battle.h"
#include "event_data.h"
#include "constants/flags.h"
#include "constants/opponents.h"
#include "pokemon.h"
#include "johto_core.h"
#include "data/route_trainer_scaling.h"

// Johto gym order is free, so level scales with the number of Johto badges held when the fight
// starts (the badge flag is set AFTER the leader battle, so the first gym fought sees 0).
//   leader ace level = 65 + (badges + 1)            -> 66 for the first gym ... 73 for the eighth
//   gym trainer peak = leader ace - JOHTO_GYM_TRAINER_GAP
// Every other mon keeps its Crystal Legacy level gap below its own team's peak.
#define JOHTO_ACE_BASE          65
#define JOHTO_GYM_TRAINER_GAP   7

u8 GetJohtoBadgeCount(void)
{
    u16 flag;
    u8 count = 0;

    for (flag = FLAG_BADGE_JOHTO_FIRST; flag <= FLAG_BADGE_JOHTO_LAST; flag++)
    {
        if (FlagGet(flag))
            count++;
    }
    return count;
}

bool8 IsJohtoCoreScaledTrainer(u16 trainerNum)
{
    return trainerNum >= TRAINER_JOHTO_CORE_LEADER_FIRST && trainerNum <= TRAINER_JOHTO_CORE_GYM_LAST;
}

static u8 GetPartyPeakLevel(u16 trainerNum)
{
    const struct Trainer *trainer = &gTrainers[trainerNum];
    u8 peak = 1;
    u8 i;

    for (i = 0; i < trainer->partySize; i++)
    {
        u8 lvl;

        switch (trainer->partyFlags)
        {
        case 0:
            lvl = trainer->party.NoItemDefaultMoves[i].lvl;
            break;
        case F_TRAINER_PARTY_CUSTOM_MOVESET:
            lvl = trainer->party.NoItemCustomMoves[i].lvl;
            break;
        case F_TRAINER_PARTY_HELD_ITEM:
            lvl = trainer->party.ItemDefaultMoves[i].lvl;
            break;
        default:
            lvl = trainer->party.ItemCustomMoves[i].lvl;
            break;
        }
        if (lvl > peak)
            peak = lvl;
    }
    return peak;
}

u8 JohtoCoreScaleLevel(u16 trainerNum, u8 lvl)
{
    s32 target = JOHTO_ACE_BASE + GetJohtoBadgeCount() + 1;
    s32 result;

    if (trainerNum > TRAINER_JOHTO_CORE_LEADER_LAST)
        target -= JOHTO_GYM_TRAINER_GAP;
    result = target - ((s32)GetPartyPeakLevel(trainerNum) - (s32)lvl);
    if (result < 2)
        result = 2;
    if (result > MAX_LEVEL)
        result = MAX_LEVEL;
    return result;
}

// ---------------------------------------------------------------------------------------------------------
// v3.0 route trainers.
//
// JOHTO route/dungeon trainers (ids TRAINER_JOHTO_ROUTE_FIRST..LAST): the top mon sits JOHTO_ROUTE_TRAINER_GAP
// levels under the NEXT Johto gym ace, so  top = (65 + JohtoBadges + 1) - 8  ->  58 with no badges ... 66 with 8.
// Every other mon keeps its Crystal Legacy / HnS level gap below its own team's top mon.
//
// KANTO route trainers (the ids in route_trainer_scaling.h): from the 2nd badge on the top mon sits
// KANTO_ROUTE_TRAINER_GAP levels under the next Kanto gym ace (GetKantoNextGymAceLevel(badges), the same
// numbers the Hard Mode cap uses), so the middle gyms can be done in any order. With 0 or 1 badge, and for
// the early routes (not in the list), levels are the data's own, so the opening is unchanged.
// Every Kanto route mon is floored at its own data level: scaling only raises, never lowers.
//
// Hard Mode: no scaled route trainer ever exceeds the player's level cap.
#define JOHTO_ROUTE_TRAINER_GAP   8
#define JOHTO_ROCKET_BOSS_BONUS   4   // Archer/Ariana/Giovanni top mon = next gym ace - 4
#define KANTO_ROUTE_TRAINER_GAP   3
#define KANTO_SCALING_MIN_BADGES  2

bool8 IsJohtoRouteScaledTrainer(u16 trainerNum)
{
    return (trainerNum >= TRAINER_JOHTO_ROUTE_FIRST && trainerNum <= TRAINER_JOHTO_ROUTE_LAST)
        || trainerNum == TRAINER_KARATE_KING_KIYO
        || (trainerNum >= TRAINER_ROCKET_FIRST && trainerNum <= TRAINER_ROCKET_LAST);
}

u8 GetKantoBadgeCount(void)
{
    u16 flag;
    u8 count = 0;

    for (flag = FLAG_BADGE01_GET; flag <= FLAG_BADGE08_GET; flag++)
    {
        if (FlagGet(flag))
            count++;
    }
    return count;
}

static bool8 TrainerInList(const u16 *list, u32 size, u16 trainerNum)
{
    u32 i;

    for (i = 0; i < size; i++)
    {
        if (list[i] == trainerNum)
            return TRUE;
    }
    return FALSE;
}

// target = the team's top-mon level, gap = how far this mon sits under its team's top mon.
// Hard Mode: the top mon is held at or under the player's level cap (the whole team shifts down with it).
static u8 FinishRouteLevel(s32 target, s32 gap)
{
    s32 result;

    if (FlagGet(FLAG_HARD_MODE))
    {
        u8 cap = GetLevelCap();

        if (cap < MAX_LEVEL && target > cap)
            target = cap;
    }
    result = target - gap;
    if (result < 2)
        result = 2;
    if (result > MAX_LEVEL)
        result = MAX_LEVEL;
    return result;
}

u8 JohtoRouteScaleLevel(u16 trainerNum, u8 lvl)
{
    s32 target = JOHTO_ACE_BASE + GetJohtoBadgeCount() + 1 - JOHTO_ROUTE_TRAINER_GAP;

    // v3 Rocket arc: Archer, Ariana and Giovanni sit closer to the next gym ace than grunts do.
    if (trainerNum >= TRAINER_ROCKET_BOSS_FIRST && trainerNum <= TRAINER_ROCKET_LAST)
        target += JOHTO_ROCKET_BOSS_BONUS;

    return FinishRouteLevel(target, (s32)GetPartyPeakLevel(trainerNum) - (s32)lvl);
}

// returns lvl unchanged when the trainer is not a scaled Kanto route trainer (or fewer than 2 badges)
u8 KantoRouteScaleLevel(u16 trainerNum, u8 lvl)
{
    u8 badges = GetKantoBadgeCount();
    bool8 raiseOnly = FALSE;
    s32 target, peak;
    u8 scaled;

    if (badges < KANTO_SCALING_MIN_BADGES)
        return lvl;
    if (!TrainerInList(sKantoRouteScaled, ARRAY_COUNT(sKantoRouteScaled), trainerNum))
    {
        if (!TrainerInList(sKantoRouteRematchRaiseOnly, ARRAY_COUNT(sKantoRouteRematchRaiseOnly), trainerNum))
            return lvl;
        raiseOnly = TRUE;
    }
    target = GetKantoNextGymAceLevel(badges) - KANTO_ROUTE_TRAINER_GAP;
    peak = GetPartyPeakLevel(trainerNum);
    if (raiseOnly && target < peak)
        target = peak;
    // Floor (Jason 2026-11-30): scaling only ever raises a Kanto route mon, never below its own data level.
    scaled = FinishRouteLevel(target, peak - (s32)lvl);
    return scaled < lvl ? lvl : scaled;
}

// ---------------------------------------------------------------------------------------------------------
// v3.0 Johto cast (Gold, Silver, Prof. Elm). Rematch-style: the team's top mon is put at the player's current
// level cap (GetLevelCap(): the Hard Mode ladder, or MAX_LEVEL when uncapped) and every other mon keeps its data
// gap below that top mon.
bool8 IsJohtoCastTrainer(u16 trainerNum)
{
    return trainerNum >= TRAINER_CAST_FIRST && trainerNum <= TRAINER_CAST_LAST;
}

u8 JohtoCastScaleLevel(u16 trainerNum, u8 lvl)
{
    s32 result = (s32)GetLevelCap() - ((s32)GetPartyPeakLevel(trainerNum) - (s32)lvl);

    if (result < 2)
        result = 2;
    if (result > MAX_LEVEL)
        result = MAX_LEVEL;
    return result;
}
