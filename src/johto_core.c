#include "global.h"
#include "battle.h"
#include "event_data.h"
#include "constants/flags.h"
#include "constants/opponents.h"
#include "johto_core.h"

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
