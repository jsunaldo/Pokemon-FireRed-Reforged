// Tiered leader teams (v3.0). See ResolveTierTrainerId() in src/battle_setup.c.
//
// One script slot names a BASE trainer. When VAR_TEAM_TIER == tier and a row below matches
// (base, tier), the battle uses tierTrainerId instead: its own party, class, name and its
// own defeated flag. Tiers: 2 = Gen 1-2 teams, 3 = Gen 1-3 teams; 0/1 = base teams (no rows).
// Rows may appear in any order. To add a team: add the trainer to opponents.h (ids 768+),
// trainers.h and trainer_parties.h, then add one TIER_TRAINER row here.
#define TIER_TRAINER(base, tier, alt) { base, tier, alt }

static const struct TierTrainer sTierTrainers[] =
{
    TIER_TRAINER(TRAINER_LEADER_BROCK, 2, TRAINER_LEADER_BROCK_TIER2), // proof case
};
