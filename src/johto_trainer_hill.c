#include "global.h"
#include "event_data.h"
#include "battle_setup.h"
#include "string_util.h"
#include "constants/opponents.h"
#include "constants/flags.h"
#include "constants/vars.h"

// v3 Johto Trainer Hill (HnS port).  Plain scripted trainer battles + a clock; no Emerald e-Reader code.
//
// The clock is the save's play-time counter (60 vblanks/s, ticks in every state, saved with the game), read in frames at the
// reception counter and again at the roof.  The start frame lives in two VAR_EXT words, the best time in VAR_EXT as whole seconds,
// so nothing is added to SaveBlock1/2.  VAR_THILL_STATE: 0 = no run, 1 = run in progress.
#define THILL_MAX_SECONDS  5999    // 99 min 59 sec: a slower climb is recorded as this

static u32 GetPlayFrames(void)
{
    return (((u32)gSaveBlock2Ptr->playTimeHours * 60 + gSaveBlock2Ptr->playTimeMinutes) * 60 + gSaveBlock2Ptr->playTimeSeconds) * 60
         + gSaveBlock2Ptr->playTimeVBlanks;
}

static void BufferTime(u32 seconds)
{
    ConvertIntToDecimalStringN(gStringVar1, seconds / 60, STR_CONV_MODE_LEFT_ALIGN, 2);
    ConvertIntToDecimalStringN(gStringVar2, seconds % 60, STR_CONV_MODE_LEADING_ZEROS, 2);
}

static u32 GetElapsedSeconds(void)
{
    u32 start = ((u32)VarGet(VAR_THILL_START_HI) << 16) | VarGet(VAR_THILL_START_LO);
    u32 now = GetPlayFrames();
    u32 seconds = now >= start ? (now - start) / 60 : 0;   // play time was reset under us: count as 0

    return seconds > THILL_MAX_SECONDS ? THILL_MAX_SECONDS : seconds;
}

// Beaten-trainer flags for all eight hill trainers: cleared at the start of every run and whenever a run ends.
void ThillResetTrainers(void)
{
    u16 id;

    for (id = TRAINER_THILL_FIRST; id <= TRAINER_THILL_LAST; id++)
        ClearTrainerFlag(id);
}

// Reception counter: start the clock.  The party was healed by the script.
void ThillStartRun(void)
{
    u32 frames = GetPlayFrames();

    ThillResetTrainers();
    VarSet(VAR_THILL_START_LO, frames & 0xFFFF);
    VarSet(VAR_THILL_START_HI, frames >> 16);
    VarSet(VAR_THILL_STATE, 1);
}

// Any way a run ends without the roof (lost, walked out, took the elevator early): no record, trainers stand up again.
void ThillAbortRun(void)
{
    VarSet(VAR_THILL_STATE, 0);
    ThillResetTrainers();
}

// Roof owner: stop the clock.  Result 0 = new best time (or first clear), 1 = slower than the record.  STR_VAR_1/2 = this run's time.
void ThillFinishRun(void)
{
    u32 seconds = GetElapsedSeconds();
    u16 best = VarGet(VAR_THILL_BEST);

    VarSet(VAR_THILL_STATE, 0);
    VarSet(VAR_THILL_LAST, seconds);
    BufferTime(seconds);
    if (best == 0 || seconds < best)
    {
        VarSet(VAR_THILL_BEST, seconds < 1 ? 1 : seconds);   // 0 is "no record"
        gSpecialVar_Result = 0;
    }
    else
    {
        gSpecialVar_Result = 1;
    }
    ThillResetTrainers();
}

// Time board: result = 0 if nobody has cleared the hill yet, else 1 with STR_VAR_1/2 = the best time.
void ThillBufferBest(void)
{
    u16 best = VarGet(VAR_THILL_BEST);

    if (best == 0)
    {
        gSpecialVar_Result = 0;
        return;
    }
    BufferTime(best);
    gSpecialVar_Result = 1;
}
