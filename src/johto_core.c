#include "global.h"
#include "battle.h"
#include "event_data.h"
#include "constants/flags.h"
#include "constants/opponents.h"
#include "pokemon.h"
#include "johto_core.h"
#include "data/route_trainer_scaling.h"
#include "data/route_peak_table.h"

// Johto gym order is free, so level scales with the number of Johto badges held when the fight
// starts (the badge flag is set AFTER the leader battle, so the first gym fought sees 0).
//   leader ace level = 70 + (badges + 1)            -> 71 for the first gym ... 78 for the eighth
//   gym trainer peak = leader ace - JOHTO_GYM_TRAINER_GAP
// Every other mon keeps its Crystal Legacy level gap below its own team's peak.
#define JOHTO_ACE_BASE          70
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
// levels under the NEXT Johto gym ace, so  top = (70 + JohtoBadges + 1) - 8  ->  63 with no badges ... 71 with 8.
// "Shift the whole route": that top is for the whole LOCATION group (the highest data level of any scaled trainer on
// the route/dungeon, route_peak_table.h); every mon = its data level + (target - routePeak), so a route keeps the
// data's own spread. Johto and Hoenn can move a mon down as well as up; Kanto only ever raises (see below).
//
// KANTO route trainers (the ids in route_trainer_scaling.h): from the 2nd badge on the group's top mon sits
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
#define KANTO_ROCKET_BOSS_BONUS   2   // Giovanni (Rocket Hideout, Silph Co.) top mon = next gym ace - 1
#define SEVII_TRAINER_GAP         2   // Four-Seven Island group top = GetSeviiLevelCap() - 2 (Warehouse admins: the cap itself)

bool8 IsJohtoRouteScaledTrainer(u16 trainerNum)
{
    return (trainerNum >= TRAINER_JOHTO_ROUTE_FIRST && trainerNum <= TRAINER_JOHTO_ROUTE_LAST)
        || trainerNum == TRAINER_JR_TODD // Route 34 (moved out of the block: its old id 1024 was TRAINER_SECRET_BASE)
        || trainerNum == TRAINER_KARATE_KING_KIYO
        || (trainerNum >= TRAINER_ENTEI_GUARD_FIRST && trainerNum <= TRAINER_ENTEI_GUARD_LAST)
        || (trainerNum >= TRAINER_STORM_PLATEAU_FIRST && trainerNum <= TRAINER_STORM_PLATEAU_LAST)
        || (trainerNum >= TRAINER_KIMONO_FIRST && trainerNum <= TRAINER_KIMONO_LAST)
        || trainerNum == TRAINER_EUSINE
        || (trainerNum >= TRAINER_ROCKET_FIRST && trainerNum <= TRAINER_ROCKET_LAST)
        || (trainerNum >= TRAINER_ROCKET2_FIRST && trainerNum <= TRAINER_ROCKET2_LAST) // fled Rockets: Slowpoke Well + Goldenrod Underground
        || (trainerNum >= TRAINER_SCENEA_FIRST && trainerNum <= TRAINER_SCENEA_LAST) // Sprout Tower elder
        || (trainerNum >= TRAINER_THILL_FIRST && trainerNum <= TRAINER_THILL_LAST); // Trainer Hill (Route 40)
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

// routePeak = the highest data level of any mon of any scaled trainer in this trainer's location group
// (src/data/route_peak_table.h, generated by tools_hns/rt/rt_peaks.py, sorted by trainer id).
// A trainer missing from the table falls back to its own team's peak (the pre-"shift the route" behaviour).
static u8 GetRoutePeakLevel(u16 trainerNum)
{
    s32 lo = 0, hi = (s32)ARRAY_COUNT(sRoutePeaks) - 1;

    while (lo <= hi)
    {
        s32 mid = (lo + hi) / 2;

        if (sRoutePeaks[mid].trainerId == trainerNum)
            return sRoutePeaks[mid].peak;
        if (sRoutePeaks[mid].trainerId < trainerNum)
            lo = mid + 1;
        else
            hi = mid - 1;
    }
    return GetPartyPeakLevel(trainerNum);
}

// target = the level the group's top mon is shifted to; every mon moves by the same delta (target - routePeak),
// so a route keeps the data's spread. Hard Mode: the target is held at or under the player's level cap
// (the whole route shifts down with it). Returns the signed delta; FinishRouteLevel applies it.
static s32 RouteLevelDelta(s32 target, u16 trainerNum)
{
    s32 peak, own;

    if (FlagGet(FLAG_HARD_MODE))
    {
        u8 cap = GetLevelCap();

        if (cap < MAX_LEVEL && target > cap)
            target = cap;
    }
    // Outlier trainers sit above routePeak: the shift is capped so no trainer's top mon exceeds the target
    // (the team keeps its own internal gaps). routePeak ignores group outliers (rt_peaks.py).
    peak = GetRoutePeakLevel(trainerNum);
    own = GetPartyPeakLevel(trainerNum);
    return target - (s32)(own > peak ? own : peak);
}

static u8 ApplyRouteDelta(s32 delta, u8 lvl)
{
    s32 result = (s32)lvl + delta;

    if (result < 2)
        result = 2;
    if (result > MAX_LEVEL)
        result = MAX_LEVEL;
    return result;
}

static u8 FinishRouteLevel(s32 target, u16 trainerNum, u8 lvl)
{
    return ApplyRouteDelta(RouteLevelDelta(target, trainerNum), lvl);
}

u8 JohtoRouteScaleLevel(u16 trainerNum, u8 lvl)
{
    s32 target = JOHTO_ACE_BASE + GetJohtoBadgeCount() + 1 - JOHTO_ROUTE_TRAINER_GAP;

    // v3 Rocket arc: Archer, Ariana and Giovanni sit closer to the next gym ace than grunts do.
    if (trainerNum >= TRAINER_ROCKET_BOSS_FIRST && trainerNum <= TRAINER_ROCKET_LAST)
        target += JOHTO_ROCKET_BOSS_BONUS;

    return FinishRouteLevel(target, trainerNum, lvl);
}

// returns lvl unchanged when the trainer is not a scaled Kanto route trainer (or fewer than 2 badges)
u8 KantoRouteScaleLevel(u16 trainerNum, u8 lvl)
{
    u8 badges = GetKantoBadgeCount();
    bool8 raiseOnly = FALSE;
    s32 delta, target;
    u8 scaled;

    if (badges < KANTO_SCALING_MIN_BADGES)
        return lvl;
    if (!TrainerInList(sKantoRouteScaled, ARRAY_COUNT(sKantoRouteScaled), trainerNum))
    {
        if (!TrainerInList(sKantoRouteRematchRaiseOnly, ARRAY_COUNT(sKantoRouteRematchRaiseOnly), trainerNum))
            return lvl;
        raiseOnly = TRUE;
    }
    if (TrainerInList(sSevii47Scaled, ARRAY_COUNT(sSevii47Scaled), trainerNum))
        target = GetSeviiLevelCap() - SEVII_TRAINER_GAP;    // Four-Seven Island: Sevii postgame ladder (66 / 68 / 71)
    else
        target = GetKantoNextGymAceLevel(badges) - KANTO_ROUTE_TRAINER_GAP;
    if (trainerNum == TRAINER_BOSS_GIOVANNI || trainerNum == TRAINER_BOSS_GIOVANNI_2
     || trainerNum == TRAINER_TEAM_ROCKET_ADMIN || trainerNum == TRAINER_TEAM_ROCKET_ADMIN_2)
        target += KANTO_ROCKET_BOSS_BONUS;
    delta = RouteLevelDelta(target, trainerNum);
    if (raiseOnly && delta < 0)
        delta = 0;
    // Floor (Jason 2026-11-30): scaling only ever raises a Kanto route mon, never below its own data level.
    scaled = ApplyRouteDelta(delta, lvl);
    return scaled < lvl ? lvl : scaled;
}

// ---------------------------------------------------------------------------------------------------------
// v3.0 Elite Four round 2 and rematches.
//
// Fixed aces (rest of each team keeps its Crystal Legacy gap below its own peak mon): Will 79, Koga 80,
// Bruno 81, Karen 82, Champion Lance 85; Red (Mt. Silver superboss) 100 (everything that is not a champion is 100).
// Cap-scaled rematch trainers put their ace at GetProgressLevelCap() - the same number the Hard Mode cap
// uses - and keep their data's gaps below it. See GetProgressLevelCap in pokemon.c for the ladder.


#define RED_ACE_LEVEL  100

u8 GetHoennBadgeCount(void)
{
    u16 flag;
    u8 count = 0;

    for (flag = FLAG_BADGE_HOENN_FIRST; flag <= FLAG_BADGE_HOENN_LAST; flag++)
    {
        if (FlagGet(flag))
            count++;
    }
    return count;
}

// v3 Johto trades/tutor: specialvar VAR_RESULT, JohtoBadgeCountSpecial
u16 JohtoBadgeCountSpecial(void)
{
    return GetJohtoBadgeCount();
}

// v3 Hoenn cast: Steven's Skarmory flight checks "7 Hoenn badges" with specialvar VAR_RESULT, HoennBadgeCountSpecial
u16 HoennBadgeCountSpecial(void)
{
    return GetHoennBadgeCount();
}

bool8 E4Round2FourBeaten(void)
{
    return FlagGet(TRAINER_FLAG_ID(TRAINER_E4R2_WILL))
        && FlagGet(TRAINER_FLAG_ID(TRAINER_E4R2_KOGA))
        && FlagGet(TRAINER_FLAG_ID(TRAINER_E4R2_BRUNO))
        && FlagGet(TRAINER_FLAG_ID(TRAINER_E4R2_KAREN));
}

bool8 IsE4Round2Trainer(u16 trainerNum)
{
    return trainerNum >= TRAINER_E4R2_WILL && trainerNum <= TRAINER_RED_SILVER;
}

static u8 GetE4Round2Ace(u16 trainerNum)
{
    u8 ace;

    switch (trainerNum)
    {
    case TRAINER_E4R2_WILL:  ace = 79; break;
    case TRAINER_E4R2_KOGA:  ace = 80; break;
    case TRAINER_E4R2_BRUNO: ace = 81; break;
    case TRAINER_E4R2_KAREN: ace = 82; break;
    case TRAINER_E4R2_LANCE: ace = 85; break;
    default:                 return RED_ACE_LEVEL;
    }
    // Jason 2026-12-09: round 2 stays replayable after Lance falls; each fight is then scaled to
    // max(its fixed round-2 ace, the player's current level cap).
    if (FlagGet(FLAG_E4_ROUND2_CLEARED))
    {
        u8 cap = GetProgressLevelCap();

        if (cap > ace)
            ace = cap;
    }
    return ace;
}

// Every post-game rematch except the E4 round 2 cast: the Kanto gym/E4/champion rematch tiers, the round-3
// (Gen 1-3) versions, and the Janine / Blue / Lorelei-house / Agatha-tower rematch trainers.
bool8 IsCapScaledRematchTrainer(u16 trainerNum)
{
    if (trainerNum >= TRAINER_BLUE_G12 && trainerNum <= TRAINER_E4R2_LAST)
        return TRUE;
    if (trainerNum >= TRAINER_LEADER_BROCK_R3 && trainerNum <= TRAINER_CHAMPION_R3)
        return TRUE;
    if (trainerNum >= TRAINER_ELITE_FOUR_LORELEI_2 && trainerNum <= TRAINER_CHAMPION_REMATCH_CHARMANDER)
        return TRUE;
    if (trainerNum >= TRAINER_LEADER_BROCK_REMATCH && trainerNum <= TRAINER_LEADER_BLAINE_REMATCH)
        return TRUE;
    if (trainerNum >= TRAINER_LEADER_BROCK_REMATCH2 && trainerNum <= TRAINER_LEADER_BLAINE_REMATCH2)
        return TRUE;
    if (trainerNum >= TRAINER_WARDEN_FIRST && trainerNum <= TRAINER_WARDEN_LAST)    // v3 Safari wardens (Kanto Warden, Baoba)
        return TRUE;
    if (trainerNum >= TRAINER_HCAST_FIRST && trainerNum <= TRAINER_HCAST_LAST)      // v3 Hoenn post-Emerald cast (Birch, Brendan, May, Wally, Maxie & Archie)
        return TRUE;
    if (trainerNum >= TRAINER_HOENN_SIDE_FIRST && trainerNum <= TRAINER_HOENN_SIDE_LAST)    // v3 Hoenn side: REED + the 8 leader rematches
        return TRUE;
    if (trainerNum >= TRAINER_HJIRACHI_FIRST && trainerNum <= TRAINER_HJIRACHI_LAST)        // v3 Jirachi quest: BUTLER
        return TRUE;
    if (trainerNum >= TRAINER_JREMATCH_FIRST && trainerNum <= TRAINER_JREMATCH_LAST)    // v3 Johto gym leader rematches (same team as the first fight)
        return TRUE;
    if (trainerNum >= TRAINER_NP1_ADMIN_FIRST && trainerNum <= TRAINER_NP1_ADMIN_LAST)      // np1: reformed Matt, Tabitha, Courtney (ace at the progress cap)
        return TRUE;
    return trainerNum == TRAINER_LEADER_GIOVANNI_REMATCH || trainerNum == TRAINER_LEADER_GIOVANNI_REMATCH2
        || trainerNum == TRAINER_LEADER_GIOVANNI_R3;
}

// v3.0 Johto cast (Gold, Silver, Prof. Elm): rematch-style, scaled by E4Round2ScaleLevel like the other
// cap-scaled rematch trainers (ace at GetProgressLevelCap(), rest keep their data gaps).
bool8 IsJohtoCastTrainer(u16 trainerNum)
{
    return trainerNum >= TRAINER_CAST_FIRST && trainerNum <= TRAINER_CAST_LAST;
}

u8 E4Round2ScaleLevel(u16 trainerNum, u8 lvl)
{
    s32 target = IsE4Round2Trainer(trainerNum) ? GetE4Round2Ace(trainerNum) : GetProgressLevelCap();
    s32 result = target - ((s32)GetPartyPeakLevel(trainerNum) - (s32)lvl);

    if (result < 2)
        result = 2;
    if (result > MAX_LEVEL)
        result = MAX_LEVEL;
    return result;
}

// ---------------------------------------------------------------------------------------------------------
// v3.0 Hoenn trainers (ids TRAINER_HOENN_CORE_LEADER_FIRST .. TRAINER_HOENN_ROUTE_LAST, src/data/trainers_hoenn.h).
//
// Hoenn gym order is free, so level scales with the Hoenn badges held when the fight starts (the badge is set
// AFTER the leader battle): leader ace = 85 + (badges + 1) -> 86 for the first gym ... 93 for the eighth.
//   gym trainer peak   = leader ace - HOENN_GYM_TRAINER_GAP
//   route/dungeon top  = leader ace - HOENN_ROUTE_TRAINER_GAP (same 8 as Johto): 78 with no badges ... 86 with 8
//   Hoenn League       = fixed aces 94 / 95 / 96 / 97 (Sidney, Phoebe, Glacia, Drake), Champion Steven 99
// Gym trainers keep their Emerald Legacy gap below their own team's top mon; route/dungeon trainers shift the whole
// location group (data level + delta, see the Johto route note above). Hard Mode caps the route top mon
// at the player's level cap (the whole team shifts down with it), exactly like the Johto route trainers.
#define HOENN_ACE_BASE              85
#define HOENN_GYM_TRAINER_GAP       7
#define HOENN_ROUTE_TRAINER_GAP     8
// Jason 2026-12-09: with all 8 Hoenn badges the ladder ace reads 94 (the League opens at 94-99), so route/cave trainers
// sit 3 below it (91) and the Hoenn Victory Road trainers (TRAINER_HR_EDGAR..FELIX, Victory Road 1F, B1F, B2F) 2 below it (92). Before 8 badges: unchanged.
#define HOENN_ROUTE_TRAINER_GAP_8   3
#define HOENN_VR_TRAINER_GAP_8      2

bool8 IsHoennScaledTrainer(u16 trainerNum)
{
    if (trainerNum >= TRAINER_HTRICK_FIRST && trainerNum <= TRAINER_HTRICK_LAST) // v3 Trick House: scaled like Hoenn route trainers
        return TRUE;
    if (trainerNum >= TRAINER_HR1_FIRST && trainerNum <= TRAINER_HR1_LAST) // v3 Gabby & Ty, Winstrates: scaled like Hoenn route trainers
        return TRUE;
    if (trainerNum >= TRAINER_NP1_GRUNT_FIRST && trainerNum <= TRAINER_NP1_GRUNT_LAST) // np1: ex-Aqua/Magma grunts, scaled like Hoenn route trainers
        return TRUE;
    if (trainerNum >= TRAINER_NP2_FIRST && trainerNum <= TRAINER_NP2_LAST) // v3 nostalgia pack B: secret-base owner (route-style), Contest Hall stars (gym-style)
        return TRUE;
    return trainerNum >= TRAINER_HOENN_CORE_LEADER_FIRST && trainerNum <= TRAINER_HOENN_ROUTE_LAST;
}

bool8 IsHoennLeagueTrainer(u16 trainerNum)
{
    return trainerNum >= TRAINER_HOENN_LEAGUE_FIRST && trainerNum <= TRAINER_HOENN_LEAGUE_LAST;
}

bool8 HoennLeagueFourBeaten(void)
{
    u16 id;

    for (id = TRAINER_HOENN_LEAGUE_FIRST; id < TRAINER_HLEAGUE_STEVEN; id++)
    {
        if (!FlagGet(TRAINER_FLAG_ID(id)))
            return FALSE;
    }
    return TRUE;
}

// Hoenn League rematch tier: once the League is cleared (FLAG_HOENN_LEAGUE_CLEARED) every later run uses the same EL teams with the
// aces climbing to the level cap: Sidney cap-4, Phoebe cap-3, Glacia cap-2, Drake cap-1, Champion Steven at the cap (96..100).
static u8 GetHoennLeagueRematchAce(u16 trainerNum)
{
    s32 cap = GetProgressLevelCap();

    switch (trainerNum)
    {
    case TRAINER_HLEAGUE_SIDNEY: return cap - 4;
    case TRAINER_HLEAGUE_PHOEBE: return cap - 3;
    case TRAINER_HLEAGUE_GLACIA: return cap - 2;
    case TRAINER_HLEAGUE_DRAKE:  return cap - 1;
    default:                     return cap;
    }
}

static u8 GetHoennLeagueAce(u16 trainerNum)
{
    if (FlagGet(FLAG_HOENN_LEAGUE_CLEARED))
        return GetHoennLeagueRematchAce(trainerNum);
    switch (trainerNum)
    {
    case TRAINER_HLEAGUE_SIDNEY: return 94;
    case TRAINER_HLEAGUE_PHOEBE: return 95;
    case TRAINER_HLEAGUE_GLACIA: return 96;
    case TRAINER_HLEAGUE_DRAKE:  return 97;
    default:                     return 99; // Champion Steven
    }
}

u8 HoennScaleLevel(u16 trainerNum, u8 lvl)
{
    s32 target = HOENN_ACE_BASE + GetHoennBadgeCount() + 1;
    s32 gap = (s32)GetPartyPeakLevel(trainerNum) - (s32)lvl;
    s32 result;

    if (IsHoennLeagueTrainer(trainerNum))
        target = GetHoennLeagueAce(trainerNum);
    else if (trainerNum >= TRAINER_NP2_STAR_FIRST && trainerNum <= TRAINER_NP2_LAST)
        target -= HOENN_GYM_TRAINER_GAP; // Contest Hall Spectacular stars: like Hoenn gym trainers
    else if (trainerNum > TRAINER_HOENN_CORE_GYM_LAST)
    {
        s32 routeGap = HOENN_ROUTE_TRAINER_GAP;

        if (GetHoennBadgeCount() >= NUM_HOENN_BADGES)
            routeGap = (trainerNum >= TRAINER_HR_EDGAR && trainerNum <= TRAINER_HR_FELIX) ? HOENN_VR_TRAINER_GAP_8 : HOENN_ROUTE_TRAINER_GAP_8;
        return FinishRouteLevel(target - routeGap, trainerNum, lvl);
    }
    else if (trainerNum > TRAINER_HOENN_CORE_LEADER_LAST)
        target -= HOENN_GYM_TRAINER_GAP;
    result = target - gap;
    if (result < 2)
        result = 2;
    if (result > MAX_LEVEL)
        result = MAX_LEVEL;
    return result;
}

// Clears the Hoenn League run (rooms beaten, door state, the five League trainers' defeated flags). Called on a white-out,
// after a Hoenn Hall of Fame entry and at the start of a new run (data/scripts/hoenn_league.inc).
void ResetHoennLeagueProgress(void)
{
    u16 id;

    for (id = TRAINER_HOENN_LEAGUE_FIRST; id <= TRAINER_HOENN_LEAGUE_LAST; id++)
        FlagClear(TRAINER_FLAG_ID(id));
    FlagClear(FLAG_HLEAGUE_SIDNEY);
    FlagClear(FLAG_HLEAGUE_PHOEBE);
    FlagClear(FLAG_HLEAGUE_GLACIA);
    FlagClear(FLAG_HLEAGUE_DRAKE);
    FlagClear(FLAG_HLEAGUE_STEVEN);
    VarSet(VAR_HLEAGUE_STATE, 0);
}
