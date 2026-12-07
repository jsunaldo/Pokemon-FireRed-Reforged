// Trainer party data exists for all of the RS trainer classes, but
// are only filled with one of the following placeholder pokemon.
// The actual FRLG trainer party data starts after these.
#define DUMMY_TRAINER_MON           \
    {                               \
        .lvl = 5,                   \
        .species = SPECIES_EKANS,   \
    }

#define DUMMY_TRAINER_MON_IV        \
    {                               \
        .iv = 100,                  \
        .lvl = 5,                   \
        .species = SPECIES_EKANS,   \
    }

// Copy of Swimmer Male Finn's party
#define DUMMY_TRAINER_STARMIE       \
    {                               \
        .lvl = 38,                  \
        .species = SPECIES_STARMIE, \
    }

static const struct TrainerMonNoItemDefaultMoves sParty_AquaLeader[] = {DUMMY_TRAINER_MON};
static const struct TrainerMonNoItemDefaultMoves sParty_AquaGruntM[] = {DUMMY_TRAINER_MON};
static const struct TrainerMonNoItemDefaultMoves sParty_AquaGruntF[] = {DUMMY_TRAINER_MON};
static const struct TrainerMonNoItemDefaultMoves sParty_RSAromaLady[] = {DUMMY_TRAINER_MON};
static const struct TrainerMonNoItemDefaultMoves sParty_RSRuinManiac[] = {DUMMY_TRAINER_MON};
static const struct TrainerMonNoItemDefaultMoves sParty_Interviewer[] = {DUMMY_TRAINER_MON};
static const struct TrainerMonNoItemDefaultMoves sParty_RSTuberF[] = {DUMMY_TRAINER_STARMIE};
static const struct TrainerMonNoItemDefaultMoves sParty_RSTuberM[] = {DUMMY_TRAINER_STARMIE};
static const struct TrainerMonNoItemDefaultMoves sParty_RSCooltrainerM[] = {DUMMY_TRAINER_MON_IV};
static const struct TrainerMonNoItemDefaultMoves sParty_RSCooltrainerF[] = {DUMMY_TRAINER_MON_IV};
static const struct TrainerMonNoItemDefaultMoves sParty_HexManiac[] = {DUMMY_TRAINER_MON};
static const struct TrainerMonNoItemDefaultMoves sParty_RSLady[] = {DUMMY_TRAINER_MON};
static const struct TrainerMonNoItemDefaultMoves sParty_RSBeauty[] = {DUMMY_TRAINER_MON};
static const struct TrainerMonNoItemDefaultMoves sParty_RichBoy[] = {DUMMY_TRAINER_MON};
static const struct TrainerMonNoItemDefaultMoves sParty_RSPokemaniac[] = {DUMMY_TRAINER_MON};
static const struct TrainerMonNoItemDefaultMoves sParty_RSSwimmerM[] = {DUMMY_TRAINER_MON};
static const struct TrainerMonNoItemDefaultMoves sParty_RSBlackBelt[] = {DUMMY_TRAINER_MON_IV};
static const struct TrainerMonNoItemDefaultMoves sParty_Guitarist[] = {DUMMY_TRAINER_MON};
static const struct TrainerMonNoItemDefaultMoves sParty_Kindler[] = {DUMMY_TRAINER_MON};
static const struct TrainerMonNoItemDefaultMoves sParty_RSCamper[] = {DUMMY_TRAINER_MON};
static const struct TrainerMonNoItemDefaultMoves sParty_BugManiac[] = {DUMMY_TRAINER_MON};
static const struct TrainerMonNoItemDefaultMoves sParty_RSPsychicM[] = {DUMMY_TRAINER_MON};
static const struct TrainerMonNoItemDefaultMoves sParty_RSPsychicF[] = {DUMMY_TRAINER_MON};
static const struct TrainerMonNoItemDefaultMoves sParty_RSGentleman[] = {DUMMY_TRAINER_MON};
static const struct TrainerMonNoItemDefaultMoves sParty_EliteFourSidney[] = {DUMMY_TRAINER_MON};
static const struct TrainerMonNoItemDefaultMoves sParty_EliteFourPhoebe[] = {DUMMY_TRAINER_MON};
static const struct TrainerMonNoItemDefaultMoves sParty_LeaderRoxanne[] = {DUMMY_TRAINER_MON};
static const struct TrainerMonNoItemDefaultMoves sParty_LeaderBrawly[] = {DUMMY_TRAINER_MON};
static const struct TrainerMonNoItemDefaultMoves sParty_LeaderTateLiza[] = {DUMMY_TRAINER_MON};
static const struct TrainerMonNoItemDefaultMoves sParty_SchoolKidM[] = {DUMMY_TRAINER_MON};
static const struct TrainerMonNoItemDefaultMoves sParty_SchoolKidF[] = {DUMMY_TRAINER_MON};
static const struct TrainerMonNoItemDefaultMoves sParty_SrAndJr[] = {DUMMY_TRAINER_MON};
static const struct TrainerMonNoItemDefaultMoves sParty_PokefanM[] = {DUMMY_TRAINER_MON};
static const struct TrainerMonNoItemDefaultMoves sParty_PokefanF[] = {DUMMY_TRAINER_MON};
static const struct TrainerMonNoItemDefaultMoves sParty_ExpertM[] = {DUMMY_TRAINER_MON};
static const struct TrainerMonNoItemDefaultMoves sParty_ExpertF[] = {DUMMY_TRAINER_MON};
static const struct TrainerMonNoItemDefaultMoves sParty_RSYoungster[] = {DUMMY_TRAINER_MON};
static const struct TrainerMonNoItemDefaultMoves sParty_RSChampion[] = {DUMMY_TRAINER_MON};
static const struct TrainerMonNoItemDefaultMoves sParty_RSFisherman[] = {DUMMY_TRAINER_MON};
static const struct TrainerMonNoItemDefaultMoves sParty_CyclingTriathleteM[] = {DUMMY_TRAINER_MON};
static const struct TrainerMonNoItemDefaultMoves sParty_CyclingTriathleteF[] = {DUMMY_TRAINER_MON};
static const struct TrainerMonItemCustomMoves sParty_CrownSidney[] = {
    {
        .iv = 250,
        .lvl = 100,
        .species = SPECIES_MIGHTYENA,
        .heldItem = ITEM_QUICK_CLAW,
        .moves = {MOVE_CRUNCH, MOVE_SUPER_FANG, MOVE_YAWN, MOVE_SCARY_FACE},
    },
    {
        .iv = 250,
        .lvl = 100,
        .species = SPECIES_MURKROW,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_SKY_ATTACK, MOVE_PURSUIT, MOVE_STEEL_WING, MOVE_HAZE},
    },
    {
        .iv = 250,
        .lvl = 100,
        .species = SPECIES_SHIFTRY,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_LEAF_BLADE, MOVE_FAINT_ATTACK, MOVE_AERIAL_ACE, MOVE_EXTRASENSORY},
    },
    {
        .iv = 250,
        .lvl = 100,
        .species = SPECIES_CRAWDAUNT,
        .heldItem = ITEM_SCOPE_LENS,
        .moves = {MOVE_CRABHAMMER, MOVE_SWORDS_DANCE, MOVE_CRUNCH, MOVE_SLUDGE_BOMB},
    },
    {
        .iv = 255,
        .lvl = 100,
        .species = SPECIES_ABSOL,
        .heldItem = ITEM_FIGY_BERRY,
        .moves = {MOVE_CRUNCH, MOVE_IRON_TAIL, MOVE_ROCK_SLIDE, MOVE_AERIAL_ACE},
    },
};
static const struct TrainerMonItemCustomMoves sParty_CrownPhoebe[] = {
    {
        .iv = 250,
        .lvl = 100,
        .species = SPECIES_SABLEYE,
        .heldItem = ITEM_SITRUS_BERRY,
        .moves = {MOVE_MOONLIGHT, MOVE_CRUNCH, MOVE_SHADOW_BALL, MOVE_CONFUSE_RAY},
    },
    {
        .iv = 250,
        .lvl = 100,
        .species = SPECIES_BANETTE,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_SHADOW_BALL, MOVE_THUNDERBOLT, MOVE_REVENGE, MOVE_DESTINY_BOND},
    },
    {
        .iv = 250,
        .lvl = 100,
        .species = SPECIES_NINETALES,
        .heldItem = ITEM_WHITE_HERB,
        .moves = {MOVE_OVERHEAT, MOVE_WILL_O_WISP, MOVE_SHADOW_BALL, MOVE_CONFUSE_RAY},
    },
    {
        .iv = 250,
        .lvl = 100,
        .species = SPECIES_MEDICHAM,
        .heldItem = ITEM_SALAC_BERRY,
        .moves = {MOVE_PSYCHIC, MOVE_HI_JUMP_KICK, MOVE_ENDURE, MOVE_REVERSAL},
    },
    {
        .iv = 255,
        .lvl = 100,
        .species = SPECIES_DUSCLOPS,
        .heldItem = ITEM_LEFTOVERS,
        .moves = {MOVE_SHADOW_BALL, MOVE_ICE_BEAM, MOVE_ROCK_SLIDE, MOVE_EARTHQUAKE},
    },
};
static const struct TrainerMonItemCustomMoves sParty_CrownGlacia[] = {
    {
        .iv = 250,
        .lvl = 100,
        .species = SPECIES_GLALIE,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_BLIZZARD, MOVE_WATER_PULSE, MOVE_SHADOW_BALL, MOVE_HAIL},
    },
    {
        .iv = 250,
        .lvl = 100,
        .species = SPECIES_SNEASEL,
        .heldItem = ITEM_SCOPE_LENS,
        .moves = {MOVE_FAINT_ATTACK, MOVE_BLIZZARD, MOVE_SWORDS_DANCE, MOVE_SLASH},
    },
    {
        .iv = 250,
        .lvl = 100,
        .species = SPECIES_CASTFORM,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_WEATHER_BALL, MOVE_HYDRO_PUMP, MOVE_HAIL, MOVE_THUNDERBOLT},
    },
    {
        .iv = 250,
        .lvl = 100,
        .species = SPECIES_PILOSWINE,
        .heldItem = ITEM_CHESTO_BERRY,
        .moves = {MOVE_EARTHQUAKE, MOVE_BLIZZARD, MOVE_ROCK_SLIDE, MOVE_REST},
    },
    {
        .iv = 255,
        .lvl = 100,
        .species = SPECIES_WALREIN,
        .heldItem = ITEM_LEFTOVERS,
        .moves = {MOVE_SURF, MOVE_BLIZZARD, MOVE_HAIL, MOVE_SHEER_COLD},
    },
};
static const struct TrainerMonItemCustomMoves sParty_CrownDrake[] = {
    {
        .iv = 250,
        .lvl = 100,
        .species = SPECIES_FLYGON,
        .heldItem = ITEM_QUICK_CLAW,
        .moves = {MOVE_EARTHQUAKE, MOVE_FLAMETHROWER, MOVE_SIGNAL_BEAM, MOVE_CRUNCH},
    },
    {
        .iv = 250,
        .lvl = 100,
        .species = SPECIES_ALTARIA,
        .heldItem = ITEM_SHARP_BEAK,
        .moves = {MOVE_SKY_ATTACK, MOVE_EARTHQUAKE, MOVE_DRAGON_DANCE, MOVE_DOUBLE_EDGE},
    },
    {
        .iv = 250,
        .lvl = 100,
        .species = SPECIES_HUNTAIL,
        .heldItem = ITEM_PETAYA_BERRY,
        .moves = {MOVE_BODY_SLAM, MOVE_CRUNCH, MOVE_HYDRO_PUMP, MOVE_CONFUSE_RAY},
    },
    {
        .iv = 250,
        .lvl = 100,
        .species = SPECIES_KINGDRA,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_REST, MOVE_SLEEP_TALK, MOVE_SURF, MOVE_DRAGON_BREATH},
    },
    {
        .iv = 255,
        .lvl = 100,
        .species = SPECIES_SALAMENCE,
        .heldItem = ITEM_LEFTOVERS,
        .moves = {MOVE_FLAMETHROWER, MOVE_DRAGON_CLAW, MOVE_ROCK_SLIDE, MOVE_CRUNCH},
    },
};
static const struct TrainerMonItemCustomMoves sParty_CrownSteven[] = {
    {
        .iv = 255,
        .lvl = 100,
        .species = SPECIES_ARMALDO,
        .heldItem = ITEM_SCOPE_LENS,
        .moves = {MOVE_ROCK_BLAST, MOVE_TWINEEDLE, MOVE_FACADE, MOVE_EARTHQUAKE},
    },
    {
        .iv = 255,
        .lvl = 100,
        .species = SPECIES_TYRANITAR,
        .heldItem = ITEM_SALAC_BERRY,
        .moves = {MOVE_EARTHQUAKE, MOVE_ROCK_SLIDE, MOVE_CRUNCH, MOVE_THUNDERBOLT},
    },
    {
        .iv = 255,
        .lvl = 100,
        .species = SPECIES_AERODACTYL,
        .heldItem = ITEM_CHOICE_BAND,
        .moves = {MOVE_ROCK_SLIDE, MOVE_EARTHQUAKE, MOVE_SKY_ATTACK, MOVE_DOUBLE_EDGE},
    },
    {
        .iv = 255,
        .lvl = 100,
        .species = SPECIES_CRADILY,
        .heldItem = ITEM_LEFTOVERS,
        .moves = {MOVE_REST, MOVE_CURSE, MOVE_SLEEP_TALK, MOVE_ANCIENT_POWER},
    },
    {
        .iv = 255,
        .lvl = 100,
        .species = SPECIES_STEELIX,
        .heldItem = ITEM_QUICK_CLAW,
        .moves = {MOVE_EARTHQUAKE, MOVE_IRON_TAIL, MOVE_EXPLOSION, MOVE_CRUNCH},
    },
    {
        .iv = 255,
        .lvl = 100,
        .species = SPECIES_METAGROSS,
        .heldItem = ITEM_LUM_BERRY,
        .moves = {MOVE_EARTHQUAKE, MOVE_PSYCHIC, MOVE_METEOR_MASH, MOVE_FIRE_PUNCH},
    },
};
static const struct TrainerMonNoItemDefaultMoves sParty_ParasolLady[] = {
    {
        .iv = 100,
        .lvl = 60,
        .species = SPECIES_RAPIDASH,
    },
    {
        .iv = 100,
        .lvl = 60,
        .species = SPECIES_MAGMAR,
    },
    {
        .iv = 100,
        .lvl = 61,
        .species = SPECIES_NINETALES,
    },
};
static const struct TrainerMonNoItemDefaultMoves sParty_RSSwimmerF[] = {
    {
        .iv = 100,
        .lvl = 60,
        .species = SPECIES_MISDREAVUS,
    },
    {
        .iv = 100,
        .lvl = 60,
        .species = SPECIES_HAUNTER,
    },
    {
        .iv = 100,
        .lvl = 62,
        .species = SPECIES_GENGAR,
    },
};
static const struct TrainerMonNoItemDefaultMoves sParty_RSPicnicker[] = {
    {
        .iv = 100,
        .lvl = 60,
        .species = SPECIES_KINGLER,
    },
    {
        .iv = 100,
        .lvl = 60,
        .species = SPECIES_SEADRA,
    },
    {
        .iv = 100,
        .lvl = 61,
        .species = SPECIES_LANTURN,
    },
    {
        .iv = 100,
        .lvl = 61,
        .species = SPECIES_OCTILLERY,
    },
};
static const struct TrainerMonNoItemDefaultMoves sParty_RSTwins[] = {
    {
        .iv = 100,
        .lvl = 60,
        .species = SPECIES_SCYTHER,
    },
    {
        .iv = 100,
        .lvl = 60,
        .species = SPECIES_PINSIR,
    },
    {
        .iv = 100,
        .lvl = 61,
        .species = SPECIES_HERACROSS,
    },
};
static const struct TrainerMonNoItemDefaultMoves sParty_RSSailor[] = {
    {
        .iv = 100,
        .lvl = 60,
        .species = SPECIES_PIDGEOT,
    },
    {
        .iv = 100,
        .lvl = 60,
        .species = SPECIES_SKARMORY,
    },
    {
        .iv = 100,
        .lvl = 61,
        .species = SPECIES_NOCTOWL,
    },
    {
        .iv = 100,
        .lvl = 61,
        .species = SPECIES_FEAROW,
    },
};
static const struct TrainerMonNoItemDefaultMoves sParty_BoarderM[] = {
    {
        .iv = 100,
        .lvl = 60,
        .species = SPECIES_MILTANK,
    },
    {
        .iv = 100,
        .lvl = 60,
        .species = SPECIES_TAUROS,
    },
    {
        .iv = 100,
        .lvl = 61,
        .species = SPECIES_DONPHAN,
    },
};
static const struct TrainerMonNoItemDefaultMoves sParty_BoarderF[] = {
    {
        .iv = 100,
        .lvl = 60,
        .species = SPECIES_MAGNETON,
    },
    {
        .iv = 100,
        .lvl = 60,
        .species = SPECIES_ELECTRODE,
    },
    {
        .iv = 100,
        .lvl = 62,
        .species = SPECIES_AMPHAROS,
    },
};
static const struct TrainerMonNoItemDefaultMoves sParty_Collector[] = {
    {
        .iv = 100,
        .lvl = 60,
        .species = SPECIES_DEWGONG,
    },
    {
        .iv = 100,
        .lvl = 60,
        .species = SPECIES_PILOSWINE,
    },
    {
        .iv = 100,
        .lvl = 61,
        .species = SPECIES_JYNX,
    },
    {
        .iv = 100,
        .lvl = 62,
        .species = SPECIES_LAPRAS,
    },
};
static const struct TrainerMonNoItemDefaultMoves sParty_Wally[] = {DUMMY_TRAINER_MON};
static const struct TrainerMonNoItemDefaultMoves sParty_Brendan[] = {DUMMY_TRAINER_MON};
static const struct TrainerMonNoItemDefaultMoves sParty_Brendan2[] = {DUMMY_TRAINER_MON};
static const struct TrainerMonNoItemDefaultMoves sParty_Brendan3[] = {DUMMY_TRAINER_MON};
static const struct TrainerMonNoItemDefaultMoves sParty_May[] = {DUMMY_TRAINER_MON};
static const struct TrainerMonNoItemDefaultMoves sParty_May2[] = {DUMMY_TRAINER_MON};
static const struct TrainerMonNoItemDefaultMoves sParty_May3[] = {DUMMY_TRAINER_MON};
static const struct TrainerMonNoItemDefaultMoves sParty_RSPkmnBreederM[] = {
    {
        .iv = 100,
        .lvl = 60,
        .species = SPECIES_SEADRA,
    },
    {
        .iv = 100,
        .lvl = 61,
        .species = SPECIES_DRAGONAIR,
    },
    {
        .iv = 100,
        .lvl = 62,
        .species = SPECIES_KINGDRA,
    },
};
static const struct TrainerMonItemCustomMoves sParty_NavelMaxieArchie[] = {
    {
        .iv = 255,
        .lvl = 100,
        .species = SPECIES_CAMERUPT,
        .heldItem = ITEM_QUICK_CLAW,
        .moves = {MOVE_ERUPTION, MOVE_EARTHQUAKE, MOVE_HEAT_WAVE, MOVE_ROCK_SLIDE},
    },
    {
        .iv = 255,
        .lvl = 100,
        .species = SPECIES_SHARPEDO,
        .heldItem = ITEM_SALAC_BERRY,
        .moves = {MOVE_EARTHQUAKE, MOVE_CRUNCH, MOVE_SURF, MOVE_FACADE},
    },
    {
        .iv = 255,
        .lvl = 100,
        .species = SPECIES_HOUNDOOM,
        .heldItem = ITEM_WHITE_HERB,
        .moves = {MOVE_SOLAR_BEAM, MOVE_OVERHEAT, MOVE_SUNNY_DAY, MOVE_CRUNCH},
    },
    {
        .iv = 255,
        .lvl = 100,
        .species = SPECIES_GYARADOS,
        .heldItem = ITEM_CHESTO_BERRY,
        .moves = {MOVE_REST, MOVE_EARTHQUAKE, MOVE_THUNDER_WAVE, MOVE_HYDRO_PUMP},
    },
    {
        .iv = 255,
        .lvl = 100,
        .species = SPECIES_ARCANINE,
        .heldItem = ITEM_CHESTO_BERRY,
        .moves = {MOVE_SUNNY_DAY, MOVE_FIRE_BLAST, MOVE_BODY_SLAM, MOVE_REST},
    },
    {
        .iv = 255,
        .lvl = 100,
        .species = SPECIES_WAILORD,
        .heldItem = ITEM_QUICK_CLAW,
        .moves = {MOVE_WATER_SPOUT, MOVE_RAIN_DANCE, MOVE_EARTHQUAKE, MOVE_ICE_BEAM},
    },
};
static const struct TrainerMonNoItemDefaultMoves sParty_RSPkmnRangerM[] = {DUMMY_TRAINER_MON_IV};
static const struct TrainerMonNoItemDefaultMoves sParty_RSPkmnRangerF[] = {DUMMY_TRAINER_MON_IV};
static const struct TrainerMonNoItemDefaultMoves sParty_MagmaLeader[] = {DUMMY_TRAINER_MON};
static const struct TrainerMonNoItemDefaultMoves sParty_MagmaGruntM[] = {DUMMY_TRAINER_MON};
static const struct TrainerMonNoItemDefaultMoves sParty_MagmaGruntF[] = {DUMMY_TRAINER_MON};
static const struct TrainerMonNoItemDefaultMoves sParty_RSLass[] = {DUMMY_TRAINER_MON};
static const struct TrainerMonNoItemDefaultMoves sParty_RSBugCatcher[] = {DUMMY_TRAINER_MON};
static const struct TrainerMonNoItemDefaultMoves sParty_RSHiker[] = {DUMMY_TRAINER_MON};
static const struct TrainerMonNoItemDefaultMoves sParty_RSYoungCouple[] = {DUMMY_TRAINER_MON, DUMMY_TRAINER_MON};
static const struct TrainerMonNoItemDefaultMoves sParty_OldCouple[] = {DUMMY_TRAINER_MON};
static const struct TrainerMonNoItemDefaultMoves sParty_RSSisAndBro[] = {DUMMY_TRAINER_MON};
static const struct TrainerMonNoItemDefaultMoves sParty_AquaAdminMatt[] = {DUMMY_TRAINER_MON};
static const struct TrainerMonNoItemDefaultMoves sParty_AquaAdminShelly[] = {DUMMY_TRAINER_MON};
static const struct TrainerMonNoItemDefaultMoves sParty_MagmaAdminTabitha[] = {DUMMY_TRAINER_MON};
static const struct TrainerMonNoItemDefaultMoves sParty_MagmaAdminCourtney[] = {DUMMY_TRAINER_MON};
static const struct TrainerMonNoItemDefaultMoves sParty_LeaderWattson[] = {DUMMY_TRAINER_MON};
static const struct TrainerMonNoItemDefaultMoves sParty_LeaderFlannery[] = {DUMMY_TRAINER_MON};
static const struct TrainerMonNoItemDefaultMoves sParty_LeaderNorman[] = {DUMMY_TRAINER_MON};
static const struct TrainerMonNoItemDefaultMoves sParty_LeaderWinona[] = {DUMMY_TRAINER_MON};
static const struct TrainerMonNoItemDefaultMoves sParty_LeaderWallace[] = {DUMMY_TRAINER_MON};
static const struct TrainerMonNoItemDefaultMoves sParty_EliteFourGlacia[] = {DUMMY_TRAINER_MON};
static const struct TrainerMonNoItemDefaultMoves sParty_EliteFourDrake[] = {DUMMY_TRAINER_MON};

// Start of actual trainer data
static const struct TrainerMonNoItemDefaultMoves sParty_YoungsterBen[] = {
    {
        .iv = 0,
        .lvl = 11,
        .species = SPECIES_RATTATA,
    },
    {
        .iv = 0,
        .lvl = 11,
        .species = SPECIES_EKANS,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_YoungsterCalvin[] = {
    {
        .iv = 0,
        .lvl = 14,
        .species = SPECIES_SPEAROW,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_YoungsterJosh[] = {
    {
        .iv = 0,
        .lvl = 10,
        .species = SPECIES_RATTATA,
    },
    {
        .iv = 0,
        .lvl = 10,
        .species = SPECIES_SANDSHREW,
    },
    {
        .iv = 0,
        .lvl = 10,
        .species = SPECIES_ZUBAT,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_YoungsterTimmy[] = {
    {
        .iv = 0,
        .lvl = 16,
        .species = SPECIES_EKANS,
    },
    {
        .iv = 0,
        .lvl = 16,
        .species = SPECIES_SANDSHREW,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_YoungsterJoey[] = {
    {
        .iv = 0,
        .lvl = 16,
        .species = SPECIES_RATTATA,
    },
    {
        .iv = 0,
        .lvl = 16,
        .species = SPECIES_SPEAROW,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_YoungsterDan[] = {
    {
        .iv = 0,
        .lvl = 17,
        .species = SPECIES_SLOWPOKE,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_YoungsterChad[] = {
    {
        .iv = 0,
        .lvl = 16,
        .species = SPECIES_EKANS,
    },
    {
        .iv = 0,
        .lvl = 16,
        .species = SPECIES_SANDSHREW,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_YoungsterTyler[] = {
    {
        .iv = 0,
        .lvl = 21,
        .species = SPECIES_NIDORINO,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_YoungsterEddie[] = {
    {
        .iv = 0,
        .lvl = 21,
        .species = SPECIES_EKANS,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_YoungsterDillon[] = {
    {
        .iv = 0,
        .lvl = 19,
        .species = SPECIES_SANDSHREW,
    },
    {
        .iv = 0,
        .lvl = 19,
        .species = SPECIES_ZUBAT,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_YoungsterYasu[] = {
    {
        .iv = 0,
        .lvl = 17,
        .species = SPECIES_RATTATA,
    },
    {
        .iv = 0,
        .lvl = 17,
        .species = SPECIES_RATTATA,
    },
    {
        .iv = 0,
        .lvl = 20,
        .species = SPECIES_RATICATE,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_YoungsterDave[] = {
    {
        .iv = 0,
        .lvl = 18,
        .species = SPECIES_NIDORAN_M,
    },
    {
        .iv = 0,
        .lvl = 18,
        .species = SPECIES_NIDORINO,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_YoungsterBen2[] = {
    {
        .iv = 0,
        .lvl = 17,
        .species = SPECIES_RATTATA,
    },
    {
        .iv = 0,
        .lvl = 17,
        .species = SPECIES_EKANS,
    },
};

// Yellow Legacy's last Viridian Forest Bug Catcher (the port had matched Rick to the Route 24 team, Lv 13)
static const struct TrainerMonNoItemDefaultMoves sParty_BugCatcherRick[] = {
    {
        .iv = 0,
        .lvl = 6,
        .species = SPECIES_CATERPIE,
    },
    {
        .iv = 0,
        .lvl = 6,
        .species = SPECIES_METAPOD,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_BugCatcherDoug[] = {
    {
        .iv = 0,
        .lvl = 7,
        .species = SPECIES_WEEDLE,
    },
    {
        .iv = 0,
        .lvl = 7,
        .species = SPECIES_KAKUNA,
    },
    {
        .iv = 0,
        .lvl = 7,
        .species = SPECIES_WEEDLE,
    },
};

// Yellow Legacy's third Viridian Forest Bug Catcher (was left at FireRed's Lv 9 Weedle)
static const struct TrainerMonNoItemDefaultMoves sParty_BugCatcherSammy[] = {
    {
        .iv = 0,
        .lvl = 8,
        .species = SPECIES_PINSIR,
    },
    {
        .iv = 0,
        .lvl = 9,
        .species = SPECIES_METAPOD,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_BugCatcherColton[] = {
    {
        .iv = 0,
        .lvl = 8,
        .species = SPECIES_METAPOD,
    },
    {
        .iv = 0,
        .lvl = 8,
        .species = SPECIES_KAKUNA,
    },
    {
        .iv = 0,
        .lvl = 10,
        .species = SPECIES_BUTTERFREE,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_BugCatcherGreg[] = {
    {
        .iv = 0,
        .lvl = 9,
        .species = SPECIES_WEEDLE,
    },
    {
        .iv = 0,
        .lvl = 9,
        .species = SPECIES_KAKUNA,
    },
    {
        .iv = 0,
        .lvl = 9,
        .species = SPECIES_CATERPIE,
    },
    {
        .iv = 0,
        .lvl = 9,
        .species = SPECIES_METAPOD,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_BugCatcherJames[] = {
    {
        .iv = 0,
        .lvl = 9,
        .species = SPECIES_METAPOD,
    },
    {
        .iv = 0,
        .lvl = 9,
        .species = SPECIES_PARAS,
    },
    {
        .iv = 0,
        .lvl = 9,
        .species = SPECIES_METAPOD,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_BugCatcherKent[] = {
    {
        .iv = 0,
        .lvl = 10,
        .species = SPECIES_WEEDLE,
    },
    {
        .iv = 0,
        .lvl = 10,
        .species = SPECIES_BEEDRILL,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_BugCatcherRobby[] = {
    {
        .iv = 0,
        .lvl = 10,
        .species = SPECIES_CATERPIE,
    },
    {
        .iv = 0,
        .lvl = 10,
        .species = SPECIES_BUTTERFREE,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_BugCatcherCale[] = {
    {
        .iv = 0,
        .lvl = 9,
        .species = SPECIES_WEEDLE,
    },
    {
        .iv = 0,
        .lvl = 9,
        .species = SPECIES_KAKUNA,
    },
    {
        .iv = 0,
        .lvl = 9,
        .species = SPECIES_CATERPIE,
    },
    {
        .iv = 0,
        .lvl = 9,
        .species = SPECIES_METAPOD,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_BugCatcherKeigo[] = {
    {
        .iv = 0,
        .lvl = 18,
        .species = SPECIES_BUTTERFREE,
    },
    {
        .iv = 0,
        .lvl = 18,
        .species = SPECIES_BEEDRILL,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_BugCatcherElijah[] = {
    {
        .iv = 0,
        .lvl = 18,
        .species = SPECIES_VENONAT,
    },
    {
        .iv = 0,
        .lvl = 18,
        .species = SPECIES_SCYTHER,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_BugCatcher2[] = {
    {
        .iv = 0,
        .lvl = 18,
        .species = SPECIES_METAPOD,
    },
    {
        .iv = 0,
        .lvl = 18,
        .species = SPECIES_CATERPIE,
    },
    {
        .iv = 0,
        .lvl = 18,
        .species = SPECIES_VENONAT,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_BugCatcherBrent[] = {
    {
        .iv = 0,
        .lvl = 23,
        .species = SPECIES_VENONAT,
    },
    {
        .iv = 0,
        .lvl = 23,
        .species = SPECIES_PINSIR,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_BugCatcherConner[] = {
    {
        .iv = 0,
        .lvl = 21,
        .species = SPECIES_BUTTERFREE,
    },
    {
        .iv = 0,
        .lvl = 21,
        .species = SPECIES_BEEDRILL,
    },
    {
        .iv = 0,
        .lvl = 21,
        .species = SPECIES_SCYTHER,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_LassJanice[] = {
    {
        .iv = 0,
        .lvl = 9,
        .species = SPECIES_PIDGEY,
    },
    {
        .iv = 0,
        .lvl = 9,
        .species = SPECIES_PIDGEY,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_LassSally[] = {
    {
        .iv = 0,
        .lvl = 10,
        .species = SPECIES_RATTATA,
    },
    {
        .iv = 0,
        .lvl = 10,
        .species = SPECIES_NIDORAN_F,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_LassRobin[] = {
    {
        .iv = 0,
        .lvl = 14,
        .species = SPECIES_JIGGLYPUFF,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_LassCrissy[] = {
    {
        .iv = 0,
        .lvl = 30,
        .species = SPECIES_PARASECT,
    },
    {
        .iv = 0,
        .lvl = 30,
        .species = SPECIES_GLOOM,
    },
    {
        .iv = 0,
        .lvl = 30,
        .species = SPECIES_PARASECT,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_LassMiriam[] = {
    {
        .iv = 0,
        .lvl = 11,
        .species = SPECIES_ODDISH,
    },
    {
        .iv = 0,
        .lvl = 11,
        .species = SPECIES_BELLSPROUT,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_LassIris[] = {
    {
        .iv = 0,
        .lvl = 14,
        .species = SPECIES_CLEFAIRY,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_LassReli[] = {
    {
        .iv = 0,
        .lvl = 16,
        .species = SPECIES_WIGGLYTUFF,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_LassAli[] = {
    {
        .iv = 0,
        .lvl = 12,
        .species = SPECIES_PIDGEY,
    },
    {
        .iv = 0,
        .lvl = 12,
        .species = SPECIES_ODDISH,
    },
    {
        .iv = 0,
        .lvl = 12,
        .species = SPECIES_BELLSPROUT,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_Lass2[] = {
    {
        .iv = 0,
        .lvl = 16,
        .species = SPECIES_WIGGLYTUFF,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_LassHaley[] = {
    {
        .iv = 0,
        .lvl = 16,
        .species = SPECIES_ODDISH,
    },
    {
        .iv = 0,
        .lvl = 16,
        .species = SPECIES_PIDGEY,
    },
    {
        .iv = 0,
        .lvl = 16,
        .species = SPECIES_ODDISH,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_LassAnn[] = {
    {
        .iv = 0,
        .lvl = 18,
        .species = SPECIES_PIDGEY,
    },
    {
        .iv = 0,
        .lvl = 18,
        .species = SPECIES_NIDORINA,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_LassDawn[] = {
    {
        .iv = 0,
        .lvl = 18,
        .species = SPECIES_RATTATA,
    },
    {
        .iv = 0,
        .lvl = 18,
        .species = SPECIES_PIKACHU,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_LassPaige[] = {
    {
        .iv = 0,
        .lvl = 26,
        .species = SPECIES_WEEPINBELL,
    },
    {
        .iv = 0,
        .lvl = 26,
        .species = SPECIES_NIDORINA,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_LassAndrea[] = {
    {
        .iv = 0,
        .lvl = 27,
        .species = SPECIES_MEOWTH,
    },
    {
        .iv = 0,
        .lvl = 27,
        .species = SPECIES_LICKITUNG,
    },
    {
        .iv = 0,
        .lvl = 27,
        .species = SPECIES_NIDORINA,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_LassMegan[] = {
    {
        .iv = 0,
        .lvl = 19,
        .species = SPECIES_PIDGEY,
    },
    {
        .iv = 0,
        .lvl = 19,
        .species = SPECIES_RATTATA,
    },
    {
        .iv = 0,
        .lvl = 19,
        .species = SPECIES_NIDORAN_M,
    },
    {
        .iv = 0,
        .lvl = 19,
        .species = SPECIES_MEOWTH,
    },
    {
        .iv = 0,
        .lvl = 19,
        .species = SPECIES_PIKACHU,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_LassJulia[] = {
    {
        .iv = 0,
        .lvl = 26,
        .species = SPECIES_CLEFAIRY,
    },
    {
        .iv = 0,
        .lvl = 26,
        .species = SPECIES_CLEFABLE,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_LassKay[] = {
    {
        .iv = 0,
        .lvl = 28,
        .species = SPECIES_GLOOM,
    },
    {
        .iv = 0,
        .lvl = 28,
        .species = SPECIES_WEEPINBELL,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_LassLisa[] = {
    {
        .iv = 0,
        .lvl = 29,
        .species = SPECIES_PARASECT,
    },
    {
        .iv = 0,
        .lvl = 29,
        .species = SPECIES_EXEGGCUTE,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_SailorEdmond[] = {
    {
        .iv = 0,
        .lvl = 19,
        .species = SPECIES_MACHOP,
    },
    {
        .iv = 0,
        .lvl = 19,
        .species = SPECIES_KRABBY,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_SailorTrevor[] = {
    {
        .iv = 0,
        .lvl = 18,
        .species = SPECIES_MACHOP,
    },
    {
        .iv = 0,
        .lvl = 18,
        .species = SPECIES_TENTACOOL,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_SailorLeonard[] = {
    {
        .iv = 0,
        .lvl = 21,
        .species = SPECIES_SHELLDER,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_SailorDuncan[] = {
    {
        .iv = 0,
        .lvl = 18,
        .species = SPECIES_HORSEA,
    },
    {
        .iv = 0,
        .lvl = 18,
        .species = SPECIES_SHELLDER,
    },
    {
        .iv = 0,
        .lvl = 18,
        .species = SPECIES_TENTACOOL,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_SailorHuey[] = {
    {
        .iv = 0,
        .lvl = 19,
        .species = SPECIES_KRABBY,
    },
    {
        .iv = 0,
        .lvl = 19,
        .species = SPECIES_STARYU,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_SailorDylan[] = {
    {
        .iv = 0,
        .lvl = 18,
        .species = SPECIES_HORSEA,
    },
    {
        .iv = 0,
        .lvl = 18,
        .species = SPECIES_STARYU,
    },
    {
        .iv = 0,
        .lvl = 18,
        .species = SPECIES_KRABBY,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_SailorPhillip[] = {
    {
        .iv = 0,
        .lvl = 20,
        .species = SPECIES_MACHOP,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_SailorDwayne[] = {
    {
        .iv = 0,
        .lvl = 21,
        .species = SPECIES_PIKACHU,
    },
    {
        .iv = 0,
        .lvl = 21,
        .species = SPECIES_PIKACHU,
    },
};

static const struct TrainerMonNoItemCustomMoves sParty_CamperLiam[] = {
    {
        .iv = 0,
        .lvl = 10,
        .species = SPECIES_GEODUDE,
        .moves = {MOVE_TACKLE, MOVE_DEFENSE_CURL, MOVE_NONE, MOVE_NONE},
    },
    {
        .iv = 0,
        .lvl = 11,
        .species = SPECIES_SANDSHREW,
        .moves = {MOVE_SCRATCH, MOVE_DEFENSE_CURL, MOVE_SAND_ATTACK, MOVE_NONE},
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_CamperShane[] = {
    {
        .iv = 0,
        .lvl = 15,
        .species = SPECIES_DIGLETT,
    },
    {
        .iv = 0,
        .lvl = 15,
        .species = SPECIES_PSYDUCK,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_CamperEthan[] = {
    {
        .iv = 0,
        .lvl = 18,
        .species = SPECIES_MANKEY,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_CamperRicky[] = {
    {
        .iv = 0,
        .lvl = 20,
        .species = SPECIES_SQUIRTLE,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_CamperJeff[] = {
    {
        .iv = 0,
        .lvl = 17,
        .species = SPECIES_MANKEY,
    },
    {
        .iv = 0,
        .lvl = 17,
        .species = SPECIES_RATICATE,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_Camper2[] = {DUMMY_TRAINER_MON};

static const struct TrainerMonNoItemDefaultMoves sParty_CamperChris[] = {
    {
        .iv = 0,
        .lvl = 21,
        .species = SPECIES_GROWLITHE,
    },
    {
        .iv = 0,
        .lvl = 21,
        .species = SPECIES_CHARMANDER,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_CamperDrew[] = {
    {
        .iv = 0,
        .lvl = 19,
        .species = SPECIES_RATTATA,
    },
    {
        .iv = 0,
        .lvl = 19,
        .species = SPECIES_SANDSHREW,
    },
    {
        .iv = 0,
        .lvl = 19,
        .species = SPECIES_EKANS,
    },
    {
        .iv = 0,
        .lvl = 19,
        .species = SPECIES_SANDSHREW,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_PicnickerDiana[] = {
    {
        .iv = 0,
        .lvl = 19,
        .species = SPECIES_SEEL,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_PicnickerNancy[] = {
    {
        .iv = 0,
        .lvl = 16,
        .species = SPECIES_RATTATA,
    },
    {
        .iv = 0,
        .lvl = 16,
        .species = SPECIES_PIKACHU,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_PicnickerIsabelle[] = {
    {
        .iv = 0,
        .lvl = 16,
        .species = SPECIES_PIDGEY,
    },
    {
        .iv = 0,
        .lvl = 16,
        .species = SPECIES_SPEAROW,
    },
    {
        .iv = 0,
        .lvl = 16,
        .species = SPECIES_PIDGEY,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_PicnickerKelsey[] = {
    {
        .iv = 0,
        .lvl = 15,
        .species = SPECIES_NIDORAN_M,
    },
    {
        .iv = 0,
        .lvl = 15,
        .species = SPECIES_NIDORAN_F,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_PicnickerAlicia[] = {
    {
        .iv = 0,
        .lvl = 21,
        .species = SPECIES_ODDISH,
    },
    {
        .iv = 0,
        .lvl = 21,
        .species = SPECIES_BELLSPROUT,
    },
    {
        .iv = 0,
        .lvl = 21,
        .species = SPECIES_TANGELA,
    },
    {
        .iv = 0,
        .lvl = 21,
        .species = SPECIES_PIDGEOTTO,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_PicnickerCaitlin[] = {
    {
        .iv = 0,
        .lvl = 24,
        .species = SPECIES_MEOWTH,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_PicnickerHeidi[] = {
    {
        .iv = 0,
        .lvl = 20,
        .species = SPECIES_PIKACHU,
    },
    {
        .iv = 0,
        .lvl = 20,
        .species = SPECIES_CLEFAIRY,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_PicnickerCarol[] = {
    {
        .iv = 0,
        .lvl = 26,
        .species = SPECIES_PIDGEOTTO,
    },
    {
        .iv = 0,
        .lvl = 26,
        .species = SPECIES_FARFETCHD,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_PicnickerSofia[] = {
    {
        .iv = 0,
        .lvl = 23,
        .species = SPECIES_JIGGLYPUFF,
    },
    {
        .iv = 0,
        .lvl = 23,
        .species = SPECIES_PIDGEOTTO,
    },
    {
        .iv = 0,
        .lvl = 23,
        .species = SPECIES_MEOWTH,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_PicnickerMartha[] = {
    {
        .iv = 0,
        .lvl = 24,
        .species = SPECIES_GLOOM,
    },
    {
        .iv = 0,
        .lvl = 24,
        .species = SPECIES_IVYSAUR,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_PicnickerTina[] = {
    {
        .iv = 0,
        .lvl = 29,
        .species = SPECIES_BULBASAUR,
    },
    {
        .iv = 0,
        .lvl = 29,
        .species = SPECIES_IVYSAUR,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_PicnickerHannah[] = {
    {
        .iv = 0,
        .lvl = 24,
        .species = SPECIES_PIDGEY,
    },
    {
        .iv = 0,
        .lvl = 24,
        .species = SPECIES_MEOWTH,
    },
    {
        .iv = 0,
        .lvl = 24,
        .species = SPECIES_RATTATA,
    },
    {
        .iv = 0,
        .lvl = 24,
        .species = SPECIES_PIKACHU,
    },
    {
        .iv = 0,
        .lvl = 24,
        .species = SPECIES_MEOWTH,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_PokemaniacMark[] = {
    {
        .iv = 0,
        .lvl = 43,
        .species = SPECIES_MAGMAR,
    },
    {
        .iv = 0,
        .lvl = 43,
        .species = SPECIES_JYNX,
    },
    {
        .iv = 0,
        .lvl = 43,
        .species = SPECIES_LAPRAS,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_PokemaniacHerman[] = {
    {
        .iv = 0,
        .lvl = 27,
        .species = SPECIES_KANGASKHAN,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_PokemaniacCooper[] = {
    {
        .iv = 0,
        .lvl = 23,
        .species = SPECIES_SLOWPOKE,
    },
    {
        .iv = 0,
        .lvl = 23,
        .species = SPECIES_LICKITUNG,
    },
    {
        .iv = 0,
        .lvl = 23,
        .species = SPECIES_SLOWPOKE,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_PokemaniacSteve[] = {
    {
        .iv = 0,
        .lvl = 26,
        .species = SPECIES_CHARMELEON,
    },
    {
        .iv = 0,
        .lvl = 26,
        .species = SPECIES_CUBONE,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_PokemaniacWinston[] = {
    {
        .iv = 30,
        .lvl = 25,
        .species = SPECIES_SLOWPOKE,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_PokemaniacDawson[] = {
    {
        .iv = 0,
        .lvl = 52,
        .species = SPECIES_VENUSAUR,
    },
    {
        .iv = 0,
        .lvl = 52,
        .species = SPECIES_LAPRAS,
    },
    {
        .iv = 0,
        .lvl = 52,
        .species = SPECIES_LICKITUNG,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_PokemaniacAshton[] = {
    {
        .iv = 0,
        .lvl = 25,
        .species = SPECIES_CUBONE,
    },
    {
        .iv = 0,
        .lvl = 25,
        .species = SPECIES_SLOWPOKE,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_SuperNerdJovan[] = {
    {
        .iv = 0,
        .lvl = 11,
        .species = SPECIES_MAGNEMITE,
    },
    {
        .iv = 0,
        .lvl = 11,
        .species = SPECIES_VOLTORB,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_SuperNerdMiguel[] = {
    {
        .iv = 0,
        .lvl = 12,
        .species = SPECIES_GRIMER,
    },
    {
        .iv = 0,
        .lvl = 12,
        .species = SPECIES_VOLTORB,
    },
    {
        .iv = 0,
        .lvl = 12,
        .species = SPECIES_MAGNEMITE,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_SuperNerdAidan[] = {
    {
        .iv = 0,
        .lvl = 26,
        .species = SPECIES_VOLTORB,
    },
    {
        .iv = 0,
        .lvl = 26,
        .species = SPECIES_KOFFING,
    },
    {
        .iv = 0,
        .lvl = 26,
        .species = SPECIES_VOLTORB,
    },
    {
        .iv = 0,
        .lvl = 26,
        .species = SPECIES_MAGNEMITE,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_SuperNerdGlenn[] = {
    {
        .iv = 0,
        .lvl = 27,
        .species = SPECIES_GRIMER,
    },
    {
        .iv = 0,
        .lvl = 27,
        .species = SPECIES_PORYGON,
    },
    {
        .iv = 0,
        .lvl = 27,
        .species = SPECIES_GRIMER,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_SuperNerdLeslie[] = {
    {
        .iv = 0,
        .lvl = 28,
        .species = SPECIES_KOFFING,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_SuperNerd1[] = {
    {
        .iv = 0,
        .lvl = 22,
        .species = SPECIES_KOFFING,
    },
    {
        .iv = 0,
        .lvl = 22,
        .species = SPECIES_MAGNEMITE,
    },
    {
        .iv = 0,
        .lvl = 22,
        .species = SPECIES_WEEZING,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_SuperNerd2[] = {
    {
        .iv = 0,
        .lvl = 20,
        .species = SPECIES_MAGNEMITE,
    },
    {
        .iv = 0,
        .lvl = 20,
        .species = SPECIES_MAGNEMITE,
    },
    {
        .iv = 0,
        .lvl = 20,
        .species = SPECIES_KOFFING,
    },
    {
        .iv = 0,
        .lvl = 20,
        .species = SPECIES_MAGNEMITE,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_SuperNerd3[] = {
    {
        .iv = 0,
        .lvl = 24,
        .species = SPECIES_MAGNEMITE,
    },
    {
        .iv = 0,
        .lvl = 24,
        .species = SPECIES_VOLTORB,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_SuperNerdErik[] = {
    {
        .iv = 0,
        .lvl = 49,
        .species = SPECIES_VULPIX,
    },
    {
        .iv = 0,
        .lvl = 49,
        .species = SPECIES_NINETALES,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_SuperNerdAvery[] = {
    {
        .iv = 0,
        .lvl = 53,
        .species = SPECIES_PONYTA,
    },
    {
        .iv = 0,
        .lvl = 53,
        .species = SPECIES_CHARMELEON,
    },
    {
        .iv = 0,
        .lvl = 53,
        .species = SPECIES_VULPIX,
    },
    {
        .iv = 0,
        .lvl = 53,
        .species = SPECIES_GROWLITHE,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_SuperNerdDerek[] = {
    {
        .iv = 0,
        .lvl = 52,
        .species = SPECIES_RAPIDASH,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_SuperNerdZac[] = {
    {
        .iv = 0,
        .lvl = 50,
        .species = SPECIES_CHARMELEON,
    },
    {
        .iv = 0,
        .lvl = 50,
        .species = SPECIES_FLAREON,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_HikerMarcos[] = {
    {
        .iv = 0,
        .lvl = 10,
        .species = SPECIES_GEODUDE,
    },
    {
        .iv = 0,
        .lvl = 10,
        .species = SPECIES_GEODUDE,
    },
    {
        .iv = 0,
        .lvl = 10,
        .species = SPECIES_ONIX,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_HikerFranklin[] = {
    {
        .iv = 0,
        .lvl = 16,
        .species = SPECIES_MACHOP,
    },
    {
        .iv = 0,
        .lvl = 16,
        .species = SPECIES_GEODUDE,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_HikerNob[] = {
    {
        .iv = 0,
        .lvl = 15,
        .species = SPECIES_GEODUDE,
    },
    {
        .iv = 0,
        .lvl = 15,
        .species = SPECIES_ZUBAT,
    },
    {
        .iv = 0,
        .lvl = 15,
        .species = SPECIES_MACHOP,
    },
    {
        .iv = 0,
        .lvl = 15,
        .species = SPECIES_GEODUDE,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_HikerWayne[] = {
    {
        .iv = 0,
        .lvl = 18,
        .species = SPECIES_ONIX,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_HikerAlan[] = {
    {
        .iv = 0,
        .lvl = 24,
        .species = SPECIES_GEODUDE,
    },
    {
        .iv = 0,
        .lvl = 24,
        .species = SPECIES_ONIX,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_HikerBrice[] = {
    {
        .iv = 0,
        .lvl = 22,
        .species = SPECIES_GEODUDE,
    },
    {
        .iv = 0,
        .lvl = 22,
        .species = SPECIES_MACHOP,
    },
    {
        .iv = 0,
        .lvl = 22,
        .species = SPECIES_GEODUDE,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_HikerClark[] = {
    {
        .iv = 0,
        .lvl = 25,
        .species = SPECIES_ZUBAT,
    },
    {
        .iv = 0,
        .lvl = 25,
        .species = SPECIES_ONIX,
    },
    {
        .iv = 0,
        .lvl = 25,
        .species = SPECIES_GOLBAT,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_HikerTrent[] = {
    {
        .iv = 0,
        .lvl = 27,
        .species = SPECIES_RHYHORN,
    },
    {
        .iv = 0,
        .lvl = 27,
        .species = SPECIES_DUGTRIO,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_HikerDudley[] = {
    {
        .iv = 0,
        .lvl = 24,
        .species = SPECIES_GEODUDE,
    },
    {
        .iv = 0,
        .lvl = 24,
        .species = SPECIES_GEODUDE,
    },
    {
        .iv = 0,
        .lvl = 24,
        .species = SPECIES_GRAVELER,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_HikerAllen[] = {
    {
        .iv = 0,
        .lvl = 26,
        .species = SPECIES_GRAVELER,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_HikerEric[] = {
    {
        .iv = 0,
        .lvl = 23,
        .species = SPECIES_MACHOP,
    },
    {
        .iv = 0,
        .lvl = 23,
        .species = SPECIES_ONIX,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_HikerLenny[] = {
    {
        .iv = 0,
        .lvl = 24,
        .species = SPECIES_MACHOP,
    },
    {
        .iv = 0,
        .lvl = 25,
        .species = SPECIES_MACHOKE,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_HikerOliver[] = {
    {
        .iv = 0,
        .lvl = 24,
        .species = SPECIES_ONIX,
    },
    {
        .iv = 0,
        .lvl = 24,
        .species = SPECIES_SANDSHREW,
    },
    {
        .iv = 0,
        .lvl = 24,
        .species = SPECIES_ONIX,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_HikerLucas[] = {
    {
        .iv = 0,
        .lvl = 24,
        .species = SPECIES_GEODUDE,
    },
    {
        .iv = 0,
        .lvl = 25,
        .species = SPECIES_GRAVELER,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_BikerJared[] = {
    {
        .iv = 0,
        .lvl = 29,
        .species = SPECIES_SHELLDER,
    },
    {
        .iv = 0,
        .lvl = 29,
        .species = SPECIES_WEEZING,
    },
    {
        .iv = 0,
        .lvl = 29,
        .species = SPECIES_CLOYSTER,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_BikerMalik[] = {
    {
        .iv = 0,
        .lvl = 30,
        .species = SPECIES_SANDSLASH,
    },
    {
        .iv = 0,
        .lvl = 30,
        .species = SPECIES_MACHOKE,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_BikerErnest[] = {
    {
        .iv = 0,
        .lvl = 34,
        .species = SPECIES_SANDSLASH,
    },
    {
        .iv = 0,
        .lvl = 34,
        .species = SPECIES_KOFFING,
    },
    {
        .iv = 0,
        .lvl = 34,
        .species = SPECIES_SANDSLASH,
    },
    {
        .iv = 0,
        .lvl = 34,
        .species = SPECIES_GRIMER,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_BikerAlex[] = {
    {
        .iv = 0,
        .lvl = 34,
        .species = SPECIES_KOFFING,
    },
    {
        .iv = 0,
        .lvl = 34,
        .species = SPECIES_GRIMER,
    },
    {
        .iv = 0,
        .lvl = 36,
        .species = SPECIES_WEEZING,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_BikerLao[] = {
    {
        .iv = 0,
        .lvl = 29,
        .species = SPECIES_GRIMER,
    },
    {
        .iv = 0,
        .lvl = 29,
        .species = SPECIES_BEEDRILL,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_Biker1[] = {DUMMY_TRAINER_MON};

static const struct TrainerMonNoItemDefaultMoves sParty_BikerHideo[] = {
    {
        .iv = 0,
        .lvl = 30,
        .species = SPECIES_WEEZING,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_BikerRuben[] = {
    {
        .iv = 0,
        .lvl = 33,
        .species = SPECIES_WEEZING,
    },
    {
        .iv = 0,
        .lvl = 33,
        .species = SPECIES_KOFFING,
    },
    {
        .iv = 0,
        .lvl = 33,
        .species = SPECIES_WEEZING,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_BikerBilly[] = {
    {
        .iv = 0,
        .lvl = 35,
        .species = SPECIES_MUK,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_BikerNikolas[] = {
    {
        .iv = 0,
        .lvl = 32,
        .species = SPECIES_ELECTRODE,
    },
    {
        .iv = 0,
        .lvl = 32,
        .species = SPECIES_MAGNETON,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_BikerJaxon[] = {
    {
        .iv = 0,
        .lvl = 32,
        .species = SPECIES_WEEZING,
    },
    {
        .iv = 0,
        .lvl = 32,
        .species = SPECIES_MUK,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_BikerWilliam[] = {
    {
        .iv = 0,
        .lvl = 30,
        .species = SPECIES_SANDSLASH,
    },
    {
        .iv = 0,
        .lvl = 30,
        .species = SPECIES_KRABBY,
    },
    {
        .iv = 0,
        .lvl = 30,
        .species = SPECIES_KOFFING,
    },
    {
        .iv = 0,
        .lvl = 30,
        .species = SPECIES_KINGLER,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_BikerLukas[] = {
    {
        .iv = 0,
        .lvl = 31,
        .species = SPECIES_BEEDRILL,
    },
    {
        .iv = 0,
        .lvl = 31,
        .species = SPECIES_WEEZING,
    },
    {
        .iv = 0,
        .lvl = 31,
        .species = SPECIES_BEEDRILL,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_BikerIsaac[] = {
    {
        .iv = 0,
        .lvl = 32,
        .species = SPECIES_HITMONCHAN,
    },
    {
        .iv = 0,
        .lvl = 32,
        .species = SPECIES_GRIMER,
    },
    {
        .iv = 0,
        .lvl = 32,
        .species = SPECIES_KOFFING,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_BikerGerald[] = {
    {
        .iv = 0,
        .lvl = 32,
        .species = SPECIES_HITMONLEE,
    },
    {
        .iv = 0,
        .lvl = 32,
        .species = SPECIES_MUK,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_Burglar1[] = {
    {
        .iv = 0,
        .lvl = 29,
        .species = SPECIES_GROWLITHE,
    },
    {
        .iv = 0,
        .lvl = 29,
        .species = SPECIES_VULPIX,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_Burglar2[] = {
    {
        .iv = 0,
        .lvl = 33,
        .species = SPECIES_GROWLITHE,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_Burglar3[] = {
    {
        .iv = 0,
        .lvl = 28,
        .species = SPECIES_VULPIX,
    },
    {
        .iv = 0,
        .lvl = 28,
        .species = SPECIES_CHARMANDER,
    },
    {
        .iv = 0,
        .lvl = 28,
        .species = SPECIES_PONYTA,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_BurglarQuinn[] = {
    {
        .iv = 0,
        .lvl = 48,
        .species = SPECIES_FLAREON,
    },
    {
        .iv = 0,
        .lvl = 48,
        .species = SPECIES_NINETALES,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_BurglarRamon[] = {
    {
        .iv = 0,
        .lvl = 51,
        .species = SPECIES_RAPIDASH,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_BurglarDusty[] = {
    {
        .iv = 0,
        .lvl = 54,
        .species = SPECIES_VULPIX,
    },
    {
        .iv = 0,
        .lvl = 54,
        .species = SPECIES_GROWLITHE,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_BurglarArnie[] = {
    {
        .iv = 0,
        .lvl = 44,
        .species = SPECIES_PRIMEAPE,
    },
    {
        .iv = 0,
        .lvl = 44,
        .species = SPECIES_MAGMAR,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_Burglar4[] = {
    {
        .iv = 0,
        .lvl = 44,
        .species = SPECIES_PRIMEAPE,
    },
    {
        .iv = 0,
        .lvl = 44,
        .species = SPECIES_MAGMAR,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_BurglarSimon[] = {
    {
        .iv = 0,
        .lvl = 43,
        .species = SPECIES_NINETALES,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_BurglarLewis[] = {
    {
        .iv = 0,
        .lvl = 44,
        .species = SPECIES_MACHOKE,
    },
    {
        .iv = 0,
        .lvl = 44,
        .species = SPECIES_RAPIDASH,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_EngineerBaily[] = {
    {
        .iv = 0,
        .lvl = 21,
        .species = SPECIES_VOLTORB,
    },
    {
        .iv = 0,
        .lvl = 21,
        .species = SPECIES_MAGNEMITE,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_EngineerBraxton[] = {
    {
        .iv = 0,
        .lvl = 21,
        .species = SPECIES_MAGNEMITE,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_EngineerBernie[] = {
    {
        .iv = 0,
        .lvl = 18,
        .species = SPECIES_MAGNEMITE,
    },
    {
        .iv = 0,
        .lvl = 18,
        .species = SPECIES_MACHOP,
    },
    {
        .iv = 0,
        .lvl = 18,
        .species = SPECIES_MAGNEMITE,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_FishermanDale[] = {
    {
        .iv = 0,
        .lvl = 18,
        .species = SPECIES_GOLDEEN,
    },
    {
        .iv = 0,
        .lvl = 18,
        .species = SPECIES_TENTACOOL,
    },
    {
        .iv = 0,
        .lvl = 18,
        .species = SPECIES_GOLDEEN,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_FishermanBarny[] = {
    {
        .iv = 0,
        .lvl = 18,
        .species = SPECIES_TENTACOOL,
    },
    {
        .iv = 0,
        .lvl = 18,
        .species = SPECIES_STARYU,
    },
    {
        .iv = 0,
        .lvl = 18,
        .species = SPECIES_SHELLDER,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_FishermanNed[] = {
    {
        .iv = 0,
        .lvl = 25,
        .species = SPECIES_GOLDEEN,
    },
    {
        .iv = 0,
        .lvl = 25,
        .species = SPECIES_POLIWAG,
    },
    {
        .iv = 0,
        .lvl = 25,
        .species = SPECIES_GOLDEEN,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_FishermanChip[] = {
    {
        .iv = 0,
        .lvl = 26,
        .species = SPECIES_TENTACOOL,
    },
    {
        .iv = 0,
        .lvl = 26,
        .species = SPECIES_GOLDEEN,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_FishermanHank[] = {
    {
        .iv = 0,
        .lvl = 28,
        .species = SPECIES_SEAKING,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_FishermanElliot[] = {
    {
        .iv = 0,
        .lvl = 24,
        .species = SPECIES_POLIWAG,
    },
    {
        .iv = 0,
        .lvl = 24,
        .species = SPECIES_SHELLDER,
    },
    {
        .iv = 0,
        .lvl = 24,
        .species = SPECIES_GOLDEEN,
    },
    {
        .iv = 0,
        .lvl = 24,
        .species = SPECIES_HORSEA,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_FishermanRonald[] = {
    {
        .iv = 0,
        .lvl = 40,
        .species = SPECIES_SEAKING,
    },
    {
        .iv = 0,
        .lvl = 40,
        .species = SPECIES_GOLDEEN,
    },
    {
        .iv = 0,
        .lvl = 40,
        .species = SPECIES_SEAKING,
    },
    {
        .iv = 0,
        .lvl = 40,
        .species = SPECIES_SEAKING,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_FishermanClaude[] = {
    {
        .iv = 0,
        .lvl = 41,
        .species = SPECIES_SHELLDER,
    },
    {
        .iv = 0,
        .lvl = 41,
        .species = SPECIES_CLOYSTER,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_FishermanWade[] = {
    {
        .iv = 0,
        .lvl = 30,
        .species = SPECIES_MAGIKARP,
    },
    {
        .iv = 0,
        .lvl = 38,
        .species = SPECIES_GYARADOS,
    },
    {
        .iv = 0,
        .lvl = 38,
        .species = SPECIES_GYARADOS,
    },
    {
        .iv = 0,
        .lvl = 38,
        .species = SPECIES_GYARADOS,
    },
    {
        .iv = 0,
        .lvl = 38,
        .species = SPECIES_GYARADOS,
    },
    {
        .iv = 0,
        .lvl = 40,
        .species = SPECIES_GYARADOS,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_FishermanNolan[] = {
    {
        .iv = 0,
        .lvl = 40,
        .species = SPECIES_SEAKING,
    },
    {
        .iv = 0,
        .lvl = 40,
        .species = SPECIES_TENTACRUEL,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_FishermanAndrew[] = {
    {
        .iv = 0,
        .lvl = 27,
        .species = SPECIES_MAGIKARP,
    },
    {
        .iv = 0,
        .lvl = 27,
        .species = SPECIES_MAGIKARP,
    },
    {
        .iv = 0,
        .lvl = 32,
        .species = SPECIES_GYARADOS,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_SwimmerMaleLuis[] = {
    {
        .iv = 0,
        .lvl = 16,
        .species = SPECIES_HORSEA,
    },
    {
        .iv = 0,
        .lvl = 16,
        .species = SPECIES_SHELLDER,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_SwimmerMaleRichard[] = {
    {
        .iv = 0,
        .lvl = 30,
        .species = SPECIES_TENTACOOL,
    },
    {
        .iv = 0,
        .lvl = 30,
        .species = SPECIES_SHELLDER,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_SwimmerMaleReece[] = {
    {
        .iv = 0,
        .lvl = 29,
        .species = SPECIES_GOLDEEN,
    },
    {
        .iv = 0,
        .lvl = 29,
        .species = SPECIES_HORSEA,
    },
    {
        .iv = 0,
        .lvl = 29,
        .species = SPECIES_STARYU,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_SwimmerMaleMatthew[] = {
    {
        .iv = 0,
        .lvl = 30,
        .species = SPECIES_POLIWAG,
    },
    {
        .iv = 0,
        .lvl = 30,
        .species = SPECIES_POLIWHIRL,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_SwimmerMaleDouglas[] = {
    {
        .iv = 0,
        .lvl = 27,
        .species = SPECIES_HORSEA,
    },
    {
        .iv = 0,
        .lvl = 27,
        .species = SPECIES_TENTACOOL,
    },
    {
        .iv = 0,
        .lvl = 27,
        .species = SPECIES_TENTACOOL,
    },
    {
        .iv = 0,
        .lvl = 27,
        .species = SPECIES_GOLDEEN,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_SwimmerMaleDavid[] = {
    {
        .iv = 0,
        .lvl = 29,
        .species = SPECIES_GOLDEEN,
    },
    {
        .iv = 0,
        .lvl = 29,
        .species = SPECIES_SHELLDER,
    },
    {
        .iv = 0,
        .lvl = 29,
        .species = SPECIES_SEAKING,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_SwimmerMaleTony[] = {
    {
        .iv = 0,
        .lvl = 30,
        .species = SPECIES_HORSEA,
    },
    {
        .iv = 0,
        .lvl = 30,
        .species = SPECIES_HORSEA,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_SwimmerMaleAxle[] = {
    {
        .iv = 0,
        .lvl = 27,
        .species = SPECIES_TENTACOOL,
    },
    {
        .iv = 0,
        .lvl = 27,
        .species = SPECIES_TENTACOOL,
    },
    {
        .iv = 0,
        .lvl = 27,
        .species = SPECIES_STARYU,
    },
    {
        .iv = 0,
        .lvl = 27,
        .species = SPECIES_HORSEA,
    },
    {
        .iv = 0,
        .lvl = 27,
        .species = SPECIES_TENTACRUEL,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_SwimmerMaleBarry[] = {
    {
        .iv = 0,
        .lvl = 31,
        .species = SPECIES_SHELLDER,
    },
    {
        .iv = 0,
        .lvl = 31,
        .species = SPECIES_CLOYSTER,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_SwimmerMaleDean[] = {
    {
        .iv = 0,
        .lvl = 35,
        .species = SPECIES_STARYU,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_SwimmerMaleDarrin[] = {
    {
        .iv = 0,
        .lvl = 28,
        .species = SPECIES_HORSEA,
    },
    {
        .iv = 0,
        .lvl = 28,
        .species = SPECIES_HORSEA,
    },
    {
        .iv = 0,
        .lvl = 28,
        .species = SPECIES_SEADRA,
    },
    {
        .iv = 0,
        .lvl = 28,
        .species = SPECIES_HORSEA,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_SwimmerMaleSpencer[] = {
    {
        .iv = 0,
        .lvl = 33,
        .species = SPECIES_SEADRA,
    },
    {
        .iv = 0,
        .lvl = 33,
        .species = SPECIES_TENTACRUEL,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_SwimmerMaleJack[] = {
    {
        .iv = 0,
        .lvl = 37,
        .species = SPECIES_STARMIE,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_SwimmerMaleJerome[] = {
    {
        .iv = 0,
        .lvl = 33,
        .species = SPECIES_STARYU,
    },
    {
        .iv = 0,
        .lvl = 33,
        .species = SPECIES_WARTORTLE,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_SwimmerMaleRoland[] = {
    {
        .iv = 0,
        .lvl = 32,
        .species = SPECIES_POLIWHIRL,
    },
    {
        .iv = 0,
        .lvl = 32,
        .species = SPECIES_TENTACOOL,
    },
    {
        .iv = 0,
        .lvl = 32,
        .species = SPECIES_SEADRA,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_CueBallKoji[] = {
    {
        .iv = 0,
        .lvl = 28,
        .species = SPECIES_MACHOP,
    },
    {
        .iv = 0,
        .lvl = 28,
        .species = SPECIES_WIGGLYTUFF,
    },
    {
        .iv = 0,
        .lvl = 28,
        .species = SPECIES_MACHOP,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_CueBallLuke[] = {
    {
        .iv = 0,
        .lvl = 29,
        .species = SPECIES_MANKEY,
    },
    {
        .iv = 0,
        .lvl = 29,
        .species = SPECIES_MACHOP,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_CueBallCamron[] = {
    {
        .iv = 0,
        .lvl = 29,
        .species = SPECIES_MANKEY,
    },
    {
        .iv = 0,
        .lvl = 29,
        .species = SPECIES_MACHOP,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_CueBallRaul[] = {
    {
        .iv = 0,
        .lvl = 31,
        .species = SPECIES_PRIMEAPE,
    },
    {
        .iv = 0,
        .lvl = 31,
        .species = SPECIES_WIGGLYTUFF,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_CueBallIsaiah[] = {
    {
        .iv = 0,
        .lvl = 29,
        .species = SPECIES_MACHOP,
    },
    {
        .iv = 0,
        .lvl = 29,
        .species = SPECIES_MACHAMP,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_CueBallZeek[] = {
    {
        .iv = 0,
        .lvl = 34,
        .species = SPECIES_MACHOKE,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_CueBallJamal[] = {
    {
        .iv = 0,
        .lvl = 26,
        .species = SPECIES_MANKEY,
    },
    {
        .iv = 0,
        .lvl = 26,
        .species = SPECIES_MANKEY,
    },
    {
        .iv = 0,
        .lvl = 26,
        .species = SPECIES_MACHAMP,
    },
    {
        .iv = 0,
        .lvl = 26,
        .species = SPECIES_MACHOP,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_CueBallCorey[] = {
    {
        .iv = 0,
        .lvl = 32,
        .species = SPECIES_PRIMEAPE,
    },
    {
        .iv = 0,
        .lvl = 32,
        .species = SPECIES_MACHOKE,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_CueBallChase[] = {
    {
        .iv = 0,
        .lvl = 42,
        .species = SPECIES_CLOYSTER,
    },
    {
        .iv = 0,
        .lvl = 42,
        .species = SPECIES_RHYDON,
    },
    {
        .iv = 0,
        .lvl = 42,
        .species = SPECIES_TENTACRUEL,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_GamerHugo[] = {
    {
        .iv = 0,
        .lvl = 18,
        .species = SPECIES_POLIWAG,
    },
    {
        .iv = 0,
        .lvl = 18,
        .species = SPECIES_HORSEA,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_GamerJasper[] = {
    {
        .iv = 0,
        .lvl = 18,
        .species = SPECIES_BELLSPROUT,
    },
    {
        .iv = 0,
        .lvl = 18,
        .species = SPECIES_ODDISH,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_GamerDirk[] = {
    {
        .iv = 0,
        .lvl = 18,
        .species = SPECIES_VOLTORB,
    },
    {
        .iv = 0,
        .lvl = 18,
        .species = SPECIES_MAGNEMITE,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_GamerDarian[] = {
    {
        .iv = 0,
        .lvl = 18,
        .species = SPECIES_GROWLITHE,
    },
    {
        .iv = 0,
        .lvl = 18,
        .species = SPECIES_VULPIX,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_GamerStan[] = {
    {
        .iv = 0,
        .lvl = 22,
        .species = SPECIES_POLIWAG,
    },
    {
        .iv = 0,
        .lvl = 22,
        .species = SPECIES_POLIWAG,
    },
    {
        .iv = 0,
        .lvl = 22,
        .species = SPECIES_POLIWHIRL,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_Gamer1[] = {DUMMY_TRAINER_MON};

static const struct TrainerMonNoItemDefaultMoves sParty_GamerRich[] = {
    {
        .iv = 0,
        .lvl = 24,
        .species = SPECIES_GROWLITHE,
    },
    {
        .iv = 0,
        .lvl = 24,
        .species = SPECIES_VULPIX,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_BeautyBridget[] = {
    {
        .iv = 0,
        .lvl = 29,
        .species = SPECIES_TANGELA,
    },
    {
        .iv = 0,
        .lvl = 29,
        .species = SPECIES_WEEPINBELL,
    },
    {
        .iv = 0,
        .lvl = 29,
        .species = SPECIES_EXEGGCUTE,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_BeautyTamia[] = {
    {
        .iv = 0,
        .lvl = 30,
        .species = SPECIES_TANGELA,
    },
    {
        .iv = 0,
        .lvl = 30,
        .species = SPECIES_IVYSAUR,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_BeautyLori[] = {
    {
        .iv = 0,
        .lvl = 32,
        .species = SPECIES_VICTREEBEL,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_BeautyLola[] = {
    {
        .iv = 0,
        .lvl = 27,
        .species = SPECIES_RATTATA,
    },
    {
        .iv = 0,
        .lvl = 27,
        .species = SPECIES_PIKACHU,
    },
    {
        .iv = 0,
        .lvl = 27,
        .species = SPECIES_RATTATA,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_BeautySheila[] = {
    {
        .iv = 0,
        .lvl = 30,
        .species = SPECIES_CLEFAIRY,
    },
    {
        .iv = 0,
        .lvl = 30,
        .species = SPECIES_PERSIAN,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_SwimmerFemaleTiffany[] = {
    {
        .iv = 0,
        .lvl = 35,
        .species = SPECIES_SEAKING,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_SwimmerFemaleNora[] = {
    {
        .iv = 0,
        .lvl = 30,
        .species = SPECIES_SHELLDER,
    },
    {
        .iv = 0,
        .lvl = 30,
        .species = SPECIES_SHELLDER,
    },
    {
        .iv = 0,
        .lvl = 30,
        .species = SPECIES_CLOYSTER,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_SwimmerFemaleMelissa[] = {
    {
        .iv = 0,
        .lvl = 31,
        .species = SPECIES_POLIWAG,
    },
    {
        .iv = 0,
        .lvl = 31,
        .species = SPECIES_SEAKING,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_BeautyGrace[] = {
    {
        .iv = 0,
        .lvl = 35,
        .species = SPECIES_GOLDUCK,
    },
    {
        .iv = 0,
        .lvl = 35,
        .species = SPECIES_WIGGLYTUFF,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_BeautyOlivia[] = {
    {
        .iv = 0,
        .lvl = 35,
        .species = SPECIES_IVYSAUR,
    },
    {
        .iv = 0,
        .lvl = 35,
        .species = SPECIES_TANGELA,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_BeautyLauren[] = {
    {
        .iv = 0,
        .lvl = 33,
        .species = SPECIES_WEEPINBELL,
    },
    {
        .iv = 0,
        .lvl = 33,
        .species = SPECIES_BELLSPROUT,
    },
    {
        .iv = 0,
        .lvl = 33,
        .species = SPECIES_WEEPINBELL,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_SwimmerFemaleAnya[] = {
    {
        .iv = 0,
        .lvl = 27,
        .species = SPECIES_POLIWAG,
    },
    {
        .iv = 0,
        .lvl = 27,
        .species = SPECIES_GOLDEEN,
    },
    {
        .iv = 0,
        .lvl = 27,
        .species = SPECIES_SEAKING,
    },
    {
        .iv = 0,
        .lvl = 27,
        .species = SPECIES_GOLDEEN,
    },
    {
        .iv = 0,
        .lvl = 27,
        .species = SPECIES_POLIWAG,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_SwimmerFemaleAlice[] = {
    {
        .iv = 0,
        .lvl = 30,
        .species = SPECIES_GOLDEEN,
    },
    {
        .iv = 0,
        .lvl = 30,
        .species = SPECIES_SEAKING,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_SwimmerFemaleConnie[] = {
    {
        .iv = 0,
        .lvl = 29,
        .species = SPECIES_STARYU,
    },
    {
        .iv = 0,
        .lvl = 29,
        .species = SPECIES_STARYU,
    },
    {
        .iv = 0,
        .lvl = 29,
        .species = SPECIES_STARYU,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_SwimmerFemaleShirley[] = {
    {
        .iv = 0,
        .lvl = 30,
        .species = SPECIES_SEADRA,
    },
    {
        .iv = 0,
        .lvl = 30,
        .species = SPECIES_HORSEA,
    },
    {
        .iv = 0,
        .lvl = 30,
        .species = SPECIES_SEADRA,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_PsychicJohan[] = {
    {
        .iv = 0,
        .lvl = 42,
        .species = SPECIES_KADABRA,
    },
    {
        .iv = 0,
        .lvl = 42,
        .species = SPECIES_SLOWBRO,
    },
    {
        .iv = 0,
        .lvl = 42,
        .species = SPECIES_HYPNO,
    },
    {
        .iv = 0,
        .lvl = 42,
        .species = SPECIES_KADABRA,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_PsychicTyron[] = {
    {
        .iv = 0,
        .lvl = 43,
        .species = SPECIES_MR_MIME,
    },
    {
        .iv = 0,
        .lvl = 43,
        .species = SPECIES_KADABRA,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_PsychicCameron[] = {
    {
        .iv = 0,
        .lvl = 41,
        .species = SPECIES_VENOMOTH,
    },
    {
        .iv = 0,
        .lvl = 41,
        .species = SPECIES_JYNX,
    },
    {
        .iv = 0,
        .lvl = 41,
        .species = SPECIES_SLOWBRO,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_PsychicPreston[] = {
    {
        .iv = 0,
        .lvl = 45,
        .species = SPECIES_STARMIE,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_RockerRandall[] = {
    {
        .iv = 0,
        .lvl = 20,
        .species = SPECIES_VOLTORB,
    },
    {
        .iv = 0,
        .lvl = 20,
        .species = SPECIES_MAGNEMITE,
    },
    {
        .iv = 0,
        .lvl = 20,
        .species = SPECIES_VOLTORB,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_RockerLuca[] = {
    {
        .iv = 0,
        .lvl = 29,
        .species = SPECIES_VOLTORB,
    },
    {
        .iv = 0,
        .lvl = 29,
        .species = SPECIES_ELECTRODE,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_JugglerDalton[] = {
    {
        .iv = 0,
        .lvl = 37,
        .species = SPECIES_KADABRA,
    },
    {
        .iv = 0,
        .lvl = 37,
        .species = SPECIES_MR_MIME,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_JugglerNelson[] = {
    {
        .iv = 0,
        .lvl = 51,
        .species = SPECIES_POLIWRATH,
    },
    {
        .iv = 0,
        .lvl = 51,
        .species = SPECIES_RHYDON,
    },
    {
        .iv = 0,
        .lvl = 51,
        .species = SPECIES_FLAREON,
    },
    {
        .iv = 0,
        .lvl = 51,
        .species = SPECIES_JOLTEON,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_JugglerKirk[] = {
    {
        .iv = 0,
        .lvl = 34,
        .species = SPECIES_BEEDRILL,
    },
    {
        .iv = 0,
        .lvl = 34,
        .species = SPECIES_NIDOKING,
    },
    {
        .iv = 0,
        .lvl = 34,
        .species = SPECIES_GOLBAT,
    },
    {
        .iv = 0,
        .lvl = 34,
        .species = SPECIES_HAUNTER,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_JugglerShawn[] = {
    {
        .iv = 0,
        .lvl = 37,
        .species = SPECIES_TENTACRUEL,
    },
    {
        .iv = 0,
        .lvl = 37,
        .species = SPECIES_MUK,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_JugglerGregory[] = {
    {
        .iv = 0,
        .lvl = 53,
        .species = SPECIES_OMASTAR,
    },
    {
        .iv = 0,
        .lvl = 53,
        .species = SPECIES_ALAKAZAM,
    },
    {
        .iv = 0,
        .lvl = 53,
        .species = SPECIES_RAICHU,
    },
    {
        .iv = 0,
        .lvl = 53,
        .species = SPECIES_MR_MIME,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_JugglerEdward[] = {
    {
        .iv = 0,
        .lvl = 54,
        .species = SPECIES_SPINDA,
    },
    {
        .iv = 0,
        .lvl = 55,
        .species = SPECIES_GRUMPIG,
    },
    {
        .iv = 0,
        .lvl = 54,
        .species = SPECIES_MR_MIME,
    },
    {
        .iv = 0,
        .lvl = 57,
        .species = SPECIES_FORRETRESS,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_JugglerKayden[] = {
    {
        .iv = 0,
        .lvl = 40,
        .species = SPECIES_HYPNO,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_JugglerNate[] = {
    {
        .iv = 0,
        .lvl = 36,
        .species = SPECIES_WEEZING,
    },
    {
        .iv = 0,
        .lvl = 36,
        .species = SPECIES_HYPNO,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_TamerPhil[] = {
    {
        .iv = 0,
        .lvl = 36,
        .species = SPECIES_SANDSLASH,
    },
    {
        .iv = 0,
        .lvl = 36,
        .species = SPECIES_ARBOK,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_TamerEdgar[] = {
    {
        .iv = 0,
        .lvl = 35,
        .species = SPECIES_ARBOK,
    },
    {
        .iv = 0,
        .lvl = 35,
        .species = SPECIES_NIDOQUEEN,
    },
    {
        .iv = 0,
        .lvl = 35,
        .species = SPECIES_ARBOK,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_TamerJason[] = {
    {
        .iv = 0,
        .lvl = 55,
        .species = SPECIES_RHYHORN,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_TamerCole[] = {
    {
        .iv = 0,
        .lvl = 53,
        .species = SPECIES_ARBOK,
    },
    {
        .iv = 0,
        .lvl = 53,
        .species = SPECIES_TAUROS,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_TamerVincent[] = {
    {
        .iv = 0,
        .lvl = 53,
        .species = SPECIES_TANGELA,
    },
    {
        .iv = 0,
        .lvl = 53,
        .species = SPECIES_SANDSLASH,
    },
    {
        .iv = 0,
        .lvl = 53,
        .species = SPECIES_LICKITUNG,
    },
    {
        .iv = 0,
        .lvl = 53,
        .species = SPECIES_ARBOK,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_TamerJohn[] = {
    {
        .iv = 40,
        .lvl = 42,
        .species = SPECIES_RHYHORN,
    },
    {
        .iv = 40,
        .lvl = 42,
        .species = SPECIES_PRIMEAPE,
    },
    {
        .iv = 40,
        .lvl = 42,
        .species = SPECIES_ARBOK,
    },
    {
        .iv = 40,
        .lvl = 42,
        .species = SPECIES_TAUROS,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_BirdKeeperSebastian[] = {
    {
        .iv = 0,
        .lvl = 32,
        .species = SPECIES_FEAROW,
    },
    {
        .iv = 0,
        .lvl = 32,
        .species = SPECIES_PIDGEOTTO,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_BirdKeeperPerry[] = {
    {
        .iv = 0,
        .lvl = 28,
        .species = SPECIES_SPEAROW,
    },
    {
        .iv = 0,
        .lvl = 28,
        .species = SPECIES_DODUO,
    },
    {
        .iv = 0,
        .lvl = 28,
        .species = SPECIES_PIDGEY,
    },
    {
        .iv = 0,
        .lvl = 28,
        .species = SPECIES_SPEAROW,
    },
    {
        .iv = 0,
        .lvl = 28,
        .species = SPECIES_SPEAROW,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_BirdKeeperRobert[] = {
    {
        .iv = 0,
        .lvl = 30,
        .species = SPECIES_PIDGEOTTO,
    },
    {
        .iv = 0,
        .lvl = 30,
        .species = SPECIES_FEAROW,
    },
    {
        .iv = 0,
        .lvl = 30,
        .species = SPECIES_PIDGEOTTO,
    },
    {
        .iv = 0,
        .lvl = 30,
        .species = SPECIES_FEAROW,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_BirdKeeperDonald[] = {
    {
        .iv = 0,
        .lvl = 33,
        .species = SPECIES_FARFETCHD,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_BirdKeeperBenny[] = {
    {
        .iv = 0,
        .lvl = 31,
        .species = SPECIES_DODRIO,
    },
    {
        .iv = 0,
        .lvl = 31,
        .species = SPECIES_FEAROW,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_BirdKeeperEdwin[] = {
    {
        .iv = 0,
        .lvl = 35,
        .species = SPECIES_PIDGEOTTO,
    },
    {
        .iv = 0,
        .lvl = 35,
        .species = SPECIES_FARFETCHD,
    },
    {
        .iv = 0,
        .lvl = 35,
        .species = SPECIES_DODRIO,
    },
    {
        .iv = 0,
        .lvl = 35,
        .species = SPECIES_PIDGEOTTO,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_BirdKeeperChester[] = {
    {
        .iv = 0,
        .lvl = 36,
        .species = SPECIES_DODRIO,
    },
    {
        .iv = 0,
        .lvl = 36,
        .species = SPECIES_PIDGEOT,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_BirdKeeperWilton[] = {
    {
        .iv = 0,
        .lvl = 34,
        .species = SPECIES_PIDGEOTTO,
    },
    {
        .iv = 0,
        .lvl = 34,
        .species = SPECIES_FEAROW,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_BirdKeeperRamiro[] = {
    {
        .iv = 0,
        .lvl = 36,
        .species = SPECIES_DODRIO,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_BirdKeeperJacob[] = {
    {
        .iv = 0,
        .lvl = 32,
        .species = SPECIES_FARFETCHD,
    },
    {
        .iv = 0,
        .lvl = 32,
        .species = SPECIES_DODUO,
    },
    {
        .iv = 0,
        .lvl = 32,
        .species = SPECIES_FEAROW,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_BirdKeeperRoger[] = {
    {
        .iv = 0,
        .lvl = 41,
        .species = SPECIES_FEAROW,
    },
    {
        .iv = 0,
        .lvl = 41,
        .species = SPECIES_FEAROW,
    },
    {
        .iv = 0,
        .lvl = 41,
        .species = SPECIES_PIDGEOT,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_BirdKeeperReed[] = {
    {
        .iv = 0,
        .lvl = 39,
        .species = SPECIES_PIDGEOTTO,
    },
    {
        .iv = 0,
        .lvl = 39,
        .species = SPECIES_PIDGEOTTO,
    },
    {
        .iv = 0,
        .lvl = 39,
        .species = SPECIES_PIDGEY,
    },
    {
        .iv = 0,
        .lvl = 39,
        .species = SPECIES_PIDGEOTTO,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_BirdKeeperKeith[] = {
    {
        .iv = 0,
        .lvl = 42,
        .species = SPECIES_FARFETCHD,
    },
    {
        .iv = 0,
        .lvl = 42,
        .species = SPECIES_FEAROW,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_BirdKeeperCarter[] = {
    {
        .iv = 0,
        .lvl = 33,
        .species = SPECIES_PIDGEY,
    },
    {
        .iv = 0,
        .lvl = 33,
        .species = SPECIES_DODUO,
    },
    {
        .iv = 0,
        .lvl = 33,
        .species = SPECIES_PIDGEOTTO,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_BirdKeeperMitch[] = {
    {
        .iv = 0,
        .lvl = 31,
        .species = SPECIES_FARFETCHD,
    },
    {
        .iv = 0,
        .lvl = 31,
        .species = SPECIES_SPEAROW,
    },
    {
        .iv = 0,
        .lvl = 31,
        .species = SPECIES_PIDGEY,
    },
    {
        .iv = 0,
        .lvl = 31,
        .species = SPECIES_FEAROW,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_BirdKeeperBeck[] = {
    {
        .iv = 0,
        .lvl = 34,
        .species = SPECIES_FEAROW,
    },
    {
        .iv = 0,
        .lvl = 34,
        .species = SPECIES_PIDGEOTTO,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_BirdKeeperMarlon[] = {
    {
        .iv = 0,
        .lvl = 32,
        .species = SPECIES_PIDGEOTTO,
    },
    {
        .iv = 0,
        .lvl = 32,
        .species = SPECIES_DODUO,
    },
    {
        .iv = 0,
        .lvl = 32,
        .species = SPECIES_FEAROW,
    },
};

static const struct TrainerMonItemDefaultMoves sParty_BlackBeltKoichi[] = {
    {
        .iv = 100,
        .lvl = 37,
        .species = SPECIES_HITMONLEE,
        .heldItem = ITEM_BLACK_BELT,
    },
    {
        .iv = 100,
        .lvl = 37,
        .species = SPECIES_HITMONCHAN,
        .heldItem = ITEM_BLACK_BELT,
    },
};

static const struct TrainerMonItemDefaultMoves sParty_BlackBeltMike[] = {
    {
        .iv = 100,
        .lvl = 31,
        .species = SPECIES_MANKEY,
        .heldItem = ITEM_BLACK_BELT,
    },
    {
        .iv = 100,
        .lvl = 31,
        .species = SPECIES_MANKEY,
        .heldItem = ITEM_BLACK_BELT,
    },
    {
        .iv = 100,
        .lvl = 31,
        .species = SPECIES_PRIMEAPE,
        .heldItem = ITEM_BLACK_BELT,
    },
};

static const struct TrainerMonItemDefaultMoves sParty_BlackBeltHideki[] = {
    {
        .iv = 100,
        .lvl = 32,
        .species = SPECIES_MACHOP,
        .heldItem = ITEM_BLACK_BELT,
    },
    {
        .iv = 100,
        .lvl = 32,
        .species = SPECIES_MACHOKE,
        .heldItem = ITEM_BLACK_BELT,
    },
};

static const struct TrainerMonItemDefaultMoves sParty_BlackBeltAaron[] = {
    {
        .iv = 100,
        .lvl = 36,
        .species = SPECIES_PRIMEAPE,
        .heldItem = ITEM_BLACK_BELT,
    },
};

static const struct TrainerMonItemDefaultMoves sParty_BlackBeltHitoshi[] = {
    {
        .iv = 100,
        .lvl = 31,
        .species = SPECIES_MACHOP,
        .heldItem = ITEM_BLACK_BELT,
    },
    {
        .iv = 100,
        .lvl = 31,
        .species = SPECIES_MANKEY,
        .heldItem = ITEM_BLACK_BELT,
    },
    {
        .iv = 100,
        .lvl = 31,
        .species = SPECIES_PRIMEAPE,
        .heldItem = ITEM_BLACK_BELT,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_BlackBeltAtsushi[] = {
    {
        .iv = 0,
        .lvl = 52,
        .species = SPECIES_POLIWRATH,
    },
    {
        .iv = 0,
        .lvl = 52,
        .species = SPECIES_MACHOKE,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_BlackBeltKiyo[] = {
    {
        .iv = 0,
        .lvl = 53,
        .species = SPECIES_MACHOKE,
    },
    {
        .iv = 0,
        .lvl = 53,
        .species = SPECIES_HITMONLEE,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_BlackBeltTakashi[] = {
    {
        .iv = 0,
        .lvl = 51,
        .species = SPECIES_HITMONLEE,
    },
    {
        .iv = 0,
        .lvl = 51,
        .species = SPECIES_HITMONCHAN,
    },
    {
        .iv = 0,
        .lvl = 51,
        .species = SPECIES_MACHOKE,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_BlackBeltDaisuke[] = {
    {
        .iv = 0,
        .lvl = 52,
        .species = SPECIES_POLIWRATH,
    },
    {
        .iv = 0,
        .lvl = 52,
        .species = SPECIES_DODRIO,
    },
    {
        .iv = 0,
        .lvl = 52,
        .species = SPECIES_MACHAMP,
    },
    {
        .iv = 0,
        .lvl = 52,
        .species = SPECIES_PINSIR,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_RivalOaksLabSquirtle[] = {
    {
        .iv = 10,
        .lvl = 5,
        .species = SPECIES_EEVEE,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_RivalOaksLabBulbasaur[] = {
    {
        .iv = 10,
        .lvl = 5,
        .species = SPECIES_EEVEE,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_RivalOaksLabCharmander[] = {
    {
        .iv = 10,
        .lvl = 5,
        .species = SPECIES_EEVEE,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_RivalRoute22EarlySquirtle[] = {
    {
        .iv = 30,
        .lvl = 9,
        .species = SPECIES_SPEAROW,
    },
    {
        .iv = 30,
        .lvl = 8,
        .species = SPECIES_EEVEE,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_RivalRoute22EarlyBulbasaur[] = {
    {
        .iv = 30,
        .lvl = 9,
        .species = SPECIES_SPEAROW,
    },
    {
        .iv = 30,
        .lvl = 8,
        .species = SPECIES_EEVEE,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_RivalRoute22EarlyCharmander[] = {
    {
        .iv = 30,
        .lvl = 9,
        .species = SPECIES_SPEAROW,
    },
    {
        .iv = 30,
        .lvl = 8,
        .species = SPECIES_EEVEE,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_RivalCeruleanSquirtle[] = {
    {
        .iv = 50,
        .lvl = 18,
        .species = SPECIES_SPEAROW,
    },
    {
        .iv = 50,
        .lvl = 15,
        .species = SPECIES_RATTATA,
    },
    {
        .iv = 50,
        .lvl = 15,
        .species = SPECIES_BELLSPROUT,
    },
    {
        .iv = 50,
        .lvl = 19,
        .species = SPECIES_EEVEE,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_RivalCeruleanBulbasaur[] = {
    {
        .iv = 50,
        .lvl = 18,
        .species = SPECIES_SPEAROW,
    },
    {
        .iv = 50,
        .lvl = 15,
        .species = SPECIES_RATTATA,
    },
    {
        .iv = 50,
        .lvl = 15,
        .species = SPECIES_BELLSPROUT,
    },
    {
        .iv = 50,
        .lvl = 19,
        .species = SPECIES_EEVEE,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_RivalCeruleanCharmander[] = {
    {
        .iv = 50,
        .lvl = 18,
        .species = SPECIES_SPEAROW,
    },
    {
        .iv = 50,
        .lvl = 15,
        .species = SPECIES_RATTATA,
    },
    {
        .iv = 50,
        .lvl = 15,
        .species = SPECIES_BELLSPROUT,
    },
    {
        .iv = 50,
        .lvl = 19,
        .species = SPECIES_EEVEE,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_ScientistTed[] = {
    {
        .iv = 0,
        .lvl = 39,
        .species = SPECIES_ELECTRODE,
    },
    {
        .iv = 0,
        .lvl = 39,
        .species = SPECIES_WEEZING,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_ScientistConnor[] = {
    {
        .iv = 0,
        .lvl = 37,
        .species = SPECIES_MUK,
    },
    {
        .iv = 0,
        .lvl = 37,
        .species = SPECIES_WEEZING,
    },
    {
        .iv = 0,
        .lvl = 37,
        .species = SPECIES_PORYGON,
    },
    {
        .iv = 0,
        .lvl = 37,
        .species = SPECIES_WEEZING,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_ScientistJerry[] = {
    {
        .iv = 0,
        .lvl = 38,
        .species = SPECIES_MAGNETON,
    },
    {
        .iv = 0,
        .lvl = 38,
        .species = SPECIES_ELECTRODE,
    },
    {
        .iv = 0,
        .lvl = 38,
        .species = SPECIES_MAGNETON,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_ScientistJose[] = {
    {
        .iv = 0,
        .lvl = 39,
        .species = SPECIES_ELECTRODE,
    },
    {
        .iv = 0,
        .lvl = 39,
        .species = SPECIES_WEEZING,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_ScientistRodney[] = {
    {
        .iv = 0,
        .lvl = 41,
        .species = SPECIES_ELECTABUZZ,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_ScientistBeau[] = {
    {
        .iv = 0,
        .lvl = 36,
        .species = SPECIES_MAGNETON,
    },
    {
        .iv = 0,
        .lvl = 36,
        .species = SPECIES_PORYGON,
    },
    {
        .iv = 0,
        .lvl = 36,
        .species = SPECIES_WEEZING,
    },
    {
        .iv = 0,
        .lvl = 36,
        .species = SPECIES_MAGNEMITE,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_ScientistTaylor[] = {
    {
        .iv = 0,
        .lvl = 35,
        .species = SPECIES_VOLTORB,
    },
    {
        .iv = 0,
        .lvl = 35,
        .species = SPECIES_STARYU,
    },
    {
        .iv = 0,
        .lvl = 35,
        .species = SPECIES_ELECTRODE,
    },
    {
        .iv = 0,
        .lvl = 35,
        .species = SPECIES_MAGNETON,
    },
    {
        .iv = 0,
        .lvl = 35,
        .species = SPECIES_STARMIE,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_ScientistJoshua[] = {
    {
        .iv = 0,
        .lvl = 39,
        .species = SPECIES_ELECTRODE,
    },
    {
        .iv = 0,
        .lvl = 39,
        .species = SPECIES_MUK,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_ScientistParker[] = {
    {
        .iv = 0,
        .lvl = 43,
        .species = SPECIES_PORYGON,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_ScientistEd[] = {
    {
        .iv = 0,
        .lvl = 40,
        .species = SPECIES_MUK,
    },
    {
        .iv = 0,
        .lvl = 40,
        .species = SPECIES_KABUTOPS,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_ScientistTravis[] = {
    {
        .iv = 0,
        .lvl = 40,
        .species = SPECIES_WEEZING,
    },
    {
        .iv = 0,
        .lvl = 40,
        .species = SPECIES_OMASTAR,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_ScientistBraydon[] = {
    {
        .iv = 0,
        .lvl = 45,
        .species = SPECIES_MAGNETON,
    },
    {
        .iv = 0,
        .lvl = 45,
        .species = SPECIES_ARCANINE,
    },
    {
        .iv = 0,
        .lvl = 45,
        .species = SPECIES_MUK,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_ScientistIvan[] = {
    {
        .iv = 0,
        .lvl = 46,
        .species = SPECIES_PORYGON,
    },
    {
        .iv = 0,
        .lvl = 46,
        .species = SPECIES_ELECTRODE,
    },
};

static const struct TrainerMonNoItemCustomMoves sParty_BossGiovanni[] = {
    {
        .iv = 100,
        .lvl = 29,
        .species = SPECIES_ONIX,
        .moves = {MOVE_ROCK_THROW, MOVE_DIG, MOVE_SCREECH, MOVE_TAKE_DOWN},
    },
    {
        .iv = 100,
        .lvl = 31,
        .species = SPECIES_KANGASKHAN,
        .moves = {MOVE_FAKE_OUT, MOVE_MEGA_PUNCH, MOVE_SUBMISSION, MOVE_BITE},
    },
    {
        .iv = 100,
        .lvl = 30,
        .species = SPECIES_MAROWAK,
        .moves = {MOVE_BONEMERANG, MOVE_HEADBUTT, MOVE_LEER, MOVE_FOCUS_ENERGY},
    },
    {
        .iv = 100,
        .lvl = 32,
        .species = SPECIES_PERSIAN,
        .moves = {MOVE_BITE, MOVE_FAINT_ATTACK, MOVE_TAKE_DOWN, MOVE_SCREECH},
    },
};

static const struct TrainerMonItemCustomMoves sParty_BossGiovanni2[] = {
    {
        .iv = 150,
        .lvl = 44,
        .species = SPECIES_KINGLER,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_CRABHAMMER, MOVE_BODY_SLAM, MOVE_METAL_CLAW, MOVE_MUD_SHOT},
    },
    {
        .iv = 150,
        .lvl = 44,
        .species = SPECIES_KANGASKHAN,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_ICE_PUNCH, MOVE_ROCK_SLIDE, MOVE_SUBMISSION, MOVE_FAKE_OUT},
    },
    {
        .iv = 150,
        .lvl = 45,
        .species = SPECIES_MACHOKE,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_CROSS_CHOP, MOVE_ROCK_SLIDE, MOVE_DIG, MOVE_REVENGE},
    },
    {
        .iv = 150,
        .lvl = 44,
        .species = SPECIES_GOLEM,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_EARTHQUAKE, MOVE_ROCK_SLIDE, MOVE_EXPLOSION, MOVE_ROCK_BLAST},
    },
    {
        .iv = 150,
        .lvl = 47,
        .species = SPECIES_PERSIAN,
        .heldItem = ITEM_SITRUS_BERRY,
        .moves = {MOVE_SLASH, MOVE_FAKE_OUT, MOVE_WATER_PULSE, MOVE_SCREECH},
    },
};

static const struct TrainerMonItemCustomMoves sParty_LeaderGiovanni[] = {
    {
        .iv = 200,
        .lvl = 53,
        .species = SPECIES_DUGTRIO,
        .heldItem = ITEM_QUICK_CLAW,
        .moves = {MOVE_EARTHQUAKE, MOVE_SLASH, MOVE_FISSURE, MOVE_ROCK_SLIDE},
    },
    {
        .iv = 200,
        .lvl = 54,
        .species = SPECIES_NIDOQUEEN,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_EARTHQUAKE, MOVE_ICE_BEAM, MOVE_THUNDERBOLT, MOVE_BODY_SLAM},
    },
    {
        .iv = 200,
        .lvl = 55,
        .species = SPECIES_PERSIAN,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_SLASH, MOVE_HYPER_BEAM, MOVE_WATER_PULSE, MOVE_FAKE_OUT},
    },
    {
        .iv = 200,
        .lvl = 54,
        .species = SPECIES_NIDOKING,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_EARTHQUAKE, MOVE_BLIZZARD, MOVE_THUNDER, MOVE_SLUDGE_BOMB},
    },
    {
        .iv = 200,
        .lvl = 55,
        .species = SPECIES_RHYDON,
        .heldItem = ITEM_SITRUS_BERRY,
        .moves = {MOVE_EARTHQUAKE, MOVE_ROCK_SLIDE, MOVE_MEGAHORN, MOVE_THUNDERBOLT},
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_TeamRocketGrunt[] = {
    {
        .iv = 0,
        .lvl = 13,
        .species = SPECIES_RATTATA,
    },
    {
        .iv = 0,
        .lvl = 13,
        .species = SPECIES_ZUBAT,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_TeamRocketGrunt2[] = {
    {
        .iv = 0,
        .lvl = 18,
        .species = SPECIES_RATTATA,
    },
    {
        .iv = 0,
        .lvl = 18,
        .species = SPECIES_ZUBAT,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_TeamRocketGrunt3[] = {
    {
        .iv = 0,
        .lvl = 18,
        .species = SPECIES_RATTATA,
    },
    {
        .iv = 0,
        .lvl = 18,
        .species = SPECIES_ZUBAT,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_TeamRocketGrunt4[] = {
    {
        .iv = 0,
        .lvl = 18,
        .species = SPECIES_RATTATA,
    },
    {
        .iv = 0,
        .lvl = 18,
        .species = SPECIES_ZUBAT,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_TeamRocketGrunt5[] = {
    {
        .iv = 0,
        .lvl = 17,
        .species = SPECIES_RATTATA,
    },
    {
        .iv = 0,
        .lvl = 17,
        .species = SPECIES_ZUBAT,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_TeamRocketGrunt6[] = {
    {
        .iv = 0,
        .lvl = 15,
        .species = SPECIES_EKANS,
    },
    {
        .iv = 0,
        .lvl = 15,
        .species = SPECIES_ZUBAT,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_TeamRocketGrunt7[] = {
    {
        .iv = 0,
        .lvl = 23,
        .species = SPECIES_RATICATE,
    },
    {
        .iv = 0,
        .lvl = 23,
        .species = SPECIES_GOLBAT,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_TeamRocketGrunt8[] = {
    {
        .iv = 0,
        .lvl = 25,
        .species = SPECIES_DROWZEE,
    },
    {
        .iv = 0,
        .lvl = 25,
        .species = SPECIES_MACHOP,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_TeamRocketGrunt9[] = {
    {
        .iv = 0,
        .lvl = 26,
        .species = SPECIES_EKANS,
    },
    {
        .iv = 0,
        .lvl = 26,
        .species = SPECIES_RATICATE,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_TeamRocketGrunt10[] = {
    {
        .iv = 0,
        .lvl = 25,
        .species = SPECIES_GRIMER,
    },
    {
        .iv = 0,
        .lvl = 25,
        .species = SPECIES_KOFFING,
    },
    {
        .iv = 0,
        .lvl = 25,
        .species = SPECIES_CUBONE,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_TeamRocketGrunt11[] = {
    {
        .iv = 0,
        .lvl = 26,
        .species = SPECIES_DROWZEE,
    },
    {
        .iv = 0,
        .lvl = 26,
        .species = SPECIES_SANDSHREW,
    },
    {
        .iv = 0,
        .lvl = 26,
        .species = SPECIES_RATICATE,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_TeamRocketGrunt12[] = {
    {
        .iv = 0,
        .lvl = 25,
        .species = SPECIES_GRIMER,
    },
    {
        .iv = 0,
        .lvl = 25,
        .species = SPECIES_ARBOK,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_TeamRocketGrunt13[] = {
    {
        .iv = 0,
        .lvl = 24,
        .species = SPECIES_GOLBAT,
    },
    {
        .iv = 0,
        .lvl = 24,
        .species = SPECIES_KOFFING,
    },
    {
        .iv = 0,
        .lvl = 24,
        .species = SPECIES_GRIMER,
    },
    {
        .iv = 0,
        .lvl = 24,
        .species = SPECIES_RATICATE,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_TeamRocketGrunt14[] = {
    {
        .iv = 0,
        .lvl = 26,
        .species = SPECIES_EKANS,
    },
    {
        .iv = 0,
        .lvl = 26,
        .species = SPECIES_RATICATE,
    },
    {
        .iv = 0,
        .lvl = 26,
        .species = SPECIES_DROWZEE,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_TeamRocketGrunt15[] = {
    {
        .iv = 0,
        .lvl = 27,
        .species = SPECIES_MACHOKE,
    },
    {
        .iv = 0,
        .lvl = 27,
        .species = SPECIES_ARBOK,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_TeamRocketGrunt16[] = {
    {
        .iv = 0,
        .lvl = 23,
        .species = SPECIES_SANDSHREW,
    },
    {
        .iv = 0,
        .lvl = 23,
        .species = SPECIES_EKANS,
    },
    {
        .iv = 0,
        .lvl = 23,
        .species = SPECIES_SANDSLASH,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_TeamRocketGrunt17[] = {
    {
        .iv = 0,
        .lvl = 23,
        .species = SPECIES_EKANS,
    },
    {
        .iv = 0,
        .lvl = 23,
        .species = SPECIES_SANDSHREW,
    },
    {
        .iv = 0,
        .lvl = 23,
        .species = SPECIES_ARBOK,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_TeamRocketGrunt18[] = {
    {
        .iv = 0,
        .lvl = 26,
        .species = SPECIES_KOFFING,
    },
    {
        .iv = 0,
        .lvl = 26,
        .species = SPECIES_GOLBAT,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_TeamRocketGrunt19[] = {
    {
        .iv = 0,
        .lvl = 25,
        .species = SPECIES_ZUBAT,
    },
    {
        .iv = 0,
        .lvl = 25,
        .species = SPECIES_ZUBAT,
    },
    {
        .iv = 0,
        .lvl = 25,
        .species = SPECIES_GOLBAT,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_TeamRocketGrunt20[] = {
    {
        .iv = 0,
        .lvl = 26,
        .species = SPECIES_KOFFING,
    },
    {
        .iv = 0,
        .lvl = 26,
        .species = SPECIES_DROWZEE,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_TeamRocketGrunt21[] = {
    {
        .iv = 0,
        .lvl = 23,
        .species = SPECIES_ZUBAT,
    },
    {
        .iv = 0,
        .lvl = 23,
        .species = SPECIES_RATICATE,
    },
    {
        .iv = 0,
        .lvl = 23,
        .species = SPECIES_RATICATE,
    },
    {
        .iv = 0,
        .lvl = 23,
        .species = SPECIES_ZUBAT,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_TeamRocketGrunt22[] = {
    {
        .iv = 0,
        .lvl = 26,
        .species = SPECIES_DROWZEE,
    },
    {
        .iv = 0,
        .lvl = 26,
        .species = SPECIES_KOFFING,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_TeamRocketGrunt23[] = {
    {
        .iv = 0,
        .lvl = 39,
        .species = SPECIES_MAROWAK,
    },
    {
        .iv = 0,
        .lvl = 39,
        .species = SPECIES_GOLBAT,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_TeamRocketGrunt24[] = {
    {
        .iv = 0,
        .lvl = 35,
        .species = SPECIES_GOLBAT,
    },
    {
        .iv = 0,
        .lvl = 35,
        .species = SPECIES_RATICATE,
    },
    {
        .iv = 0,
        .lvl = 35,
        .species = SPECIES_GOLBAT,
    },
    {
        .iv = 0,
        .lvl = 35,
        .species = SPECIES_PINSIR,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_TeamRocketGrunt25[] = {
    {
        .iv = 0,
        .lvl = 38,
        .species = SPECIES_RATICATE,
    },
    {
        .iv = 0,
        .lvl = 38,
        .species = SPECIES_HYPNO,
    },
    {
        .iv = 0,
        .lvl = 38,
        .species = SPECIES_MUK,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_TeamRocketGrunt26[] = {
    {
        .iv = 0,
        .lvl = 39,
        .species = SPECIES_MACHOKE,
    },
    {
        .iv = 0,
        .lvl = 39,
        .species = SPECIES_HYPNO,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_TeamRocketGrunt27[] = {
    {
        .iv = 0,
        .lvl = 38,
        .species = SPECIES_ARBOK,
    },
    {
        .iv = 0,
        .lvl = 38,
        .species = SPECIES_VILEPLUME,
    },
    {
        .iv = 0,
        .lvl = 38,
        .species = SPECIES_MAROWAK,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_TeamRocketGrunt28[] = {
    {
        .iv = 0,
        .lvl = 40,
        .species = SPECIES_TAUROS,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_TeamRocketGrunt29[] = {
    {
        .iv = 0,
        .lvl = 41,
        .species = SPECIES_HYPNO,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_TeamRocketGrunt30[] = {
    {
        .iv = 0,
        .lvl = 39,
        .species = SPECIES_MUK,
    },
    {
        .iv = 0,
        .lvl = 39,
        .species = SPECIES_PRIMEAPE,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_TeamRocketGrunt31[] = {
    {
        .iv = 0,
        .lvl = 38,
        .species = SPECIES_GOLBAT,
    },
    {
        .iv = 0,
        .lvl = 38,
        .species = SPECIES_VILEPLUME,
    },
    {
        .iv = 0,
        .lvl = 38,
        .species = SPECIES_RATICATE,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_TeamRocketGrunt32[] = {
    {
        .iv = 0,
        .lvl = 37,
        .species = SPECIES_RATICATE,
    },
    {
        .iv = 0,
        .lvl = 37,
        .species = SPECIES_ARBOK,
    },
    {
        .iv = 0,
        .lvl = 37,
        .species = SPECIES_WEEZING,
    },
    {
        .iv = 0,
        .lvl = 37,
        .species = SPECIES_GOLBAT,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_TeamRocketGrunt33[] = {
    {
        .iv = 0,
        .lvl = 39,
        .species = SPECIES_MAROWAK,
    },
    {
        .iv = 0,
        .lvl = 39,
        .species = SPECIES_MAGMAR,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_TeamRocketGrunt34[] = {
    {
        .iv = 0,
        .lvl = 39,
        .species = SPECIES_SANDSLASH,
    },
    {
        .iv = 0,
        .lvl = 39,
        .species = SPECIES_VILEPLUME,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_TeamRocketGrunt35[] = {
    {
        .iv = 0,
        .lvl = 37,
        .species = SPECIES_RATICATE,
    },
    {
        .iv = 0,
        .lvl = 37,
        .species = SPECIES_TENTACRUEL,
    },
    {
        .iv = 0,
        .lvl = 37,
        .species = SPECIES_GOLBAT,
    },
    {
        .iv = 0,
        .lvl = 37,
        .species = SPECIES_RATICATE,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_TeamRocketGrunt36[] = {
    {
        .iv = 0,
        .lvl = 39,
        .species = SPECIES_VICTREEBEL,
    },
    {
        .iv = 0,
        .lvl = 39,
        .species = SPECIES_GOLBAT,
    },
    {
        .iv = 0,
        .lvl = 39,
        .species = SPECIES_WEEZING,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_TeamRocketGrunt37[] = {
    {
        .iv = 0,
        .lvl = 38,
        .species = SPECIES_HYPNO,
    },
    {
        .iv = 0,
        .lvl = 38,
        .species = SPECIES_MUK,
    },
    {
        .iv = 0,
        .lvl = 38,
        .species = SPECIES_MACHOKE,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_TeamRocketGrunt38[] = {
    {
        .iv = 0,
        .lvl = 38,
        .species = SPECIES_GOLBAT,
    },
    {
        .iv = 0,
        .lvl = 38,
        .species = SPECIES_HYPNO,
    },
    {
        .iv = 0,
        .lvl = 38,
        .species = SPECIES_RHYHORN,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_TeamRocketGrunt39[] = {
    {
        .iv = 0,
        .lvl = 43,
        .species = SPECIES_MACHOKE,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_TeamRocketGrunt40[] = {
    {
        .iv = 0,
        .lvl = 38,
        .species = SPECIES_RATICATE,
    },
    {
        .iv = 0,
        .lvl = 38,
        .species = SPECIES_MUK,
    },
    {
        .iv = 0,
        .lvl = 38,
        .species = SPECIES_GOLBAT,
    },
    {
        .iv = 0,
        .lvl = 38,
        .species = SPECIES_MAROWAK,
    },
    {
        .iv = 0,
        .lvl = 38,
        .species = SPECIES_ARBOK,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_TeamRocketGrunt41[] = {
    {
        .iv = 0,
        .lvl = 32,
        .species = SPECIES_CUBONE,
    },
    {
        .iv = 0,
        .lvl = 32,
        .species = SPECIES_DROWZEE,
    },
    {
        .iv = 0,
        .lvl = 32,
        .species = SPECIES_MAROWAK,
    },
};

static const struct TrainerMonNoItemCustomMoves sParty_CooltrainerSamuel[] = {
    {
        .iv = 100,
        .lvl = 37,
        .species = SPECIES_SANDSLASH,
        .moves = {MOVE_SLASH, MOVE_SWIFT, MOVE_SAND_ATTACK, MOVE_POISON_STING},
    },
    {
        .iv = 100,
        .lvl = 37,
        .species = SPECIES_SANDSLASH,
        .moves = {MOVE_SLASH, MOVE_SWIFT, MOVE_SAND_ATTACK, MOVE_POISON_STING},
    },
    {
        .iv = 100,
        .lvl = 38,
        .species = SPECIES_RHYHORN,
        .moves = {MOVE_TAKE_DOWN, MOVE_ROCK_BLAST, MOVE_FURY_ATTACK, MOVE_SCARY_FACE},
    },
    {
        .iv = 100,
        .lvl = 39,
        .species = SPECIES_NIDORINO,
        .moves = {MOVE_FURY_ATTACK, MOVE_HORN_ATTACK, MOVE_POISON_STING, MOVE_DOUBLE_KICK},
    },
    {
        .iv = 100,
        .lvl = 39,
        .species = SPECIES_NIDOKING,
        .moves = {MOVE_THRASH, MOVE_DOUBLE_KICK, MOVE_POISON_STING, MOVE_FOCUS_ENERGY},
    },
};

static const struct TrainerMonNoItemCustomMoves sParty_CooltrainerGeorge[] = {
    {
        .iv = 100,
        .lvl = 42,
        .species = SPECIES_EXEGGUTOR,
        .moves = {MOVE_EGG_BOMB, MOVE_CONFUSION, MOVE_STUN_SPORE, MOVE_SLEEP_POWDER},
    },
    {
        .iv = 100,
        .lvl = 42,
        .species = SPECIES_SANDSLASH,
        .moves = {MOVE_FURY_SWIPES, MOVE_SWIFT, MOVE_POISON_STING, MOVE_SAND_ATTACK},
    },
    {
        .iv = 100,
        .lvl = 42,
        .species = SPECIES_CLOYSTER,
        .moves = {MOVE_SPIKE_CANNON, MOVE_SPIKES, MOVE_AURORA_BEAM, MOVE_SUPERSONIC},
    },
    {
        .iv = 100,
        .lvl = 42,
        .species = SPECIES_ELECTRODE,
        .moves = {MOVE_SPARK, MOVE_SONIC_BOOM, MOVE_SCREECH, MOVE_LIGHT_SCREEN},
    },
    {
        .iv = 100,
        .lvl = 42,
        .species = SPECIES_ARCANINE,
        .moves = {MOVE_FLAME_WHEEL, MOVE_ROAR, MOVE_BITE, MOVE_TAKE_DOWN},
    },
};

static const struct TrainerMonNoItemCustomMoves sParty_CooltrainerColby[] = {
    {
        .iv = 100,
        .lvl = 41,
        .species = SPECIES_KINGLER,
        .moves = {MOVE_GUILLOTINE, MOVE_STOMP, MOVE_MUD_SHOT, MOVE_BUBBLE},
    },
    {
        .iv = 100,
        .lvl = 42,
        .species = SPECIES_POLIWHIRL,
        .moves = {MOVE_BODY_SLAM, MOVE_DOUBLE_SLAP, MOVE_WATER_GUN, MOVE_HYPNOSIS},
    },
    {
        .iv = 100,
        .lvl = 42,
        .species = SPECIES_TENTACRUEL,
        .moves = {MOVE_BARRIER, MOVE_WRAP, MOVE_BUBBLE_BEAM, MOVE_ACID},
    },
    {
        .iv = 100,
        .lvl = 42,
        .species = SPECIES_SEADRA,
        .moves = {MOVE_WATER_GUN, MOVE_SMOKESCREEN, MOVE_TWISTER, MOVE_LEER},
    },
    {
        .iv = 100,
        .lvl = 43,
        .species = SPECIES_BLASTOISE,
        .moves = {MOVE_WATER_GUN, MOVE_BITE, MOVE_RAPID_SPIN, MOVE_RAIN_DANCE},
    },
};

static const struct TrainerMonNoItemCustomMoves sParty_CooltrainerPaul[] = {
    {
        .iv = 100,
        .lvl = 42,
        .species = SPECIES_SLOWPOKE,
        .moves = {MOVE_HEADBUTT, MOVE_CONFUSION, MOVE_WATER_GUN, MOVE_DISABLE},
    },
    {
        .iv = 100,
        .lvl = 42,
        .species = SPECIES_SHELLDER,
        .moves = {MOVE_AURORA_BEAM, MOVE_CLAMP, MOVE_SUPERSONIC, MOVE_LEER},
    },
    {
        .iv = 100,
        .lvl = 42,
        .species = SPECIES_KINGLER,
        .moves = {MOVE_GUILLOTINE, MOVE_STOMP, MOVE_MUD_SHOT, MOVE_BUBBLE},
    },
    {
        .iv = 100,
        .lvl = 42,
        .species = SPECIES_STARMIE,
        .moves = {MOVE_BUBBLE_BEAM, MOVE_SWIFT, MOVE_RECOVER, MOVE_RAPID_SPIN},
    },
    {
        .iv = 100,
        .lvl = 42,
        .species = SPECIES_GOLDUCK,
        .moves = {MOVE_CONFUSION, MOVE_SCRATCH, MOVE_SCREECH, MOVE_DISABLE},
    },
};

static const struct TrainerMonNoItemCustomMoves sParty_CooltrainerRolando[] = {
    {
        .iv = 100,
        .lvl = 42,
        .species = SPECIES_RATICATE,
        .moves = {MOVE_SUPER_FANG, MOVE_PURSUIT, MOVE_SCARY_FACE, MOVE_QUICK_ATTACK},
    },
    {
        .iv = 100,
        .lvl = 42,
        .species = SPECIES_IVYSAUR,
        .moves = {MOVE_RAZOR_LEAF, MOVE_SLEEP_POWDER, MOVE_SWEET_SCENT, MOVE_SYNTHESIS},
    },
    {
        .iv = 100,
        .lvl = 42,
        .species = SPECIES_WARTORTLE,
        .moves = {MOVE_WATER_GUN, MOVE_BITE, MOVE_RAPID_SPIN, MOVE_TAIL_WHIP},
    },
    {
        .iv = 100,
        .lvl = 42,
        .species = SPECIES_CHARMELEON,
        .moves = {MOVE_FLAMETHROWER, MOVE_SLASH, MOVE_SMOKESCREEN, MOVE_SCARY_FACE},
    },
    {
        .iv = 100,
        .lvl = 42,
        .species = SPECIES_CHARIZARD,
        .moves = {MOVE_FLAMETHROWER, MOVE_WING_ATTACK, MOVE_SMOKESCREEN, MOVE_SCARY_FACE},
    },
};

static const struct TrainerMonNoItemCustomMoves sParty_CooltrainerGilbert[] = {
    {
        .iv = 100,
        .lvl = 42,
        .species = SPECIES_PIDGEOTTO,
        .moves = {MOVE_WING_ATTACK, MOVE_FEATHER_DANCE, MOVE_WHIRLWIND, MOVE_QUICK_ATTACK},
    },
    {
        .iv = 100,
        .lvl = 42,
        .species = SPECIES_FEAROW,
        .moves = {MOVE_DRILL_PECK, MOVE_MIRROR_MOVE, MOVE_PURSUIT, MOVE_LEER},
    },
    {
        .iv = 100,
        .lvl = 42,
        .species = SPECIES_PERSIAN,
        .moves = {MOVE_PAY_DAY, MOVE_FAINT_ATTACK, MOVE_SCREECH, MOVE_BITE},
    },
    {
        .iv = 100,
        .lvl = 42,
        .species = SPECIES_LICKITUNG,
        .moves = {MOVE_SLAM, MOVE_DISABLE, MOVE_WRAP, MOVE_SUPERSONIC},
    },
    {
        .iv = 100,
        .lvl = 42,
        .species = SPECIES_TAUROS,
        .moves = {MOVE_HORN_ATTACK, MOVE_SCARY_FACE, MOVE_SWAGGER, MOVE_TAIL_WHIP},
    },
};

static const struct TrainerMonNoItemCustomMoves sParty_CooltrainerOwen[] = {
    {
        .iv = 100,
        .lvl = 42,
        .species = SPECIES_NIDORINO,
        .moves = {MOVE_SCRATCH, MOVE_POISON_STING, MOVE_DOUBLE_KICK, MOVE_BITE},
    },
    {
        .iv = 100,
        .lvl = 42,
        .species = SPECIES_NIDORINA,
        .moves = {MOVE_HORN_ATTACK, MOVE_POISON_STING, MOVE_DOUBLE_KICK, MOVE_LEER},
    },
    {
        .iv = 100,
        .lvl = 42,
        .species = SPECIES_RATICATE,
        .moves = {MOVE_SUPER_FANG, MOVE_PURSUIT, MOVE_SCARY_FACE, MOVE_QUICK_ATTACK},
    },
    {
        .iv = 100,
        .lvl = 42,
        .species = SPECIES_SANDSLASH,
        .moves = {MOVE_FURY_SWIPES, MOVE_SWIFT, MOVE_SLASH, MOVE_POISON_STING},
    },
    {
        .iv = 100,
        .lvl = 42,
        .species = SPECIES_RHYHORN,
        .moves = {MOVE_ROCK_BLAST, MOVE_SCARY_FACE, MOVE_STOMP, MOVE_TAIL_WHIP},
    },
};

static const struct TrainerMonNoItemCustomMoves sParty_CooltrainerBerke[] = {
    {
        .iv = 100,
        .lvl = 42,
        .species = SPECIES_SEEL,
        .moves = {MOVE_TAKE_DOWN, MOVE_AURORA_BEAM, MOVE_ICY_WIND, MOVE_GROWL},
    },
    {
        .iv = 100,
        .lvl = 42,
        .species = SPECIES_GRAVELER,
        .moves = {MOVE_ROCK_BLAST, MOVE_MAGNITUDE, MOVE_ROCK_THROW, MOVE_MUD_SPORT},
    },
    {
        .iv = 100,
        .lvl = 42,
        .species = SPECIES_KINGLER,
        .moves = {MOVE_GUILLOTINE, MOVE_STOMP, MOVE_MUD_SHOT, MOVE_BUBBLE},
    },
    {
        .iv = 100,
        .lvl = 42,
        .species = SPECIES_ONIX,
        .moves = {MOVE_SLAM, MOVE_SANDSTORM, MOVE_DRAGON_BREATH, MOVE_ROCK_THROW},
    },
    {
        .iv = 100,
        .lvl = 42,
        .species = SPECIES_CLOYSTER,
        .moves = {MOVE_SPIKE_CANNON, MOVE_AURORA_BEAM, MOVE_SUPERSONIC, MOVE_PROTECT},
    },
};

static const struct TrainerMonNoItemCustomMoves sParty_CooltrainerYuji[] = {
    {
        .iv = 100,
        .lvl = 38,
        .species = SPECIES_SANDSLASH,
        .moves = {MOVE_SLASH, MOVE_SWIFT, MOVE_SAND_ATTACK, MOVE_POISON_STING},
    },
    {
        .iv = 100,
        .lvl = 38,
        .species = SPECIES_GRAVELER,
        .moves = {MOVE_ROCK_BLAST, MOVE_MAGNITUDE, MOVE_MUD_SPORT, MOVE_DEFENSE_CURL},
    },
    {
        .iv = 100,
        .lvl = 38,
        .species = SPECIES_ONIX,
        .moves = {MOVE_DRAGON_BREATH, MOVE_SANDSTORM, MOVE_ROCK_THROW, MOVE_BIND},
    },
    {
        .iv = 100,
        .lvl = 38,
        .species = SPECIES_GRAVELER,
        .moves = {MOVE_ROCK_BLAST, MOVE_MAGNITUDE, MOVE_ROLLOUT, MOVE_DEFENSE_CURL},
    },
    {
        .iv = 100,
        .lvl = 38,
        .species = SPECIES_MAROWAK,
        .moves = {MOVE_BONEMERANG, MOVE_HEADBUTT, MOVE_LEER, MOVE_GROWL},
    },
};

static const struct TrainerMonNoItemCustomMoves sParty_CooltrainerWarren[] = {
    {
        .iv = 100,
        .lvl = 37,
        .species = SPECIES_MAROWAK,
        .moves = {MOVE_BONEMERANG, MOVE_HEADBUTT, MOVE_LEER, MOVE_GROWL},
    },
    {
        .iv = 100,
        .lvl = 37,
        .species = SPECIES_MAROWAK,
        .moves = {MOVE_BONEMERANG, MOVE_HEADBUTT, MOVE_LEER, MOVE_GROWL},
    },
    {
        .iv = 100,
        .lvl = 38,
        .species = SPECIES_RHYHORN,
        .moves = {MOVE_TAKE_DOWN, MOVE_ROCK_BLAST, MOVE_FURY_ATTACK, MOVE_SCARY_FACE},
    },
    {
        .iv = 100,
        .lvl = 39,
        .species = SPECIES_NIDORINA,
        .moves = {MOVE_FURY_SWIPES, MOVE_BITE, MOVE_POISON_STING, MOVE_DOUBLE_KICK},
    },
    {
        .iv = 100,
        .lvl = 39,
        .species = SPECIES_NIDOQUEEN,
        .moves = {MOVE_BODY_SLAM, MOVE_BITE, MOVE_POISON_STING, MOVE_DOUBLE_KICK},
    },
};

static const struct TrainerMonNoItemCustomMoves sParty_CooltrainerMary[] = {
    {
        .iv = 100,
        .lvl = 22,
        .species = SPECIES_BELLSPROUT,
        .moves = {MOVE_WRAP, MOVE_STUN_SPORE, MOVE_POISON_POWDER, MOVE_GROWTH},
    },
    {
        .iv = 100,
        .lvl = 22,
        .species = SPECIES_ODDISH,
        .moves = {MOVE_POISON_POWDER, MOVE_STUN_SPORE, MOVE_ABSORB, MOVE_SWEET_SCENT},
    },
    {
        .iv = 100,
        .lvl = 22,
        .species = SPECIES_WEEPINBELL,
        .moves = {MOVE_VINE_WHIP, MOVE_STUN_SPORE, MOVE_POISON_POWDER, MOVE_GROWTH},
    },
    {
        .iv = 100,
        .lvl = 22,
        .species = SPECIES_GLOOM,
        .moves = {MOVE_ABSORB, MOVE_STUN_SPORE, MOVE_POISON_POWDER, MOVE_SWEET_SCENT},
    },
    {
        .iv = 100,
        .lvl = 22,
        .species = SPECIES_IVYSAUR,
        .moves = {MOVE_RAZOR_LEAF, MOVE_SLEEP_POWDER, MOVE_VINE_WHIP, MOVE_LEECH_SEED},
    },
};

static const struct TrainerMonNoItemCustomMoves sParty_CooltrainerCaroline[] = {
    {
        .iv = 100,
        .lvl = 42,
        .species = SPECIES_BELLSPROUT,
        .moves = {MOVE_RAZOR_LEAF, MOVE_ACID, MOVE_STUN_SPORE, MOVE_POISON_POWDER},
    },
    {
        .iv = 100,
        .lvl = 42,
        .species = SPECIES_WEEPINBELL,
        .moves = {MOVE_RAZOR_LEAF, MOVE_ACID, MOVE_SLEEP_POWDER, MOVE_POISON_POWDER},
    },
    {
        .iv = 100,
        .lvl = 42,
        .species = SPECIES_VICTREEBEL,
        .moves = {MOVE_RAZOR_LEAF, MOVE_ACID, MOVE_STUN_SPORE, MOVE_SLEEP_POWDER},
    },
    {
        .iv = 100,
        .lvl = 42,
        .species = SPECIES_PARAS,
        .moves = {MOVE_GROWTH, MOVE_SLASH, MOVE_LEECH_LIFE, MOVE_STUN_SPORE},
    },
    {
        .iv = 100,
        .lvl = 42,
        .species = SPECIES_PARASECT,
        .moves = {MOVE_SPORE, MOVE_SLASH, MOVE_LEECH_LIFE, MOVE_POISON_POWDER},
    },
};

static const struct TrainerMonNoItemCustomMoves sParty_CooltrainerAlexa[] = {
    {
        .iv = 100,
        .lvl = 42,
        .species = SPECIES_CLEFAIRY,
        .moves = {MOVE_LIGHT_SCREEN, MOVE_COSMIC_POWER, MOVE_DOUBLE_SLAP, MOVE_ENCORE},
    },
    {
        .iv = 100,
        .lvl = 42,
        .species = SPECIES_JIGGLYPUFF,
        .moves = {MOVE_SING, MOVE_BODY_SLAM, MOVE_ROLLOUT, MOVE_DISABLE},
    },
    {
        .iv = 100,
        .lvl = 42,
        .species = SPECIES_PERSIAN,
        .moves = {MOVE_PAY_DAY, MOVE_FAINT_ATTACK, MOVE_BITE, MOVE_SCREECH},
    },
    {
        .iv = 100,
        .lvl = 42,
        .species = SPECIES_DEWGONG,
        .moves = {MOVE_SHEER_COLD, MOVE_TAKE_DOWN, MOVE_REST, MOVE_AURORA_BEAM},
    },
    {
        .iv = 100,
        .lvl = 42,
        .species = SPECIES_CHANSEY,
        .moves = {MOVE_SING, MOVE_EGG_BOMB, MOVE_SOFT_BOILED, MOVE_MINIMIZE},
    },
};

static const struct TrainerMonNoItemCustomMoves sParty_CooltrainerShannon[] = {
    {
        .iv = 100,
        .lvl = 42,
        .species = SPECIES_BEEDRILL,
        .moves = {MOVE_PIN_MISSILE, MOVE_TWINEEDLE, MOVE_AGILITY, MOVE_PURSUIT},
    },
    {
        .iv = 100,
        .lvl = 42,
        .species = SPECIES_BUTTERFREE,
        .moves = {MOVE_SAFEGUARD, MOVE_PSYBEAM, MOVE_GUST, MOVE_SUPERSONIC},
    },
    {
        .iv = 100,
        .lvl = 42,
        .species = SPECIES_PARASECT,
        .moves = {MOVE_SPORE, MOVE_LEECH_LIFE, MOVE_SLASH, MOVE_GROWTH},
    },
    {
        .iv = 100,
        .lvl = 42,
        .species = SPECIES_VENONAT,
        .moves = {MOVE_PSYBEAM, MOVE_STUN_SPORE, MOVE_LEECH_LIFE, MOVE_DISABLE},
    },
    {
        .iv = 100,
        .lvl = 42,
        .species = SPECIES_VENOMOTH,
        .moves = {MOVE_PSYBEAM, MOVE_GUST, MOVE_SUPERSONIC, MOVE_LEECH_LIFE},
    },
};

static const struct TrainerMonNoItemCustomMoves sParty_CooltrainerNaomi[] = {
    {
        .iv = 100,
        .lvl = 42,
        .species = SPECIES_PERSIAN,
        .moves = {MOVE_FURY_SWIPES, MOVE_SCREECH, MOVE_FAINT_ATTACK, MOVE_PAY_DAY},
    },
    {
        .iv = 100,
        .lvl = 42,
        .species = SPECIES_PONYTA,
        .moves = {MOVE_AGILITY, MOVE_TAKE_DOWN, MOVE_FIRE_SPIN, MOVE_STOMP},
    },
    {
        .iv = 100,
        .lvl = 42,
        .species = SPECIES_RAPIDASH,
        .moves = {MOVE_FURY_ATTACK, MOVE_FIRE_SPIN, MOVE_STOMP, MOVE_GROWL},
    },
    {
        .iv = 100,
        .lvl = 42,
        .species = SPECIES_VULPIX,
        .moves = {MOVE_FLAMETHROWER, MOVE_CONFUSE_RAY, MOVE_QUICK_ATTACK, MOVE_IMPRISON},
    },
    {
        .iv = 100,
        .lvl = 42,
        .species = SPECIES_NINETALES,
        .moves = {MOVE_SAFEGUARD, MOVE_WILL_O_WISP, MOVE_CONFUSE_RAY, MOVE_FIRE_SPIN},
    },
};

static const struct TrainerMonNoItemCustomMoves sParty_CooltrainerBrooke[] = {
    {
        .iv = 100,
        .lvl = 42,
        .species = SPECIES_TANGELA,
        .moves = {MOVE_SLAM, MOVE_BIND, MOVE_MEGA_DRAIN, MOVE_INGRAIN},
    },
    {
        .iv = 100,
        .lvl = 42,
        .species = SPECIES_GLOOM,
        .moves = {MOVE_ACID, MOVE_MOONLIGHT, MOVE_SLEEP_POWDER, MOVE_STUN_SPORE},
    },
    {
        .iv = 100,
        .lvl = 42,
        .species = SPECIES_VILEPLUME,
        .moves = {MOVE_MEGA_DRAIN, MOVE_ACID, MOVE_STUN_SPORE, MOVE_AROMATHERAPY},
    },
    {
        .iv = 100,
        .lvl = 42,
        .species = SPECIES_IVYSAUR,
        .moves = {MOVE_RAZOR_LEAF, MOVE_SWEET_SCENT, MOVE_GROWL, MOVE_LEECH_SEED},
    },
    {
        .iv = 100,
        .lvl = 42,
        .species = SPECIES_VENUSAUR,
        .moves = {MOVE_RAZOR_LEAF, MOVE_GROWTH, MOVE_SLEEP_POWDER, MOVE_POISON_POWDER},
    },
};

static const struct TrainerMonNoItemCustomMoves sParty_CooltrainerAustina[] = {
    {
        .iv = 100,
        .lvl = 42,
        .species = SPECIES_RHYHORN,
        .moves = {MOVE_HORN_DRILL, MOVE_ROCK_BLAST, MOVE_SCARY_FACE, MOVE_STOMP},
    },
    {
        .iv = 100,
        .lvl = 42,
        .species = SPECIES_NIDORINA,
        .moves = {MOVE_DOUBLE_KICK, MOVE_FURY_SWIPES, MOVE_BITE, MOVE_FLATTER},
    },
    {
        .iv = 100,
        .lvl = 42,
        .species = SPECIES_NIDOQUEEN,
        .moves = {MOVE_BODY_SLAM, MOVE_DOUBLE_KICK, MOVE_BITE, MOVE_GROWL},
    },
    {
        .iv = 100,
        .lvl = 42,
        .species = SPECIES_NIDORINO,
        .moves = {MOVE_HORN_ATTACK, MOVE_POISON_STING, MOVE_FOCUS_ENERGY, MOVE_LEER},
    },
    {
        .iv = 100,
        .lvl = 42,
        .species = SPECIES_NIDOKING,
        .moves = {MOVE_THRASH, MOVE_DOUBLE_KICK, MOVE_POISON_STING, MOVE_PECK},
    },
};

static const struct TrainerMonNoItemCustomMoves sParty_CooltrainerJulie[] = {
    {
        .iv = 100,
        .lvl = 42,
        .species = SPECIES_PERSIAN,
        .moves = {MOVE_FURY_SWIPES, MOVE_BITE, MOVE_SCREECH, MOVE_FAINT_ATTACK},
    },
    {
        .iv = 100,
        .lvl = 42,
        .species = SPECIES_NINETALES,
        .moves = {MOVE_FLAMETHROWER, MOVE_WILL_O_WISP, MOVE_CONFUSE_RAY, MOVE_GRUDGE},
    },
    {
        .iv = 100,
        .lvl = 42,
        .species = SPECIES_RAPIDASH,
        .moves = {MOVE_FURY_ATTACK, MOVE_FIRE_SPIN, MOVE_TAKE_DOWN, MOVE_AGILITY},
    },
    {
        .iv = 100,
        .lvl = 42,
        .species = SPECIES_PIKACHU,
        .moves = {MOVE_THUNDERBOLT, MOVE_THUNDER_WAVE, MOVE_DOUBLE_TEAM, MOVE_QUICK_ATTACK},
    },
    {
        .iv = 100,
        .lvl = 42,
        .species = SPECIES_RAICHU,
        .moves = {MOVE_THUNDER, MOVE_THUNDER_WAVE, MOVE_SLAM, MOVE_DOUBLE_TEAM},
    },
};

static const struct TrainerMonItemCustomMoves sParty_EliteFourLorelei[] = {
    {
        .iv = 200,
        .lvl = 56,
        .species = SPECIES_SLOWBRO,
        .heldItem = ITEM_LEFTOVERS,
        .moves = {MOVE_AMNESIA, MOVE_PSYCHIC, MOVE_EARTHQUAKE, MOVE_ICE_BEAM},
    },
    {
        .iv = 200,
        .lvl = 55,
        .species = SPECIES_CLOYSTER,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_SURF, MOVE_EXPLOSION, MOVE_SPIKES, MOVE_ICE_BEAM},
    },
    {
        .iv = 200,
        .lvl = 55,
        .species = SPECIES_DEWGONG,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_SURF, MOVE_ICE_BEAM, MOVE_REST, MOVE_SLEEP_TALK},
    },
    {
        .iv = 200,
        .lvl = 56,
        .species = SPECIES_JYNX,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_LOVELY_KISS, MOVE_PSYCHIC, MOVE_ICE_PUNCH, MOVE_WATER_PULSE},
    },
    {
        .iv = 200,
        .lvl = 57,
        .species = SPECIES_LAPRAS,
        .heldItem = ITEM_SITRUS_BERRY,
        .moves = {MOVE_SURF, MOVE_THUNDERBOLT, MOVE_ICE_BEAM, MOVE_BODY_SLAM},
    },
};

static const struct TrainerMonItemCustomMoves sParty_EliteFourBruno[] = {
    {
        .iv = 200,
        .lvl = 57,
        .species = SPECIES_HITMONCHAN,
        .heldItem = ITEM_QUICK_CLAW,
        .moves = {MOVE_SKY_UPPERCUT, MOVE_ICE_PUNCH, MOVE_THUNDER_PUNCH, MOVE_MACH_PUNCH},
    },
    {
        .iv = 200,
        .lvl = 56,
        .species = SPECIES_POLIWRATH,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_SURF, MOVE_ICE_BEAM, MOVE_SUBMISSION, MOVE_HYPNOSIS},
    },
    {
        .iv = 200,
        .lvl = 57,
        .species = SPECIES_HITMONLEE,
        .heldItem = ITEM_SCOPE_LENS,
        .moves = {MOVE_HI_JUMP_KICK, MOVE_BODY_SLAM, MOVE_FOCUS_ENERGY, MOVE_MEGA_KICK},
    },
    {
        .iv = 200,
        .lvl = 56,
        .species = SPECIES_ONIX,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_ROCK_SLIDE, MOVE_EXPLOSION, MOVE_EARTHQUAKE, MOVE_SCREECH},
    },
    {
        .iv = 200,
        .lvl = 58,
        .species = SPECIES_MACHAMP,
        .heldItem = ITEM_SITRUS_BERRY,
        .moves = {MOVE_CROSS_CHOP, MOVE_ROCK_SLIDE, MOVE_EARTHQUAKE, MOVE_BODY_SLAM},
    },
};

static const struct TrainerMonItemCustomMoves sParty_EliteFourAgatha[] = {
    {
        .iv = 200,
        .lvl = 57,
        .species = SPECIES_GENGAR,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_HYPNOSIS, MOVE_SHADOW_BALL, MOVE_GIGA_DRAIN, MOVE_DREAM_EATER},
    },
    {
        .iv = 200,
        .lvl = 58,
        .species = SPECIES_GOLBAT,
        .heldItem = ITEM_LEFTOVERS,
        .moves = {MOVE_FLY, MOVE_TOXIC, MOVE_CONFUSE_RAY, MOVE_DOUBLE_TEAM},
    },
    {
        .iv = 200,
        .lvl = 57,
        .species = SPECIES_MAROWAK,
        .heldItem = ITEM_QUICK_CLAW,
        .moves = {MOVE_SWORDS_DANCE, MOVE_BONEMERANG, MOVE_BODY_SLAM, MOVE_ROCK_SLIDE},
    },
    {
        .iv = 200,
        .lvl = 58,
        .species = SPECIES_ARBOK,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_SLUDGE_BOMB, MOVE_GLARE, MOVE_SUBSTITUTE, MOVE_CRUNCH},
    },
    {
        .iv = 200,
        .lvl = 59,
        .species = SPECIES_GENGAR,
        .heldItem = ITEM_SITRUS_BERRY,
        .moves = {MOVE_PSYCHIC, MOVE_THUNDERBOLT, MOVE_GIGA_DRAIN, MOVE_HYPNOSIS},
    },
};

static const struct TrainerMonItemCustomMoves sParty_EliteFourLance[] = {
    {
        .iv = 200,
        .lvl = 61,
        .species = SPECIES_DRAGONITE,
        .heldItem = ITEM_LEFTOVERS,
        .moves = {MOVE_WRAP, MOVE_THUNDER_WAVE, MOVE_OUTRAGE, MOVE_SURF},
    },
    {
        .iv = 200,
        .lvl = 60,
        .species = SPECIES_GYARADOS,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_SURF, MOVE_BODY_SLAM, MOVE_HYPER_BEAM, MOVE_ICE_BEAM},
    },
    {
        .iv = 200,
        .lvl = 60,
        .species = SPECIES_CHARIZARD,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_FLAMETHROWER, MOVE_EARTHQUAKE, MOVE_HYPER_BEAM, MOVE_WING_ATTACK},
    },
    {
        .iv = 200,
        .lvl = 61,
        .species = SPECIES_AERODACTYL,
        .heldItem = ITEM_SCOPE_LENS,
        .moves = {MOVE_ROCK_SLIDE, MOVE_EARTHQUAKE, MOVE_WING_ATTACK, MOVE_HYPER_BEAM},
    },
    {
        .iv = 200,
        .lvl = 62,
        .species = SPECIES_DRAGONITE,
        .heldItem = ITEM_SITRUS_BERRY,
        .moves = {MOVE_BLIZZARD, MOVE_FIRE_BLAST, MOVE_THUNDER, MOVE_HYPER_BEAM},
    },
};

static const struct TrainerMonItemCustomMoves sParty_LeaderBrock[] = {
    {
        .iv = 100,
        .lvl = 10,
        .species = SPECIES_GEODUDE,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_ROCK_THROW, MOVE_MUD_SLAP, MOVE_TACKLE, MOVE_DEFENSE_CURL},
    },
    {
        .iv = 100,
        .lvl = 12,
        .species = SPECIES_ONIX,
        .heldItem = ITEM_ORAN_BERRY,
        .moves = {MOVE_ROCK_THROW, MOVE_BIND, MOVE_SCREECH, MOVE_TACKLE},
    },
};

static const struct TrainerMonItemCustomMoves sParty_LeaderMisty[] = {
    {
        .iv = 100,
        .lvl = 19,
        .species = SPECIES_PSYDUCK,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_CONFUSION, MOVE_WATER_GUN, MOVE_DISABLE, MOVE_FURY_SWIPES},
    },
    {
        .iv = 100,
        .lvl = 18,
        .species = SPECIES_GOLDEEN,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_WATERFALL, MOVE_HORN_ATTACK, MOVE_SUPERSONIC, MOVE_TAIL_WHIP},
    },
    {
        .iv = 100,
        .lvl = 21,
        .species = SPECIES_STARMIE,
        .heldItem = ITEM_ORAN_BERRY,
        .moves = {MOVE_WATER_PULSE, MOVE_SWIFT, MOVE_RECOVER, MOVE_RAPID_SPIN},
    },
};

static const struct TrainerMonItemCustomMoves sParty_LeaderLtSurge[] = {
    {
        .iv = 130,
        .lvl = 29,
        .species = SPECIES_RAICHU,
        .heldItem = ITEM_SITRUS_BERRY,
        .moves = {MOVE_THUNDERBOLT, MOVE_THUNDER_WAVE, MOVE_BODY_SLAM, MOVE_SURF},
    },
};

static const struct TrainerMonItemCustomMoves sParty_LeaderErika[] = {
    {
        .iv = 130,
        .lvl = 33,
        .species = SPECIES_TANGELA,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_GIGA_DRAIN, MOVE_BIND, MOVE_POISON_POWDER, MOVE_GROWTH},
    },
    {
        .iv = 130,
        .lvl = 34,
        .species = SPECIES_VICTREEBEL,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_SLUDGE_BOMB, MOVE_RAZOR_LEAF, MOVE_ACID, MOVE_SLEEP_POWDER},
    },
    {
        .iv = 130,
        .lvl = 31,
        .species = SPECIES_IVYSAUR,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_RAZOR_LEAF, MOVE_ACID, MOVE_LEECH_SEED, MOVE_SLEEP_POWDER},
    },
    {
        .iv = 130,
        .lvl = 35,
        .species = SPECIES_VILEPLUME,
        .heldItem = ITEM_SITRUS_BERRY,
        .moves = {MOVE_SOLAR_BEAM, MOVE_GIGA_DRAIN, MOVE_STUN_SPORE, MOVE_SLEEP_POWDER},
    },
};

static const struct TrainerMonItemCustomMoves sParty_LeaderKoga[] = {
    {
        .iv = 170,
        .lvl = 42,
        .species = SPECIES_GOLBAT,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_WING_ATTACK, MOVE_TOXIC, MOVE_BITE, MOVE_CONFUSE_RAY},
    },
    {
        .iv = 170,
        .lvl = 42,
        .species = SPECIES_MUK,
        .heldItem = ITEM_LEFTOVERS,
        .moves = {MOVE_SLUDGE_BOMB, MOVE_GIGA_DRAIN, MOVE_ACID_ARMOR, MOVE_MINIMIZE},
    },
    {
        .iv = 170,
        .lvl = 41,
        .species = SPECIES_TENTACRUEL,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_SURF, MOVE_ICE_BEAM, MOVE_SLUDGE_BOMB, MOVE_BARRIER},
    },
    {
        .iv = 170,
        .lvl = 43,
        .species = SPECIES_VENOMOTH,
        .heldItem = ITEM_SITRUS_BERRY,
        .moves = {MOVE_SIGNAL_BEAM, MOVE_SOLAR_BEAM, MOVE_TOXIC, MOVE_DOUBLE_TEAM},
    },
};

static const struct TrainerMonItemCustomMoves sParty_LeaderBlaine[] = {
    {
        .iv = 170,
        .lvl = 52,
        .species = SPECIES_RAPIDASH,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_FIRE_BLAST, MOVE_HI_JUMP_KICK, MOVE_BOUNCE, MOVE_AGILITY},
    },
    {
        .iv = 170,
        .lvl = 51,
        .species = SPECIES_CHARIZARD,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_FIRE_BLAST, MOVE_WING_ATTACK, MOVE_SLASH, MOVE_SEISMIC_TOSS},
    },
    {
        .iv = 170,
        .lvl = 51,
        .species = SPECIES_NINETALES,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_FIRE_BLAST, MOVE_CONFUSE_RAY, MOVE_SOLAR_BEAM, MOVE_SHADOW_BALL},
    },
    {
        .iv = 170,
        .lvl = 52,
        .species = SPECIES_ARCANINE,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_FIRE_BLAST, MOVE_EXTREME_SPEED, MOVE_DOUBLE_EDGE, MOVE_DIG},
    },
    {
        .iv = 170,
        .lvl = 53,
        .species = SPECIES_MAGMAR,
        .heldItem = ITEM_SITRUS_BERRY,
        .moves = {MOVE_FIRE_BLAST, MOVE_PSYCHIC, MOVE_CONFUSE_RAY, MOVE_THUNDER_PUNCH},
    },
};

static const struct TrainerMonItemCustomMoves sParty_LeaderSabrina[] = {
    {
        .iv = 170,
        .lvl = 50,
        .species = SPECIES_ABRA,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_PSYCHIC, MOVE_TELEPORT, MOVE_NONE, MOVE_NONE},
    },
    {
        .iv = 170,
        .lvl = 48,
        .species = SPECIES_HYPNO,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_PSYCHIC, MOVE_HYPNOSIS, MOVE_DREAM_EATER, MOVE_FUTURE_SIGHT},
    },
    {
        .iv = 170,
        .lvl = 49,
        .species = SPECIES_MR_MIME,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_PSYCHIC, MOVE_LIGHT_SCREEN, MOVE_REFLECT, MOVE_ENCORE},
    },
    {
        .iv = 170,
        .lvl = 50,
        .species = SPECIES_KADABRA,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_PSYCHIC, MOVE_REFLECT, MOVE_RECOVER, MOVE_FUTURE_SIGHT},
    },
    {
        .iv = 170,
        .lvl = 50,
        .species = SPECIES_ALAKAZAM,
        .heldItem = ITEM_SITRUS_BERRY,
        .moves = {MOVE_PSYCHIC, MOVE_CALM_MIND, MOVE_THUNDER_WAVE, MOVE_RECOVER},
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_GentlemanThomas[] = {
    {
        .iv = 0,
        .lvl = 18,
        .species = SPECIES_GROWLITHE,
    },
    {
        .iv = 0,
        .lvl = 18,
        .species = SPECIES_GROWLITHE,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_GentlemanArthur[] = {
    {
        .iv = 0,
        .lvl = 19,
        .species = SPECIES_NIDORAN_M,
    },
    {
        .iv = 0,
        .lvl = 19,
        .species = SPECIES_NIDORAN_F,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_GentlemanTucker[] = {
    {
        .iv = 0,
        .lvl = 23,
        .species = SPECIES_PIKACHU,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_GentlemanNorton[] = {
    {
        .iv = 0,
        .lvl = 48,
        .species = SPECIES_PERSIAN,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_GentlemanWalter[] = {
    {
        .iv = 0,
        .lvl = 18,
        .species = SPECIES_GROWLITHE,
    },
    {
        .iv = 0,
        .lvl = 18,
        .species = SPECIES_PONYTA,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_RivalSsAnneSquirtle[] = {
    {
        .iv = 80,
        .lvl = 20,
        .species = SPECIES_RATICATE,
    },
    {
        .iv = 80,
        .lvl = 22,
        .species = SPECIES_WEEPINBELL,
    },
    {
        .iv = 80,
        .lvl = 21,
        .species = SPECIES_SANDSHREW,
    },
    {
        .iv = 80,
        .lvl = 24,
        .species = SPECIES_EEVEE,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_RivalSsAnneBulbasaur[] = {
    {
        .iv = 80,
        .lvl = 20,
        .species = SPECIES_RATICATE,
    },
    {
        .iv = 80,
        .lvl = 22,
        .species = SPECIES_WEEPINBELL,
    },
    {
        .iv = 80,
        .lvl = 21,
        .species = SPECIES_SANDSHREW,
    },
    {
        .iv = 80,
        .lvl = 24,
        .species = SPECIES_EEVEE,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_RivalSsAnneCharmander[] = {
    {
        .iv = 80,
        .lvl = 20,
        .species = SPECIES_RATICATE,
    },
    {
        .iv = 80,
        .lvl = 22,
        .species = SPECIES_WEEPINBELL,
    },
    {
        .iv = 80,
        .lvl = 21,
        .species = SPECIES_SANDSHREW,
    },
    {
        .iv = 80,
        .lvl = 24,
        .species = SPECIES_EEVEE,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_RivalPokemonTowerSquirtle[] = {
    {
        .iv = 110,
        .lvl = 34,
        .species = SPECIES_FEAROW,
    },
    {
        .iv = 110,
        .lvl = 32,
        .species = SPECIES_VULPIX,
    },
    {
        .iv = 110,
        .lvl = 33,
        .species = SPECIES_KADABRA,
    },
    {
        .iv = 110,
        .lvl = 32,
        .species = SPECIES_SCYTHER,
    },
    {
        .iv = 110,
        .lvl = 35,
        .species = SPECIES_VAPOREON,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_RivalPokemonTowerBulbasaur[] = {
    {
        .iv = 110,
        .lvl = 34,
        .species = SPECIES_FEAROW,
    },
    {
        .iv = 110,
        .lvl = 32,
        .species = SPECIES_SHELLDER,
    },
    {
        .iv = 110,
        .lvl = 32,
        .species = SPECIES_GROWLITHE,
    },
    {
        .iv = 110,
        .lvl = 33,
        .species = SPECIES_KADABRA,
    },
    {
        .iv = 110,
        .lvl = 35,
        .species = SPECIES_JOLTEON,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_RivalPokemonTowerCharmander[] = {
    {
        .iv = 110,
        .lvl = 34,
        .species = SPECIES_FEAROW,
    },
    {
        .iv = 110,
        .lvl = 32,
        .species = SPECIES_MAGNEMITE,
    },
    {
        .iv = 110,
        .lvl = 33,
        .species = SPECIES_KADABRA,
    },
    {
        .iv = 110,
        .lvl = 32,
        .species = SPECIES_SHELLDER,
    },
    {
        .iv = 110,
        .lvl = 35,
        .species = SPECIES_FLAREON,
    },
};

static const struct TrainerMonNoItemCustomMoves sParty_RivalSilphSquirtle[] = {
    {
        .iv = 140,
        .lvl = 43,
        .species = SPECIES_VICTREEBEL,
        .moves = {MOVE_SWORDS_DANCE, MOVE_RAZOR_LEAF, MOVE_SLUDGE_BOMB, MOVE_SLEEP_POWDER},
    },
    {
        .iv = 140,
        .lvl = 44,
        .species = SPECIES_PORYGON,
        .moves = {MOVE_THUNDERBOLT, MOVE_ICE_BEAM, MOVE_RECOVER, MOVE_REFLECT},
    },
    {
        .iv = 140,
        .lvl = 43,
        .species = SPECIES_PRIMEAPE,
        .moves = {MOVE_CROSS_CHOP, MOVE_DIG, MOVE_ROCK_SLIDE, MOVE_BODY_SLAM},
    },
    {
        .iv = 140,
        .lvl = 44,
        .species = SPECIES_ALAKAZAM,
        .moves = {MOVE_PSYCHIC, MOVE_DOUBLE_TEAM, MOVE_RECOVER, MOVE_THUNDER_WAVE},
    },
    {
        .iv = 140,
        .lvl = 46,
        .species = SPECIES_VAPOREON,
        .moves = {MOVE_SURF, MOVE_AURORA_BEAM, MOVE_QUICK_ATTACK, MOVE_REST},
    },
};

static const struct TrainerMonNoItemCustomMoves sParty_RivalSilphBulbasaur[] = {
    {
        .iv = 140,
        .lvl = 43,
        .species = SPECIES_PARASECT,
        .moves = {MOVE_SPORE, MOVE_SLASH, MOVE_GIGA_DRAIN, MOVE_LEECH_LIFE},
    },
    {
        .iv = 140,
        .lvl = 44,
        .species = SPECIES_GYARADOS,
        .moves = {MOVE_SURF, MOVE_ICE_BEAM, MOVE_DOUBLE_EDGE, MOVE_BITE},
    },
    {
        .iv = 140,
        .lvl = 43,
        .species = SPECIES_RHYDON,
        .moves = {MOVE_HORN_DRILL, MOVE_BODY_SLAM, MOVE_EARTHQUAKE, MOVE_ROCK_SLIDE},
    },
    {
        .iv = 140,
        .lvl = 44,
        .species = SPECIES_ALAKAZAM,
        .moves = {MOVE_PSYCHIC, MOVE_THUNDER_WAVE, MOVE_RECOVER, MOVE_FUTURE_SIGHT},
    },
    {
        .iv = 140,
        .lvl = 46,
        .species = SPECIES_JOLTEON,
        .moves = {MOVE_THUNDERBOLT, MOVE_DIG, MOVE_QUICK_ATTACK, MOVE_THUNDER_WAVE},
    },
};

static const struct TrainerMonNoItemCustomMoves sParty_RivalSilphCharmander[] = {
    {
        .iv = 140,
        .lvl = 43,
        .species = SPECIES_ELECTABUZZ,
        .moves = {MOVE_THUNDERBOLT, MOVE_THUNDER_WAVE, MOVE_PSYCHIC, MOVE_SWIFT},
    },
    {
        .iv = 140,
        .lvl = 44,
        .species = SPECIES_CLOYSTER,
        .moves = {MOVE_SELF_DESTRUCT, MOVE_TOXIC, MOVE_SURF, MOVE_ICE_BEAM},
    },
    {
        .iv = 140,
        .lvl = 43,
        .species = SPECIES_DODRIO,
        .moves = {MOVE_FLY, MOVE_SUBSTITUTE, MOVE_DRILL_PECK, MOVE_TRI_ATTACK},
    },
    {
        .iv = 140,
        .lvl = 44,
        .species = SPECIES_ALAKAZAM,
        .moves = {MOVE_PSYCHIC, MOVE_RECOVER, MOVE_THUNDER_WAVE, MOVE_REFLECT},
    },
    {
        .iv = 140,
        .lvl = 46,
        .species = SPECIES_FLAREON,
        .moves = {MOVE_FLAMETHROWER, MOVE_DIG, MOVE_SAND_ATTACK, MOVE_QUICK_ATTACK},
    },
};

static const struct TrainerMonNoItemCustomMoves sParty_RivalRoute22LateSquirtle[] = {
    {
        .iv = 180,
        .lvl = 53,
        .species = SPECIES_PIDGEOT,
        .moves = {MOVE_WING_ATTACK, MOVE_DOUBLE_EDGE, MOVE_TOXIC, MOVE_DOUBLE_TEAM},
    },
    {
        .iv = 180,
        .lvl = 54,
        .species = SPECIES_MACHAMP,
        .moves = {MOVE_CROSS_CHOP, MOVE_BODY_SLAM, MOVE_EARTHQUAKE, MOVE_ROCK_SLIDE},
    },
    {
        .iv = 180,
        .lvl = 54,
        .species = SPECIES_ALAKAZAM,
        .moves = {MOVE_PSYCHIC, MOVE_THUNDER_WAVE, MOVE_RECOVER, MOVE_REFLECT},
    },
    {
        .iv = 180,
        .lvl = 52,
        .species = SPECIES_NINETALES,
        .moves = {MOVE_FLAMETHROWER, MOVE_SOLAR_BEAM, MOVE_CONFUSE_RAY, MOVE_WILL_O_WISP},
    },
    {
        .iv = 180,
        .lvl = 52,
        .species = SPECIES_SCYTHER,
        .moves = {MOVE_SLASH, MOVE_WING_ATTACK, MOVE_SWORDS_DANCE, MOVE_AGILITY},
    },
    {
        .iv = 180,
        .lvl = 55,
        .species = SPECIES_VAPOREON,
        .moves = {MOVE_SURF, MOVE_ACID_ARMOR, MOVE_BITE, MOVE_ICE_BEAM},
    },
};

static const struct TrainerMonNoItemCustomMoves sParty_RivalRoute22LateBulbasaur[] = {
    {
        .iv = 180,
        .lvl = 55,
        .species = SPECIES_JOLTEON,
        .moves = {MOVE_PIN_MISSILE, MOVE_THUNDERBOLT, MOVE_THUNDER_WAVE, MOVE_HEADBUTT},
    },
    {
        .iv = 180,
        .lvl = 53,
        .species = SPECIES_PIDGEOT,
        .moves = {MOVE_DOUBLE_EDGE, MOVE_SKY_ATTACK, MOVE_TOXIC, MOVE_DOUBLE_TEAM},
    },
    {
        .iv = 180,
        .lvl = 52,
        .species = SPECIES_EXEGGUTOR,
        .moves = {MOVE_GIGA_DRAIN, MOVE_SOLAR_BEAM, MOVE_LEECH_SEED, MOVE_SLEEP_POWDER},
    },
    {
        .iv = 180,
        .lvl = 52,
        .species = SPECIES_MAROWAK,
        .moves = {MOVE_SWORDS_DANCE, MOVE_BONEMERANG, MOVE_BLIZZARD, MOVE_ROCK_SLIDE},
    },
    {
        .iv = 180,
        .lvl = 54,
        .species = SPECIES_ARCANINE,
        .moves = {MOVE_FLAMETHROWER, MOVE_HYPER_BEAM, MOVE_DIG, MOVE_REFLECT},
    },
    {
        .iv = 180,
        .lvl = 54,
        .species = SPECIES_ALAKAZAM,
        .moves = {MOVE_PSYCHIC, MOVE_THUNDER_WAVE, MOVE_RECOVER, MOVE_REFLECT},
    },
};

static const struct TrainerMonNoItemCustomMoves sParty_RivalRoute22LateCharmander[] = {
    {
        .iv = 180,
        .lvl = 54,
        .species = SPECIES_FEAROW,
        .moves = {MOVE_SKY_ATTACK, MOVE_DOUBLE_EDGE, MOVE_TOXIC, MOVE_DOUBLE_TEAM},
    },
    {
        .iv = 180,
        .lvl = 52,
        .species = SPECIES_MAGNETON,
        .moves = {MOVE_THUNDERBOLT, MOVE_THUNDER_WAVE, MOVE_TRI_ATTACK, MOVE_SCREECH},
    },
    {
        .iv = 180,
        .lvl = 53,
        .species = SPECIES_GOLDUCK,
        .moves = {MOVE_SURF, MOVE_ICE_BEAM, MOVE_CONFUSION, MOVE_SCREECH},
    },
    {
        .iv = 180,
        .lvl = 54,
        .species = SPECIES_ALAKAZAM,
        .moves = {MOVE_PSYCHIC, MOVE_THUNDER_WAVE, MOVE_RECOVER, MOVE_FUTURE_SIGHT},
    },
    {
        .iv = 180,
        .lvl = 52,
        .species = SPECIES_MAROWAK,
        .moves = {MOVE_BLIZZARD, MOVE_FLAMETHROWER, MOVE_EARTHQUAKE, MOVE_ROCK_SLIDE},
    },
    {
        .iv = 180,
        .lvl = 55,
        .species = SPECIES_FLAREON,
        .moves = {MOVE_QUICK_ATTACK, MOVE_FLAMETHROWER, MOVE_DIG, MOVE_SUBSTITUTE},
    },
};

static const struct TrainerMonItemCustomMoves sParty_ChampionFirstSquirtle[] = {
    {
        .iv = 250,
        .lvl = 60,
        .species = SPECIES_MACHAMP,
        .heldItem = ITEM_QUICK_CLAW,
        .moves = {MOVE_CROSS_CHOP, MOVE_EARTHQUAKE, MOVE_ROCK_SLIDE, MOVE_BODY_SLAM},
    },
    {
        .iv = 250,
        .lvl = 61,
        .species = SPECIES_PIDGEOT,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_WING_ATTACK, MOVE_TOXIC, MOVE_HYPER_BEAM, MOVE_DOUBLE_TEAM},
    },
    {
        .iv = 250,
        .lvl = 62,
        .species = SPECIES_NINETALES,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_FLAMETHROWER, MOVE_SOLAR_BEAM, MOVE_CONFUSE_RAY, MOVE_WILL_O_WISP},
    },
    {
        .iv = 250,
        .lvl = 62,
        .species = SPECIES_VICTREEBEL,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_GIGA_DRAIN, MOVE_SLUDGE_BOMB, MOVE_SLEEP_POWDER, MOVE_RAZOR_LEAF},
    },
    {
        .iv = 250,
        .lvl = 63,
        .species = SPECIES_ALAKAZAM,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_PSYCHIC, MOVE_RECOVER, MOVE_DOUBLE_TEAM, MOVE_REFLECT},
    },
    {
        .iv = 250,
        .lvl = 65,
        .species = SPECIES_VAPOREON,
        .heldItem = ITEM_SITRUS_BERRY,
        .moves = {MOVE_BLIZZARD, MOVE_REFLECT, MOVE_SURF, MOVE_ACID_ARMOR},
    },
};

static const struct TrainerMonItemCustomMoves sParty_ChampionFirstBulbasaur[] = {
    {
        .iv = 250,
        .lvl = 63,
        .species = SPECIES_ALAKAZAM,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_PSYCHIC, MOVE_THUNDER_WAVE, MOVE_RECOVER, MOVE_DOUBLE_TEAM},
    },
    {
        .iv = 250,
        .lvl = 60,
        .species = SPECIES_RHYDON,
        .heldItem = ITEM_QUICK_CLAW,
        .moves = {MOVE_EARTHQUAKE, MOVE_ROCK_SLIDE, MOVE_HORN_DRILL, MOVE_SUBMISSION},
    },
    {
        .iv = 250,
        .lvl = 61,
        .species = SPECIES_GYARADOS,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_SURF, MOVE_BLIZZARD, MOVE_HYPER_BEAM, MOVE_BODY_SLAM},
    },
    {
        .iv = 250,
        .lvl = 63,
        .species = SPECIES_ARCANINE,
        .heldItem = ITEM_CHESTO_BERRY,
        .moves = {MOVE_FIRE_BLAST, MOVE_DIG, MOVE_REST, MOVE_HYPER_BEAM},
    },
    {
        .iv = 250,
        .lvl = 62,
        .species = SPECIES_EXEGGUTOR,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_GIGA_DRAIN, MOVE_PSYCHIC, MOVE_SLEEP_POWDER, MOVE_REFLECT},
    },
    {
        .iv = 250,
        .lvl = 65,
        .species = SPECIES_JOLTEON,
        .heldItem = ITEM_SITRUS_BERRY,
        .moves = {MOVE_THUNDERBOLT, MOVE_DOUBLE_TEAM, MOVE_HEADBUTT, MOVE_PIN_MISSILE},
    },
};

static const struct TrainerMonItemCustomMoves sParty_ChampionFirstCharmander[] = {
    {
        .iv = 250,
        .lvl = 62,
        .species = SPECIES_MAGNETON,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_THUNDERBOLT, MOVE_THUNDER_WAVE, MOVE_REFLECT, MOVE_TRI_ATTACK},
    },
    {
        .iv = 250,
        .lvl = 61,
        .species = SPECIES_DODRIO,
        .heldItem = ITEM_SHARP_BEAK,
        .moves = {MOVE_DRILL_PECK, MOVE_HYPER_BEAM, MOVE_DOUBLE_TEAM, MOVE_TRI_ATTACK},
    },
    {
        .iv = 250,
        .lvl = 63,
        .species = SPECIES_ALAKAZAM,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_PSYCHIC, MOVE_THUNDER_WAVE, MOVE_RECOVER, MOVE_REFLECT},
    },
    {
        .iv = 250,
        .lvl = 60,
        .species = SPECIES_SANDSLASH,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_EARTHQUAKE, MOVE_ROCK_SLIDE, MOVE_SLASH, MOVE_SWIFT},
    },
    {
        .iv = 250,
        .lvl = 62,
        .species = SPECIES_CLOYSTER,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_SURF, MOVE_ICE_BEAM, MOVE_EXPLOSION, MOVE_DOUBLE_TEAM},
    },
    {
        .iv = 250,
        .lvl = 65,
        .species = SPECIES_FLAREON,
        .heldItem = ITEM_SITRUS_BERRY,
        .moves = {MOVE_REFLECT, MOVE_BODY_SLAM, MOVE_DIG, MOVE_FLAMETHROWER},
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_ChannelerPatricia[] = {
    {
        .iv = 0,
        .lvl = 22,
        .species = SPECIES_GASTLY,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_ChannelerCarly[] = {
    {
        .iv = 0,
        .lvl = 24,
        .species = SPECIES_GASTLY,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_ChannelerHope[] = {
    {
        .iv = 0,
        .lvl = 26,
        .species = SPECIES_GASTLY,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_ChannelerPaula[] = {
    {
        .iv = 0,
        .lvl = 26,
        .species = SPECIES_VULPIX,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_ChannelerLaurel[] = {
    {
        .iv = 0,
        .lvl = 28,
        .species = SPECIES_GASTLY,
    },
    {
        .iv = 0,
        .lvl = 28,
        .species = SPECIES_DROWZEE,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_ChannelerJody[] = {
    {
        .iv = 0,
        .lvl = 29,
        .species = SPECIES_HAUNTER,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_ChannelerTammy[] = {
    {
        .iv = 0,
        .lvl = 28,
        .species = SPECIES_HAUNTER,
    },
    {
        .iv = 0,
        .lvl = 28,
        .species = SPECIES_HYPNO,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_ChannelerRuth[] = {
    {
        .iv = 0,
        .lvl = 30,
        .species = SPECIES_GASTLY,
    },
    {
        .iv = 0,
        .lvl = 30,
        .species = SPECIES_NINETALES,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_ChannelerKarina[] = {
    {
        .iv = 0,
        .lvl = 30,
        .species = SPECIES_MR_MIME,
    },
    {
        .iv = 0,
        .lvl = 30,
        .species = SPECIES_GASTLY,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_ChannelerJanae[] = {
    {
        .iv = 0,
        .lvl = 22,
        .species = SPECIES_GASTLY,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_ChannelerAngelica[] = {
    {
        .iv = 0,
        .lvl = 32,
        .species = SPECIES_GASTLY,
    },
    {
        .iv = 0,
        .lvl = 32,
        .species = SPECIES_DROWZEE,
    },
    {
        .iv = 0,
        .lvl = 32,
        .species = SPECIES_HAUNTER,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_ChannelerEmilia[] = {
    {
        .iv = 0,
        .lvl = 35,
        .species = SPECIES_HAUNTER,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_ChannelerJennifer[] = {
    {
        .iv = 0,
        .lvl = 33,
        .species = SPECIES_HYPNO,
    },
    {
        .iv = 0,
        .lvl = 33,
        .species = SPECIES_HAUNTER,
    },
    {
        .iv = 0,
        .lvl = 33,
        .species = SPECIES_NINETALES,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_Channeler1[] = {
    {
        .iv = 0,
        .lvl = 28,
        .species = SPECIES_HAUNTER,
    },
    {
        .iv = 0,
        .lvl = 28,
        .species = SPECIES_HYPNO,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_Channeler2[] = {
    {
        .iv = 0,
        .lvl = 24,
        .species = SPECIES_GASTLY,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_Channeler3[] = {
    {
        .iv = 0,
        .lvl = 30,
        .species = SPECIES_GASTLY,
    },
    {
        .iv = 0,
        .lvl = 30,
        .species = SPECIES_NINETALES,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_Channeler4[] = {
    {
        .iv = 0,
        .lvl = 30,
        .species = SPECIES_MR_MIME,
    },
    {
        .iv = 0,
        .lvl = 30,
        .species = SPECIES_GASTLY,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_Channeler5[] = {
    {
        .iv = 0,
        .lvl = 28,
        .species = SPECIES_VULPIX,
    },
    {
        .iv = 0,
        .lvl = 28,
        .species = SPECIES_HAUNTER,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_Channeler6[] = {
    {
        .iv = 0,
        .lvl = 32,
        .species = SPECIES_GASTLY,
    },
    {
        .iv = 0,
        .lvl = 32,
        .species = SPECIES_DROWZEE,
    },
    {
        .iv = 0,
        .lvl = 32,
        .species = SPECIES_HAUNTER,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_Channeler7[] = {
    {
        .iv = 0,
        .lvl = 35,
        .species = SPECIES_HAUNTER,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_Channeler8[] = {
    {
        .iv = 0,
        .lvl = 33,
        .species = SPECIES_HYPNO,
    },
    {
        .iv = 0,
        .lvl = 33,
        .species = SPECIES_HAUNTER,
    },
    {
        .iv = 0,
        .lvl = 33,
        .species = SPECIES_NINETALES,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_ChannelerAmanda[] = {
    {
        .iv = 0,
        .lvl = 44,
        .species = SPECIES_HAUNTER,
    },
    {
        .iv = 0,
        .lvl = 44,
        .species = SPECIES_NINETALES,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_ChannelerStacy[] = {
    {
        .iv = 0,
        .lvl = 45,
        .species = SPECIES_HYPNO,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_ChannelerTasha[] = {
    {
        .iv = 0,
        .lvl = 43,
        .species = SPECIES_HYPNO,
    },
    {
        .iv = 0,
        .lvl = 43,
        .species = SPECIES_HAUNTER,
    },
    {
        .iv = 0,
        .lvl = 43,
        .species = SPECIES_KADABRA,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_HikerJeremy[] = {
    {
        .iv = 0,
        .lvl = 23,
        .species = SPECIES_MACHOP,
    },
    {
        .iv = 0,
        .lvl = 23,
        .species = SPECIES_ONIX,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_PicnickerAlma[] = {
    {
        .iv = 0,
        .lvl = 29,
        .species = SPECIES_POLIWHIRL,
    },
    {
        .iv = 0,
        .lvl = 29,
        .species = SPECIES_SEADRA,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_PicnickerSusie[] = {
    {
        .iv = 0,
        .lvl = 24,
        .species = SPECIES_PIDGEY,
    },
    {
        .iv = 0,
        .lvl = 24,
        .species = SPECIES_MEOWTH,
    },
    {
        .iv = 0,
        .lvl = 24,
        .species = SPECIES_RATTATA,
    },
    {
        .iv = 0,
        .lvl = 24,
        .species = SPECIES_PIKACHU,
    },
    {
        .iv = 0,
        .lvl = 24,
        .species = SPECIES_MEOWTH,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_PicnickerValerie[] = {
    {
        .iv = 0,
        .lvl = 29,
        .species = SPECIES_POLIWHIRL,
    },
    {
        .iv = 0,
        .lvl = 29,
        .species = SPECIES_SEAKING,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_PicnickerGwen[] = {
    {
        .iv = 0,
        .lvl = 28,
        .species = SPECIES_TANGELA,
    },
    {
        .iv = 0,
        .lvl = 28,
        .species = SPECIES_PERSIAN,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_BikerVirgil[] = {
    {
        .iv = 0,
        .lvl = 33,
        .species = SPECIES_WEEZING,
    },
    {
        .iv = 0,
        .lvl = 33,
        .species = SPECIES_KOFFING,
    },
    {
        .iv = 0,
        .lvl = 33,
        .species = SPECIES_WEEZING,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_CamperFlint[] = {
    {
        .iv = 0,
        .lvl = 15,
        .species = SPECIES_DIGLETT,
    },
    {
        .iv = 0,
        .lvl = 15,
        .species = SPECIES_PSYDUCK,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_PicnickerMissy[] = {
    {
        .iv = 0,
        .lvl = 41,
        .species = SPECIES_SEAKING,
    },
    {
        .iv = 0,
        .lvl = 41,
        .species = SPECIES_SEAKING,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_PicnickerIrene[] = {
    {
        .iv = 0,
        .lvl = 40,
        .species = SPECIES_TENTACRUEL,
    },
    {
        .iv = 0,
        .lvl = 40,
        .species = SPECIES_SEADRA,
    },
    {
        .iv = 0,
        .lvl = 40,
        .species = SPECIES_DEWGONG,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_PicnickerDana[] = {
    {
        .iv = 0,
        .lvl = 23,
        .species = SPECIES_MEOWTH,
    },
    {
        .iv = 0,
        .lvl = 23,
        .species = SPECIES_WARTORTLE,
    },
    {
        .iv = 0,
        .lvl = 23,
        .species = SPECIES_FEAROW,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_PicnickerAriana[] = {
    {
        .iv = 0,
        .lvl = 23,
        .species = SPECIES_PIDGEOTTO,
    },
    {
        .iv = 0,
        .lvl = 23,
        .species = SPECIES_RATICATE,
    },
    {
        .iv = 0,
        .lvl = 23,
        .species = SPECIES_NIDORINA,
    },
    {
        .iv = 0,
        .lvl = 23,
        .species = SPECIES_WEEPINBELL,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_PicnickerLeah[] = {
    {
        .iv = 0,
        .lvl = 24,
        .species = SPECIES_WEEPINBELL,
    },
    {
        .iv = 0,
        .lvl = 24,
        .species = SPECIES_CLEFAIRY,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_CamperJustin[] = {
    {
        .iv = 0,
        .lvl = 29,
        .species = SPECIES_NIDORINA,
    },
    {
        .iv = 0,
        .lvl = 29,
        .species = SPECIES_NIDORINO,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_PicnickerYazmin[] = {
    {
        .iv = 0,
        .lvl = 35,
        .species = SPECIES_TANGELA,
    },
    {
        .iv = 0,
        .lvl = 35,
        .species = SPECIES_PONYTA,
    },
    {
        .iv = 0,
        .lvl = 35,
        .species = SPECIES_SANDSLASH,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_PicnickerKindra[] = {
    {
        .iv = 0,
        .lvl = 34,
        .species = SPECIES_PSYDUCK,
    },
    {
        .iv = 0,
        .lvl = 34,
        .species = SPECIES_PERSIAN,
    },
    {
        .iv = 0,
        .lvl = 34,
        .species = SPECIES_GOLDUCK,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_PicnickerBecky[] = {
    {
        .iv = 0,
        .lvl = 29,
        .species = SPECIES_PIKACHU,
    },
    {
        .iv = 0,
        .lvl = 29,
        .species = SPECIES_RAICHU,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_PicnickerCelia[] = {
    {
        .iv = 0,
        .lvl = 38,
        .species = SPECIES_CLEFABLE,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_GentlemanBrooks[] = {
    {
        .iv = 0,
        .lvl = 23,
        .species = SPECIES_PIKACHU,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_GentlemanLamar[] = {
    {
        .iv = 0,
        .lvl = 18,
        .species = SPECIES_GROWLITHE,
    },
    {
        .iv = 0,
        .lvl = 18,
        .species = SPECIES_PONYTA,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_TwinsEliAnne[] = {
    {
        .iv = 0,
        .lvl = 22,
        .species = SPECIES_CLEFAIRY,
    },
    {
        .iv = 0,
        .lvl = 22,
        .species = SPECIES_JIGGLYPUFF,
    },
};

static const struct TrainerMonNoItemCustomMoves sParty_CoolCoupleRayTyra[] = {
    {
        .iv = 100,
        .lvl = 45,
        .species = SPECIES_NIDOQUEEN,
        .moves = {MOVE_SUPERPOWER, MOVE_BODY_SLAM, MOVE_DOUBLE_KICK, MOVE_POISON_STING},
    },
    {
        .iv = 100,
        .lvl = 45,
        .species = SPECIES_NIDOKING,
        .moves = {MOVE_MEGAHORN, MOVE_THRASH, MOVE_DOUBLE_KICK, MOVE_POISON_STING},
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_YoungCoupleGiaJes[] = {
    {
        .iv = 0,
        .lvl = 24,
        .species = SPECIES_NIDORAN_M,
    },
    {
        .iv = 0,
        .lvl = 24,
        .species = SPECIES_NIDORAN_F,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_TwinsKiriJan[] = {
    {
        .iv = 0,
        .lvl = 29,
        .species = SPECIES_CHARMANDER,
    },
    {
        .iv = 0,
        .lvl = 29,
        .species = SPECIES_SQUIRTLE,
    },
};

static const struct TrainerMonItemDefaultMoves sParty_CrushKinRonMya[] = {
    {
        .iv = 50,
        .lvl = 29,
        .species = SPECIES_HITMONCHAN,
        .heldItem = ITEM_BLACK_BELT,
    },
    {
        .iv = 50,
        .lvl = 29,
        .species = SPECIES_HITMONLEE,
        .heldItem = ITEM_BLACK_BELT,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_YoungCoupleLeaJed[] = {
    {
        .iv = 0,
        .lvl = 29,
        .species = SPECIES_RAPIDASH,
    },
    {
        .iv = 0,
        .lvl = 29,
        .species = SPECIES_NINETALES,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_SisAndBroLiaLuc[] = {
    {
        .iv = 0,
        .lvl = 30,
        .species = SPECIES_GOLDEEN,
    },
    {
        .iv = 0,
        .lvl = 30,
        .species = SPECIES_SEAKING,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_SisAndBroLilIan[] = {
    {
        .iv = 0,
        .lvl = 33,
        .species = SPECIES_SEADRA,
    },
    {
        .iv = 0,
        .lvl = 33,
        .species = SPECIES_STARMIE,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_BugCatcher3[] = {DUMMY_TRAINER_MON};
static const struct TrainerMonNoItemDefaultMoves sParty_BugCatcher4[] = {DUMMY_TRAINER_MON};
static const struct TrainerMonNoItemDefaultMoves sParty_BugCatcher5[] = {DUMMY_TRAINER_MON};
static const struct TrainerMonNoItemDefaultMoves sParty_BugCatcher6[] = {DUMMY_TRAINER_MON};
static const struct TrainerMonNoItemDefaultMoves sParty_BugCatcher7[] = {DUMMY_TRAINER_MON};
static const struct TrainerMonNoItemDefaultMoves sParty_BugCatcher8[] = {DUMMY_TRAINER_MON};

static const struct TrainerMonNoItemDefaultMoves sParty_YoungsterBen3[] = {
    {
        .iv = 0,
        .lvl = 28,
        .species = SPECIES_RATICATE,
    },
    {
        .iv = 0,
        .lvl = 28,
        .species = SPECIES_ARBOK,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_YoungsterBen4[] = {
    {
        .iv = 0,
        .lvl = 48,
        .species = SPECIES_RATICATE,
    },
    {
        .iv = 0,
        .lvl = 48,
        .species = SPECIES_ARBOK,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_YoungsterChad2[] = {
    {
        .iv = 0,
        .lvl = 22,
        .species = SPECIES_ARBOK,
    },
    {
        .iv = 0,
        .lvl = 22,
        .species = SPECIES_SANDSLASH,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_LassReli2[] = {
    {
        .iv = 0,
        .lvl = 20,
        .species = SPECIES_WIGGLYTUFF,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_LassReli3[] = {
    {
        .iv = 0,
        .lvl = 28,
        .species = SPECIES_WIGGLYTUFF,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_YoungsterTimmy2[] = {
    {
        .iv = 0,
        .lvl = 21,
        .species = SPECIES_EKANS,
    },
    {
        .iv = 0,
        .lvl = 21,
        .species = SPECIES_SANDSHREW,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_YoungsterTimmy3[] = {
    {
        .iv = 0,
        .lvl = 29,
        .species = SPECIES_ARBOK,
    },
    {
        .iv = 0,
        .lvl = 29,
        .species = SPECIES_SANDSLASH,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_YoungsterTimmy4[] = {
    {
        .iv = 0,
        .lvl = 54,
        .species = SPECIES_LINOONE,
    },
    {
        .iv = 0,
        .lvl = 54,
        .species = SPECIES_SANDSLASH,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_YoungsterChad3[] = {
    {
        .iv = 0,
        .lvl = 30,
        .species = SPECIES_ARBOK,
    },
    {
        .iv = 0,
        .lvl = 30,
        .species = SPECIES_SANDSLASH,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_LassJanice2[] = {
    {
        .iv = 0,
        .lvl = 20,
        .species = SPECIES_PIDGEOTTO,
    },
    {
        .iv = 0,
        .lvl = 20,
        .species = SPECIES_PIDGEOTTO,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_LassJanice3[] = {
    {
        .iv = 0,
        .lvl = 28,
        .species = SPECIES_PIDGEOTTO,
    },
    {
        .iv = 0,
        .lvl = 28,
        .species = SPECIES_PIDGEOTTO,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_YoungsterChad4[] = {
    {
        .iv = 0,
        .lvl = 50,
        .species = SPECIES_ARBOK,
    },
    {
        .iv = 0,
        .lvl = 50,
        .species = SPECIES_SANDSLASH,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_HikerFranklin2[] = {
    {
        .iv = 0,
        .lvl = 26,
        .species = SPECIES_MACHOP,
    },
    {
        .iv = 0,
        .lvl = 26,
        .species = SPECIES_GRAVELER,
    },
};

static const struct TrainerMonItemCustomMoves sParty_ProfOakBulbasaur[] = {
    {
        .iv = 255,
        .lvl = 69,
        .species = SPECIES_TAUROS,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_HYPER_BEAM, MOVE_EARTHQUAKE, MOVE_BLIZZARD, MOVE_THUNDER},
    },
    {
        .iv = 255,
        .lvl = 69,
        .species = SPECIES_MUK,
        .heldItem = ITEM_LEFTOVERS,
        .moves = {MOVE_SLUDGE_BOMB, MOVE_EARTHQUAKE, MOVE_SHADOW_BALL, MOVE_HYPER_BEAM},
    },
    {
        .iv = 255,
        .lvl = 69,
        .species = SPECIES_MR_MIME,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_PSYCHIC, MOVE_THUNDERBOLT, MOVE_SHADOW_BALL, MOVE_CALM_MIND},
    },
    {
        .iv = 255,
        .lvl = 69,
        .species = SPECIES_ELECTRODE,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_THUNDERBOLT, MOVE_THUNDER, MOVE_EXPLOSION, MOVE_REFLECT},
    },
    {
        .iv = 255,
        .lvl = 70,
        .species = SPECIES_CHARIZARD,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_FIRE_BLAST, MOVE_EARTHQUAKE, MOVE_SLASH, MOVE_DOUBLE_TEAM},
    },
    {
        .iv = 255,
        .lvl = 70,
        .species = SPECIES_BLASTOISE,
        .heldItem = ITEM_SITRUS_BERRY,
        .moves = {MOVE_REFLECT, MOVE_EARTHQUAKE, MOVE_ICE_BEAM, MOVE_HYDRO_PUMP},
    },
};
static const struct TrainerMonNoItemDefaultMoves sParty_PlayerBrendan[] = {DUMMY_TRAINER_MON};
static const struct TrainerMonNoItemDefaultMoves sParty_PlayerMay[] = {DUMMY_TRAINER_MON};
static const struct TrainerMonNoItemDefaultMoves sParty_PlayerRed[] = {DUMMY_TRAINER_MON};
static const struct TrainerMonNoItemDefaultMoves sParty_PlayerLeaf[] = {DUMMY_TRAINER_MON};

static const struct TrainerMonNoItemDefaultMoves sParty_TeamRocketGrunt42[] = {
    {
        .iv = 0,
        .lvl = 53,
        .species = SPECIES_FORRETRESS,
    },
    {
        .iv = 0,
        .lvl = 56,
        .species = SPECIES_HOUNDOOM,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_PsychicJaclyn[] = {
    {
        .iv = 0,
        .lvl = 54,
        .species = SPECIES_GIRAFARIG,
    },
    {
        .iv = 0,
        .lvl = 55,
        .species = SPECIES_MEDICHAM,
    },
    {
        .iv = 0,
        .lvl = 56,
        .species = SPECIES_ESPEON,
    },
};

static const struct TrainerMonItemDefaultMoves sParty_CrushGirlSharon[] = {
    {
        .iv = 50,
        .lvl = 33,
        .species = SPECIES_MACHOP,
        .heldItem = ITEM_BLACK_BELT,
    },
    {
        .iv = 50,
        .lvl = 35,
        .species = SPECIES_MANKEY,
        .heldItem = ITEM_BLACK_BELT,
    },
    {
        .iv = 50,
        .lvl = 37,
        .species = SPECIES_MACHOKE,
        .heldItem = ITEM_BLACK_BELT,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_TuberAmira[] = {
    {
        .iv = 0,
        .lvl = 33,
        .species = SPECIES_POLIWAG,
    },
    {
        .iv = 0,
        .lvl = 34,
        .species = SPECIES_PSYDUCK,
    },
    {
        .iv = 0,
        .lvl = 35,
        .species = SPECIES_POLIWHIRL,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_PkmnBreederAlize[] = {
    {
        .iv = 0,
        .lvl = 53,
        .species = SPECIES_MILTANK,
    },
    {
        .iv = 0,
        .lvl = 54,
        .species = SPECIES_BLISSEY,
    },
    {
        .iv = 0,
        .lvl = 55,
        .species = SPECIES_FURRET,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_PkmnRangerNicolas[] = {
    {
        .iv = 0,
        .lvl = 56,
        .species = SPECIES_LUDICOLO,
    },
    {
        .iv = 0,
        .lvl = 59,
        .species = SPECIES_SWELLOW,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_PkmnRangerMadeline[] = {
    {
        .iv = 0,
        .lvl = 56,
        .species = SPECIES_TROPIUS,
    },
    {
        .iv = 0,
        .lvl = 59,
        .species = SPECIES_XATU,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_AromaLadyNikki[] = {
    {
        .iv = 0,
        .lvl = 36,
        .species = SPECIES_TANGELA,
    },
    {
        .iv = 0,
        .lvl = 37,
        .species = SPECIES_WEEPINBELL,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_RuinManiacStanly[] = {
    {
        .iv = 0,
        .lvl = 54,
        .species = SPECIES_RELICANTH,
    },
    {
        .iv = 0,
        .lvl = 55,
        .species = SPECIES_MAWILE,
    },
    {
        .iv = 0,
        .lvl = 56,
        .species = SPECIES_NOSEPASS,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_LadyJacki[] = {
    {
        .iv = 0,
        .lvl = 53,
        .species = SPECIES_TOGETIC,
    },
    {
        .iv = 0,
        .lvl = 56,
        .species = SPECIES_JUMPLUFF,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_PainterDaisy[] = {
    {
        .iv = 0,
        .lvl = 55,
        .species = SPECIES_BELLOSSOM,
    },
};

// FRLG Legacy: the three Three Island bikers used to run an identical
// Sandslash + Machoke team. Each now fields a distinct biker-gang roster so the
// gauntlet has some variety (the lead goon gets a third mon).
static const struct TrainerMonNoItemDefaultMoves sParty_BikerGoon[] = {
    {
        .iv = 0,
        .lvl = 29,
        .species = SPECIES_ARBOK,
    },
    {
        .iv = 0,
        .lvl = 30,
        .species = SPECIES_GOLBAT,
    },
    {
        .iv = 0,
        .lvl = 31,
        .species = SPECIES_GRIMER,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_BikerGoon2[] = {
    {
        .iv = 0,
        .lvl = 29,
        .species = SPECIES_MACHOP,
    },
    {
        .iv = 0,
        .lvl = 31,
        .species = SPECIES_KOFFING,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_BikerGoon3[] = {
    {
        .iv = 0,
        .lvl = 28,
        .species = SPECIES_ZUBAT,
    },
    {
        .iv = 0,
        .lvl = 30,
        .species = SPECIES_MACHOKE,
    },
    {
        .iv = 0,
        .lvl = 31,
        .species = SPECIES_KOFFING,
    },
};

static const struct TrainerMonItemCustomMoves sParty_ProfOakCharmander[] = {
    {
        .iv = 255,
        .lvl = 69,
        .species = SPECIES_TAUROS,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_HYPER_BEAM, MOVE_EARTHQUAKE, MOVE_BLIZZARD, MOVE_THUNDER},
    },
    {
        .iv = 255,
        .lvl = 69,
        .species = SPECIES_MUK,
        .heldItem = ITEM_LEFTOVERS,
        .moves = {MOVE_SLUDGE_BOMB, MOVE_EARTHQUAKE, MOVE_SHADOW_BALL, MOVE_HYPER_BEAM},
    },
    {
        .iv = 255,
        .lvl = 69,
        .species = SPECIES_MR_MIME,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_PSYCHIC, MOVE_THUNDERBOLT, MOVE_SHADOW_BALL, MOVE_CALM_MIND},
    },
    {
        .iv = 255,
        .lvl = 69,
        .species = SPECIES_ELECTRODE,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_THUNDERBOLT, MOVE_THUNDER, MOVE_EXPLOSION, MOVE_REFLECT},
    },
    {
        .iv = 255,
        .lvl = 70,
        .species = SPECIES_VENUSAUR,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_SLUDGE, MOVE_SWORDS_DANCE, MOVE_EARTHQUAKE, MOVE_SLEEP_POWDER},
    },
    {
        .iv = 255,
        .lvl = 70,
        .species = SPECIES_BLASTOISE,
        .heldItem = ITEM_SITRUS_BERRY,
        .moves = {MOVE_REFLECT, MOVE_EARTHQUAKE, MOVE_ICE_BEAM, MOVE_HYDRO_PUMP},
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_BugCatcherAnthony[] = {
    {
        .iv = 0,
        .lvl = 6,
        .species = SPECIES_CATERPIE,
    },
    {
        .iv = 0,
        .lvl = 6,
        .species = SPECIES_WEEDLE,
    },
    {
        .iv = 0,
        .lvl = 6,
        .species = SPECIES_CATERPIE,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_BugCatcherCharlie[] = {
    {
        .iv = 0,
        .lvl = 7,
        .species = SPECIES_METAPOD,
    },
    {
        .iv = 0,
        .lvl = 6,
        .species = SPECIES_CATERPIE,
    },
    {
        .iv = 0,
        .lvl = 7,
        .species = SPECIES_KAKUNA,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_TwinsEliAnne2[] = {
    {
        .iv = 60,
        .lvl = 28,
        .species = SPECIES_CLEFAIRY,
    },
    {
        .iv = 60,
        .lvl = 28,
        .species = SPECIES_JIGGLYPUFF,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_YoungsterJohnson[] = {
    {
        .iv = 0,
        .lvl = 33,
        .species = SPECIES_EKANS,
    },
    {
        .iv = 0,
        .lvl = 33,
        .species = SPECIES_EKANS,
    },
    {
        .iv = 0,
        .lvl = 34,
        .species = SPECIES_RATICATE,
    },
};

static const struct TrainerMonNoItemCustomMoves sParty_BikerRicardo[] = {
    {
        .iv = 0,
        .lvl = 22,
        .species = SPECIES_KOFFING,
        .moves = {MOVE_SLUDGE, MOVE_SMOG, MOVE_TACKLE, MOVE_POISON_GAS},
    },
    {
        .iv = 0,
        .lvl = 22,
        .species = SPECIES_KOFFING,
        .moves = {MOVE_SLUDGE, MOVE_SMOG, MOVE_TACKLE, MOVE_POISON_GAS},
    },
    {
        .iv = 0,
        .lvl = 23,
        .species = SPECIES_GRIMER,
        .moves = {MOVE_MINIMIZE, MOVE_SLUDGE, MOVE_DISABLE, MOVE_POUND},
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_BikerJaren[] = {
    {
        .iv = 0,
        .lvl = 24,
        .species = SPECIES_GRIMER,
    },
    {
        .iv = 0,
        .lvl = 24,
        .species = SPECIES_GRIMER,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_TeamRocketGrunt43[] = {
    {
        .iv = 0,
        .lvl = 34,
        .species = SPECIES_ZUBAT,
    },
    {
        .iv = 0,
        .lvl = 36,
        .species = SPECIES_GRIMER,
    },
    {
        .iv = 0,
        .lvl = 37,
        .species = SPECIES_KOFFING,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_TeamRocketGrunt44[] = {
    {
        .iv = 0,
        .lvl = 33,
        .species = SPECIES_EKANS,
    },
    {
        .iv = 0,
        .lvl = 34,
        .species = SPECIES_DROWZEE,
    },
    {
        .iv = 0,
        .lvl = 35,
        .species = SPECIES_RATICATE,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_TeamRocketGrunt45[] = {
    {
        .iv = 0,
        .lvl = 52,
        .species = SPECIES_SKARMORY,
    },
    {
        .iv = 0,
        .lvl = 53,
        .species = SPECIES_HOUNDOOM,
    },
    {
        .iv = 0,
        .lvl = 54,
        .species = SPECIES_SNEASEL,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_TeamRocketGrunt46[] = {
    {
        .iv = 0,
        .lvl = 54,
        .species = SPECIES_ARIADOS,
    },
    {
        .iv = 0,
        .lvl = 55,
        .species = SPECIES_MIGHTYENA,
    },
    {
        .iv = 0,
        .lvl = 56,
        .species = SPECIES_FORRETRESS,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_TeamRocketGrunt47[] = {
    {
        .iv = 0,
        .lvl = 53,
        .species = SPECIES_GOLBAT,
    },
    {
        .iv = 0,
        .lvl = 54,
        .species = SPECIES_WEEZING,
    },
    {
        .iv = 0,
        .lvl = 55,
        .species = SPECIES_SNEASEL,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_TeamRocketGrunt48[] = {
    {
        .iv = 0,
        .lvl = 53,
        .species = SPECIES_CROBAT,
    },
    {
        .iv = 0,
        .lvl = 56,
        .species = SPECIES_SABLEYE,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_TeamRocketAdmin[] = {
    {
        .iv = 0,
        .lvl = 53,
        .species = SPECIES_DUSCLOPS,
    },
    {
        .iv = 0,
        .lvl = 54,
        .species = SPECIES_MUK,
    },
    {
        .iv = 0,
        .lvl = 55,
        .species = SPECIES_CROBAT,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_TeamRocketAdmin2[] = {
    {
        .iv = 0,
        .lvl = 53,
        .species = SPECIES_SKARMORY,
    },
    {
        .iv = 0,
        .lvl = 54,
        .species = SPECIES_SNEASEL,
    },
    {
        .iv = 0,
        .lvl = 55,
        .species = SPECIES_ARIADOS,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_ScientistGideon[] = {
    {
        .iv = 0,
        .lvl = 53,
        .species = SPECIES_MAGCARGO,
    },
    {
        .iv = 0,
        .lvl = 54,
        .species = SPECIES_ELECTRODE,
    },
    {
        .iv = 0,
        .lvl = 53,
        .species = SPECIES_AMPHAROS,
    },
    {
        .iv = 0,
        .lvl = 54,
        .species = SPECIES_PORYGON2,
    },
    {
        .iv = 0,
        .lvl = 55,
        .species = SPECIES_FORRETRESS,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_SwimmerFemaleAmara[] = {
    {
        .iv = 0,
        .lvl = 34,
        .species = SPECIES_SEEL,
    },
    {
        .iv = 0,
        .lvl = 35,
        .species = SPECIES_SLOWPOKE,
    },
    {
        .iv = 0,
        .lvl = 36,
        .species = SPECIES_DEWGONG,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_SwimmerFemaleMaria[] = {
    {
        .iv = 0,
        .lvl = 34,
        .species = SPECIES_TENTACOOL,
    },
    {
        .iv = 0,
        .lvl = 35,
        .species = SPECIES_HORSEA,
    },
    {
        .iv = 0,
        .lvl = 37,
        .species = SPECIES_SEADRA,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_SwimmerFemaleAbigail[] = {
    {
        .iv = 0,
        .lvl = 34,
        .species = SPECIES_STARYU,
    },
    {
        .iv = 0,
        .lvl = 35,
        .species = SPECIES_PSYDUCK,
    },
    {
        .iv = 0,
        .lvl = 37,
        .species = SPECIES_GOLDUCK,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_SwimmerMaleFinn[] = {
    {
        .iv = 0,
        .lvl = 34,
        .species = SPECIES_STARYU,
    },
    {
        .iv = 0,
        .lvl = 36,
        .species = SPECIES_TENTACRUEL,
    },
    {
        .iv = 0,
        .lvl = 38,
        .species = SPECIES_STARMIE,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_SwimmerMaleGarrett[] = {
    {
        .iv = 0,
        .lvl = 34,
        .species = SPECIES_TENTACOOL,
    },
    {
        .iv = 0,
        .lvl = 36,
        .species = SPECIES_CLOYSTER,
    },
    {
        .iv = 0,
        .lvl = 38,
        .species = SPECIES_WARTORTLE,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_FishermanTommy[] = {
    {
        .iv = 0,
        .lvl = 30,
        .species = SPECIES_MAGIKARP,
    },
    {
        .iv = 0,
        .lvl = 33,
        .species = SPECIES_GOLDEEN,
    },
    {
        .iv = 0,
        .lvl = 35,
        .species = SPECIES_GYARADOS,
    },
};

static const struct TrainerMonItemDefaultMoves sParty_CrushGirlTanya[] = {
    {
        .iv = 50,
        .lvl = 36,
        .species = SPECIES_PRIMEAPE,
        .heldItem = ITEM_BLACK_BELT,
    },
    {
        .iv = 50,
        .lvl = 38,
        .species = SPECIES_HITMONCHAN,
        .heldItem = ITEM_BLACK_BELT,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_BlackBeltShea[] = {
    {
        .iv = 0,
        .lvl = 30,
        .species = SPECIES_POLIWHIRL,
    },
    {
        .iv = 0,
        .lvl = 31,
        .species = SPECIES_MACHOP,
    },
    {
        .iv = 0,
        .lvl = 32,
        .species = SPECIES_MACHOKE,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_BlackBeltHugh[] = {
    {
        .iv = 0,
        .lvl = 49,
        .species = SPECIES_PRIMEAPE,
    },
    {
        .iv = 0,
        .lvl = 50,
        .species = SPECIES_MACHOKE,
    },
    {
        .iv = 0,
        .lvl = 52,
        .species = SPECIES_HITMONLEE,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_CamperBryce[] = {
    {
        .iv = 0,
        .lvl = 34,
        .species = SPECIES_NIDORINO,
    },
    {
        .iv = 0,
        .lvl = 35,
        .species = SPECIES_FEAROW,
    },
    {
        .iv = 0,
        .lvl = 36,
        .species = SPECIES_SANDSLASH,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_PicnickerClaire[] = {
    {
        .iv = 0,
        .lvl = 33,
        .species = SPECIES_ODDISH,
    },
    {
        .iv = 0,
        .lvl = 34,
        .species = SPECIES_MEOWTH,
    },
    {
        .iv = 0,
        .lvl = 34,
        .species = SPECIES_PIKACHU,
    },
    {
        .iv = 0,
        .lvl = 35,
        .species = SPECIES_CLEFAIRY,
    },
};

static const struct TrainerMonItemDefaultMoves sParty_CrushKinMikKia[] = {
    {
        .iv = 50,
        .lvl = 39,
        .species = SPECIES_MACHAMP,
        .heldItem = ITEM_BLACK_BELT,
    },
    {
        .iv = 50,
        .lvl = 37,
        .species = SPECIES_MANKEY,
        .heldItem = ITEM_BLACK_BELT,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_AromaLadyViolet[] = {
    {
        .iv = 0,
        .lvl = 33,
        .species = SPECIES_ODDISH,
    },
    {
        .iv = 0,
        .lvl = 35,
        .species = SPECIES_GLOOM,
    },
    {
        .iv = 0,
        .lvl = 36,
        .species = SPECIES_IVYSAUR,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_TuberAlexis[] = {
    {
        .iv = 0,
        .lvl = 32,
        .species = SPECIES_KRABBY,
    },
    {
        .iv = 0,
        .lvl = 33,
        .species = SPECIES_HORSEA,
    },
    {
        .iv = 0,
        .lvl = 34,
        .species = SPECIES_STARYU,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_TwinsJoyMeg[] = {
    {
        .iv = 0,
        .lvl = 37,
        .species = SPECIES_CLEFAIRY,
    },
    {
        .iv = 0,
        .lvl = 37,
        .species = SPECIES_CLEFAIRY,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_SwimmerFemaleTisha[] = {
    {
        .iv = 0,
        .lvl = 35,
        .species = SPECIES_KRABBY,
    },
    {
        .iv = 0,
        .lvl = 38,
        .species = SPECIES_KINGLER,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_PainterCelina[] = {
    {
        .iv = 0,
        .lvl = 55,
        .species = SPECIES_DELCATTY,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_PainterRayna[] = {
    {
        .iv = 0,
        .lvl = 55,
        .species = SPECIES_SMEARGLE,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_LadyGillian[] = {
    {
        .iv = 0,
        .lvl = 53,
        .species = SPECIES_GRANBULL,
    },
    {
        .iv = 0,
        .lvl = 54,
        .species = SPECIES_LANTURN,
    },
    {
        .iv = 0,
        .lvl = 55,
        .species = SPECIES_MILOTIC,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_YoungsterDestin[] = {
    {
        .iv = 0,
        .lvl = 53,
        .species = SPECIES_DONPHAN,
    },
    {
        .iv = 0,
        .lvl = 56,
        .species = SPECIES_LINOONE,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_SwimmerMaleToby[] = {
    {
        .iv = 0,
        .lvl = 53,
        .species = SPECIES_QWILFISH,
    },
    {
        .iv = 0,
        .lvl = 54,
        .species = SPECIES_SHARPEDO,
    },
    {
        .iv = 0,
        .lvl = 55,
        .species = SPECIES_WALREIN,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_TeamRocketGrunt49[] = {
    {
        .iv = 0,
        .lvl = 53,
        .species = SPECIES_MURKROW,
    },
    {
        .iv = 0,
        .lvl = 54,
        .species = SPECIES_SNEASEL,
    },
    {
        .iv = 0,
        .lvl = 55,
        .species = SPECIES_HOUNDOOM,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_TeamRocketGrunt50[] = {
    {
        .iv = 0,
        .lvl = 53,
        .species = SPECIES_MIGHTYENA,
    },
    {
        .iv = 0,
        .lvl = 56,
        .species = SPECIES_FORRETRESS,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_TeamRocketGrunt51[] = {
    {
        .iv = 0,
        .lvl = 53,
        .species = SPECIES_ARIADOS,
    },
    {
        .iv = 0,
        .lvl = 54,
        .species = SPECIES_BANETTE,
    },
    {
        .iv = 0,
        .lvl = 55,
        .species = SPECIES_CACTURNE,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_BirdKeeperMilo[] = {
    {
        .iv = 0,
        .lvl = 53,
        .species = SPECIES_ALTARIA,
    },
    {
        .iv = 0,
        .lvl = 56,
        .species = SPECIES_PELIPPER,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_BirdKeeperChaz[] = {
    {
        .iv = 0,
        .lvl = 53,
        .species = SPECIES_DELIBIRD,
    },
    {
        .iv = 0,
        .lvl = 56,
        .species = SPECIES_ALTARIA,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_BirdKeeperHarold[] = {
    {
        .iv = 0,
        .lvl = 53,
        .species = SPECIES_SKARMORY,
    },
    {
        .iv = 0,
        .lvl = 56,
        .species = SPECIES_NOCTOWL,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_FishermanTylor[] = {
    {
        .iv = 0,
        .lvl = 54,
        .species = SPECIES_WHISCASH,
    },
    {
        .iv = 0,
        .lvl = 57,
        .species = SPECIES_SHARPEDO,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_SwimmerMaleMymo[] = {
    {
        .iv = 0,
        .lvl = 54,
        .species = SPECIES_QWILFISH,
    },
    {
        .iv = 0,
        .lvl = 57,
        .species = SPECIES_CRAWDAUNT,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_SwimmerFemaleNicole[] = {
    {
        .iv = 0,
        .lvl = 56,
        .species = SPECIES_PELIPPER,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_SisAndBroAvaGeb[] = {
    {
        .iv = 0,
        .lvl = 54,
        .species = SPECIES_LANTURN,
    },
    {
        .iv = 0,
        .lvl = 57,
        .species = SPECIES_MANTINE,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_AromaLadyRose[] = {
    {
        .iv = 0,
        .lvl = 54,
        .species = SPECIES_ROSELIA,
    },
    {
        .iv = 0,
        .lvl = 57,
        .species = SPECIES_BELLOSSOM,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_SwimmerMaleSamir[] = {
    {
        .iv = 0,
        .lvl = 56,
        .species = SPECIES_OCTILLERY,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_SwimmerFemaleDenise[] = {
    {
        .iv = 0,
        .lvl = 54,
        .species = SPECIES_CORSOLA,
    },
    {
        .iv = 0,
        .lvl = 57,
        .species = SPECIES_LUVDISC,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_TwinsMiuMia[] = {
    {
        .iv = 0,
        .lvl = 54,
        .species = SPECIES_PLUSLE,
    },
    {
        .iv = 0,
        .lvl = 57,
        .species = SPECIES_MINUN,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_HikerEarl[] = {
    {
        .iv = 0,
        .lvl = 54,
        .species = SPECIES_AGGRON,
    },
    {
        .iv = 0,
        .lvl = 57,
        .species = SPECIES_DONPHAN,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_RuinManiacFoster[] = {
    {
        .iv = 0,
        .lvl = 56,
        .species = SPECIES_CRADILY,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_RuinManiacLarry[] = {
    {
        .iv = 0,
        .lvl = 54,
        .species = SPECIES_NOSEPASS,
    },
    {
        .iv = 0,
        .lvl = 57,
        .species = SPECIES_LUNATONE,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_HikerDaryl[] = {
    {
        .iv = 0,
        .lvl = 56,
        .species = SPECIES_LAIRON,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_PokemaniacHector[] = {
    {
        .iv = 0,
        .lvl = 54,
        .species = SPECIES_MAWILE,
    },
    {
        .iv = 0,
        .lvl = 57,
        .species = SPECIES_SHUCKLE,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_PsychicDario[] = {
    {
        .iv = 0,
        .lvl = 58,
        .species = SPECIES_GARDEVOIR,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_PsychicRodette[] = {
    {
        .iv = 0,
        .lvl = 56,
        .species = SPECIES_HYPNO,
    },
    {
        .iv = 0,
        .lvl = 57,
        .species = SPECIES_CLAYDOL,
    },
    {
        .iv = 0,
        .lvl = 58,
        .species = SPECIES_GRUMPIG,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_AromaLadyMiah[] = {
    {
        .iv = 0,
        .lvl = 56,
        .species = SPECIES_BELLOSSOM,
    },
    {
        .iv = 0,
        .lvl = 59,
        .species = SPECIES_SUNFLORA,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_YoungCoupleEveJon[] = {
    {
        .iv = 0,
        .lvl = 56,
        .species = SPECIES_VOLBEAT,
    },
    {
        .iv = 0,
        .lvl = 59,
        .species = SPECIES_ILLUMISE,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_JugglerMason[] = {
    {
        .iv = 0,
        .lvl = 56,
        .species = SPECIES_SPINDA,
    },
    {
        .iv = 0,
        .lvl = 57,
        .species = SPECIES_HITMONTOP,
    },
    {
        .iv = 0,
        .lvl = 56,
        .species = SPECIES_FORRETRESS,
    },
    {
        .iv = 0,
        .lvl = 59,
        .species = SPECIES_CLAYDOL,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_CrushGirlCyndy[] = {
    {
        .iv = 0,
        .lvl = 56,
        .species = SPECIES_MEDICHAM,
    },
    {
        .iv = 0,
        .lvl = 57,
        .species = SPECIES_HARIYAMA,
    },
    {
        .iv = 0,
        .lvl = 58,
        .species = SPECIES_BRELOOM,
    },
};

static const struct TrainerMonItemDefaultMoves sParty_CrushGirlJocelyn[] = {
    {
        .iv = 50,
        .lvl = 36,
        .species = SPECIES_POLIWRATH,
        .heldItem = ITEM_BLACK_BELT,
    },
    {
        .iv = 50,
        .lvl = 38,
        .species = SPECIES_HITMONLEE,
        .heldItem = ITEM_BLACK_BELT,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_TamerEvan[] = {
    {
        .iv = 0,
        .lvl = 56,
        .species = SPECIES_HOUNDOOM,
    },
    {
        .iv = 0,
        .lvl = 57,
        .species = SPECIES_GRANBULL,
    },
    {
        .iv = 0,
        .lvl = 58,
        .species = SPECIES_MIGHTYENA,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_PokemaniacMark2[] = {
    {
        .iv = 0,
        .lvl = 47,
        .species = SPECIES_MAGMAR,
    },
    {
        .iv = 0,
        .lvl = 47,
        .species = SPECIES_JYNX,
    },
    {
        .iv = 0,
        .lvl = 47,
        .species = SPECIES_LAPRAS,
    },
};

static const struct TrainerMonNoItemCustomMoves sParty_PkmnRangerLogan[] = {
    {
        .iv = 100,
        .lvl = 36,
        .species = SPECIES_GROWLITHE,
        .moves = {MOVE_BITE, MOVE_FLAME_WHEEL, MOVE_TAKE_DOWN, MOVE_ROAR},
    },
    {
        .iv = 100,
        .lvl = 37,
        .species = SPECIES_PONYTA,
        .moves = {MOVE_FLAME_WHEEL, MOVE_STOMP, MOVE_DOUBLE_KICK, MOVE_TAKE_DOWN},
    },
    {
        .iv = 100,
        .lvl = 40,
        .species = SPECIES_RAPIDASH,
        .moves = {MOVE_FLAMETHROWER, MOVE_STOMP, MOVE_TAKE_DOWN, MOVE_DOUBLE_KICK},
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_PkmnRangerJackson[] = {
    {
        .iv = 0,
        .lvl = 56,
        .species = SPECIES_SHIFTRY,
    },
    {
        .iv = 0,
        .lvl = 57,
        .species = SPECIES_XATU,
    },
    {
        .iv = 0,
        .lvl = 58,
        .species = SPECIES_BRELOOM,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_PkmnRangerBeth[] = {
    {
        .iv = 100,
        .lvl = 36,
        .species = SPECIES_GRAVELER,
    },
    {
        .iv = 100,
        .lvl = 37,
        .species = SPECIES_FEAROW,
    },
    {
        .iv = 100,
        .lvl = 38,
        .species = SPECIES_GLOOM,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_PkmnRangerKatelyn[] = {
    {
        .iv = 0,
        .lvl = 58,
        .species = SPECIES_SCEPTILE,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_CooltrainerLeroy[] = {
    {
        .iv = 0,
        .lvl = 56,
        .species = SPECIES_ABSOL,
    },
    {
        .iv = 0,
        .lvl = 57,
        .species = SPECIES_HERACROSS,
    },
    {
        .iv = 0,
        .lvl = 56,
        .species = SPECIES_FLYGON,
    },
    {
        .iv = 0,
        .lvl = 57,
        .species = SPECIES_KINGDRA,
    },
    {
        .iv = 0,
        .lvl = 58,
        .species = SPECIES_AMPHAROS,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_CooltrainerMichelle[] = {
    {
        .iv = 0,
        .lvl = 56,
        .species = SPECIES_TYRANITAR,
    },
    {
        .iv = 0,
        .lvl = 57,
        .species = SPECIES_FLYGON,
    },
    {
        .iv = 0,
        .lvl = 56,
        .species = SPECIES_SALAMENCE,
    },
    {
        .iv = 0,
        .lvl = 57,
        .species = SPECIES_HOUNDOOM,
    },
    {
        .iv = 0,
        .lvl = 58,
        .species = SPECIES_KINGDRA,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_CoolCoupleLexNya[] = {
    {
        .iv = 0,
        .lvl = 56,
        .species = SPECIES_ALTARIA,
    },
    {
        .iv = 0,
        .lvl = 59,
        .species = SPECIES_MILOTIC,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_RuinManiacBrandon[] = {
    {
        .iv = 0,
        .lvl = 58,
        .species = SPECIES_ARMALDO,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_RuinManiacBenjamin[] = {
    {
        .iv = 0,
        .lvl = 56,
        .species = SPECIES_UNOWN,
    },
    {
        .iv = 0,
        .lvl = 57,
        .species = SPECIES_XATU,
    },
    {
        .iv = 0,
        .lvl = 58,
        .species = SPECIES_MAWILE,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_PainterEdna[] = {
    {
        .iv = 0,
        .lvl = 58,
        .species = SPECIES_SMEARGLE,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_GentlemanClifford[] = {
    {
        .iv = 0,
        .lvl = 56,
        .species = SPECIES_AMPHAROS,
    },
    {
        .iv = 0,
        .lvl = 59,
        .species = SPECIES_MILTANK,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_LadySelphy[] = {
    {
        .iv = 0,
        .lvl = 53,
        .species = SPECIES_DELCATTY,
    },
    {
        .iv = 0,
        .lvl = 56,
        .species = SPECIES_BELLOSSOM,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_RuinManiacLawson[] = {
    {
        .iv = 0,
        .lvl = 53,
        .species = SPECIES_MISDREAVUS,
    },
    {
        .iv = 0,
        .lvl = 54,
        .species = SPECIES_RELICANTH,
    },
    {
        .iv = 0,
        .lvl = 55,
        .species = SPECIES_CLAYDOL,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_PsychicLaura[] = {
    {
        .iv = 0,
        .lvl = 53,
        .species = SPECIES_WOBBUFFET,
    },
    {
        .iv = 0,
        .lvl = 54,
        .species = SPECIES_CLAYDOL,
    },
    {
        .iv = 0,
        .lvl = 55,
        .species = SPECIES_GRUMPIG,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_PkmnBreederBethany[] = {
    {
        .iv = 0,
        .lvl = 56,
        .species = SPECIES_AZUMARILL,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_PkmnBreederAllison[] = {
    {
        .iv = 0,
        .lvl = 54,
        .species = SPECIES_WOBBUFFET,
    },
    {
        .iv = 0,
        .lvl = 55,
        .species = SPECIES_QUAGSIRE,
    },
    {
        .iv = 0,
        .lvl = 56,
        .species = SPECIES_HERACROSS,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_BugCatcherGarret[] = {
    {
        .iv = 0,
        .lvl = 56,
        .species = SPECIES_LEDIAN,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_BugCatcherJonah[] = {
    {
        .iv = 0,
        .lvl = 54,
        .species = SPECIES_ARIADOS,
    },
    {
        .iv = 0,
        .lvl = 55,
        .species = SPECIES_LEDIAN,
    },
    {
        .iv = 0,
        .lvl = 54,
        .species = SPECIES_DUSTOX,
    },
    {
        .iv = 0,
        .lvl = 57,
        .species = SPECIES_SCIZOR,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_BugCatcherVance[] = {
    {
        .iv = 0,
        .lvl = 54,
        .species = SPECIES_FORRETRESS,
    },
    {
        .iv = 0,
        .lvl = 57,
        .species = SPECIES_BEAUTIFLY,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_YoungsterNash[] = {
    {
        .iv = 0,
        .lvl = 54,
        .species = SPECIES_MIGHTYENA,
    },
    {
        .iv = 0,
        .lvl = 55,
        .species = SPECIES_FURRET,
    },
    {
        .iv = 0,
        .lvl = 56,
        .species = SPECIES_ZANGOOSE,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_YoungsterCordell[] = {
    {
        .iv = 0,
        .lvl = 54,
        .species = SPECIES_LINOONE,
    },
    {
        .iv = 0,
        .lvl = 57,
        .species = SPECIES_ZANGOOSE,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_LassDalia[] = {
    {
        .iv = 0,
        .lvl = 54,
        .species = SPECIES_FURRET,
    },
    {
        .iv = 0,
        .lvl = 55,
        .species = SPECIES_GRANBULL,
    },
    {
        .iv = 0,
        .lvl = 54,
        .species = SPECIES_SUNFLORA,
    },
    {
        .iv = 0,
        .lvl = 57,
        .species = SPECIES_AZUMARILL,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_LassJoana[] = {
    {
        .iv = 0,
        .lvl = 56,
        .species = SPECIES_YANMA,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_CamperRiley[] = {
    {
        .iv = 0,
        .lvl = 54,
        .species = SPECIES_LINOONE,
    },
    {
        .iv = 0,
        .lvl = 57,
        .species = SPECIES_GIRAFARIG,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_PicnickerMarcy[] = {
    {
        .iv = 0,
        .lvl = 54,
        .species = SPECIES_BEEDRILL,
    },
    {
        .iv = 0,
        .lvl = 55,
        .species = SPECIES_SUNFLORA,
    },
    {
        .iv = 0,
        .lvl = 56,
        .species = SPECIES_DELCATTY,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_RuinManiacLayton[] = {
    {
        .iv = 0,
        .lvl = 54,
        .species = SPECIES_SHUCKLE,
    },
    {
        .iv = 0,
        .lvl = 55,
        .species = SPECIES_LUNATONE,
    },
    {
        .iv = 0,
        .lvl = 56,
        .species = SPECIES_SOLROCK,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_PicnickerKelsey2[] = {
    {
        .iv = 20,
        .lvl = 21,
        .species = SPECIES_NIDORAN_M,
    },
    {
        .iv = 20,
        .lvl = 21,
        .species = SPECIES_NIDORAN_F,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_PicnickerKelsey3[] = {
    {
        .iv = 60,
        .lvl = 29,
        .species = SPECIES_NIDORINO,
    },
    {
        .iv = 60,
        .lvl = 29,
        .species = SPECIES_NIDORINA,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_PicnickerKelsey4[] = {
    {
        .iv = 80,
        .lvl = 49,
        .species = SPECIES_NIDORINO,
    },
    {
        .iv = 80,
        .lvl = 49,
        .species = SPECIES_NIDORINA,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_CamperRicky2[] = {
    {
        .iv = 0,
        .lvl = 22,
        .species = SPECIES_WARTORTLE,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_CamperRicky3[] = {
    {
        .iv = 0,
        .lvl = 30,
        .species = SPECIES_WARTORTLE,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_CamperRicky4[] = {
    {
        .iv = 0,
        .lvl = 55,
        .species = SPECIES_VIGOROTH,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_CamperJeff2[] = {
    {
        .iv = 0,
        .lvl = 22,
        .species = SPECIES_MANKEY,
    },
    {
        .iv = 0,
        .lvl = 22,
        .species = SPECIES_RATICATE,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_CamperJeff3[] = {
    {
        .iv = 0,
        .lvl = 30,
        .species = SPECIES_PRIMEAPE,
    },
    {
        .iv = 0,
        .lvl = 30,
        .species = SPECIES_RATICATE,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_CamperJeff4[] = {
    {
        .iv = 0,
        .lvl = 55,
        .species = SPECIES_GIRAFARIG,
    },
    {
        .iv = 0,
        .lvl = 55,
        .species = SPECIES_RATICATE,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_PicnickerIsabelle2[] = {
    {
        .iv = 0,
        .lvl = 20,
        .species = SPECIES_PIDGEOTTO,
    },
    {
        .iv = 0,
        .lvl = 20,
        .species = SPECIES_FEAROW,
    },
    {
        .iv = 0,
        .lvl = 20,
        .species = SPECIES_PIDGEOTTO,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_PicnickerIsabelle3[] = {
    {
        .iv = 0,
        .lvl = 28,
        .species = SPECIES_PIDGEOTTO,
    },
    {
        .iv = 0,
        .lvl = 28,
        .species = SPECIES_FEAROW,
    },
    {
        .iv = 0,
        .lvl = 28,
        .species = SPECIES_PIDGEOTTO,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_PicnickerIsabelle4[] = {
    {
        .iv = 0,
        .lvl = 48,
        .species = SPECIES_PIDGEOT,
    },
    {
        .iv = 0,
        .lvl = 48,
        .species = SPECIES_FEAROW,
    },
    {
        .iv = 0,
        .lvl = 48,
        .species = SPECIES_PIDGEOT,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_YoungsterYasu2[] = {
    {
        .iv = 0,
        .lvl = 22,
        .species = SPECIES_RATICATE,
    },
    {
        .iv = 0,
        .lvl = 22,
        .species = SPECIES_RATICATE,
    },
    {
        .iv = 0,
        .lvl = 25,
        .species = SPECIES_RATICATE,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_YoungsterYasu3[] = {
    {
        .iv = 0,
        .lvl = 47,
        .species = SPECIES_RATICATE,
    },
    {
        .iv = 0,
        .lvl = 47,
        .species = SPECIES_RATICATE,
    },
    {
        .iv = 0,
        .lvl = 50,
        .species = SPECIES_RATICATE,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_EngineerBernie2[] = {
    {
        .iv = 0,
        .lvl = 28,
        .species = SPECIES_MAGNEMITE,
    },
    {
        .iv = 0,
        .lvl = 28,
        .species = SPECIES_MACHOKE,
    },
    {
        .iv = 0,
        .lvl = 28,
        .species = SPECIES_MAGNEMITE,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_GamerDarian2[] = {
    {
        .iv = 60,
        .lvl = 29,
        .species = SPECIES_GROWLITHE,
    },
    {
        .iv = 60,
        .lvl = 29,
        .species = SPECIES_VULPIX,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_CamperChris2[] = {
    {
        .iv = 0,
        .lvl = 24,
        .species = SPECIES_GROWLITHE,
    },
    {
        .iv = 0,
        .lvl = 24,
        .species = SPECIES_CHARMELEON,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_CamperChris3[] = {
    {
        .iv = 0,
        .lvl = 29,
        .species = SPECIES_GROWLITHE,
    },
    {
        .iv = 0,
        .lvl = 29,
        .species = SPECIES_CHARMELEON,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_CamperChris4[] = {
    {
        .iv = 0,
        .lvl = 54,
        .species = SPECIES_LINOONE,
    },
    {
        .iv = 0,
        .lvl = 54,
        .species = SPECIES_CHARIZARD,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_PicnickerAlicia2[] = {
    {
        .iv = 0,
        .lvl = 28,
        .species = SPECIES_GLOOM,
    },
    {
        .iv = 0,
        .lvl = 28,
        .species = SPECIES_WEEPINBELL,
    },
    {
        .iv = 0,
        .lvl = 28,
        .species = SPECIES_TANGELA,
    },
    {
        .iv = 0,
        .lvl = 28,
        .species = SPECIES_PIDGEOTTO,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_PicnickerAlicia3[] = {
    {
        .iv = 0,
        .lvl = 33,
        .species = SPECIES_GLOOM,
    },
    {
        .iv = 0,
        .lvl = 33,
        .species = SPECIES_WEEPINBELL,
    },
    {
        .iv = 0,
        .lvl = 33,
        .species = SPECIES_TANGELA,
    },
    {
        .iv = 0,
        .lvl = 33,
        .species = SPECIES_PIDGEOTTO,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_PicnickerAlicia4[] = {
    {
        .iv = 0,
        .lvl = 58,
        .species = SPECIES_AZUMARILL,
    },
    {
        .iv = 0,
        .lvl = 58,
        .species = SPECIES_WEEPINBELL,
    },
    {
        .iv = 0,
        .lvl = 58,
        .species = SPECIES_BELLOSSOM,
    },
    {
        .iv = 0,
        .lvl = 58,
        .species = SPECIES_PIDGEOT,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_HikerJeremy2[] = {
    {
        .iv = 0,
        .lvl = 32,
        .species = SPECIES_MACHOKE,
    },
    {
        .iv = 0,
        .lvl = 32,
        .species = SPECIES_ONIX,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_PokemaniacMark3[] = {
    {
        .iv = 0,
        .lvl = 68,
        .species = SPECIES_SHUCKLE,
    },
    {
        .iv = 0,
        .lvl = 68,
        .species = SPECIES_JYNX,
    },
    {
        .iv = 0,
        .lvl = 68,
        .species = SPECIES_PUPITAR,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_PokemaniacHerman2[] = {
    {
        .iv = 0,
        .lvl = 36,
        .species = SPECIES_KANGASKHAN,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_PokemaniacHerman3[] = {
    {
        .iv = 0,
        .lvl = 61,
        .species = SPECIES_AGGRON,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_HikerTrent2[] = {
    {
        .iv = 0,
        .lvl = 39,
        .species = SPECIES_RHYHORN,
    },
    {
        .iv = 0,
        .lvl = 39,
        .species = SPECIES_DUGTRIO,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_LassMegan2[] = {
    {
        .iv = 40,
        .lvl = 22,
        .species = SPECIES_PIDGEOTTO,
    },
    {
        .iv = 40,
        .lvl = 22,
        .species = SPECIES_RATICATE,
    },
    {
        .iv = 40,
        .lvl = 23,
        .species = SPECIES_NIDORAN_M,
    },
    {
        .iv = 40,
        .lvl = 21,
        .species = SPECIES_MEOWTH,
    },
    {
        .iv = 40,
        .lvl = 22,
        .species = SPECIES_PIKACHU,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_LassMegan3[] = {
    {
        .iv = 80,
        .lvl = 46,
        .species = SPECIES_PIDGEOT,
    },
    {
        .iv = 80,
        .lvl = 47,
        .species = SPECIES_RATICATE,
    },
    {
        .iv = 80,
        .lvl = 47,
        .species = SPECIES_NIDORINO,
    },
    {
        .iv = 80,
        .lvl = 47,
        .species = SPECIES_PERSIAN,
    },
    {
        .iv = 80,
        .lvl = 48,
        .species = SPECIES_RAICHU,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_SuperNerdGlenn2[] = {
    {
        .iv = 0,
        .lvl = 33,
        .species = SPECIES_GRIMER,
    },
    {
        .iv = 0,
        .lvl = 33,
        .species = SPECIES_PORYGON,
    },
    {
        .iv = 0,
        .lvl = 33,
        .species = SPECIES_GRIMER,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_GamerRich2[] = {
    {
        .iv = 60,
        .lvl = 30,
        .species = SPECIES_GROWLITHE,
    },
    {
        .iv = 60,
        .lvl = 30,
        .species = SPECIES_VULPIX,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_BikerJaren2[] = {
    {
        .iv = 60,
        .lvl = 28,
        .species = SPECIES_MUK,
    },
    {
        .iv = 60,
        .lvl = 30,
        .species = SPECIES_MUK,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_FishermanElliot2[] = {
    {
        .iv = 0,
        .lvl = 31,
        .species = SPECIES_POLIWHIRL,
    },
    {
        .iv = 0,
        .lvl = 31,
        .species = SPECIES_SHELLDER,
    },
    {
        .iv = 0,
        .lvl = 31,
        .species = SPECIES_SEAKING,
    },
    {
        .iv = 0,
        .lvl = 31,
        .species = SPECIES_HORSEA,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_RockerLuca2[] = {
    {
        .iv = 0,
        .lvl = 33,
        .species = SPECIES_ELECTRODE,
    },
    {
        .iv = 0,
        .lvl = 33,
        .species = SPECIES_ELECTRODE,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_BeautySheila2[] = {
    {
        .iv = 0,
        .lvl = 50,
        .species = SPECIES_CLEFAIRY,
    },
    {
        .iv = 0,
        .lvl = 50,
        .species = SPECIES_PERSIAN,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_BirdKeeperRobert2[] = {
    {
        .iv = 0,
        .lvl = 32,
        .species = SPECIES_PIDGEOTTO,
    },
    {
        .iv = 0,
        .lvl = 32,
        .species = SPECIES_FEAROW,
    },
    {
        .iv = 0,
        .lvl = 32,
        .species = SPECIES_PIDGEOTTO,
    },
    {
        .iv = 0,
        .lvl = 32,
        .species = SPECIES_FEAROW,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_BirdKeeperRobert3[] = {
    {
        .iv = 0,
        .lvl = 51,
        .species = SPECIES_PIDGEOT,
    },
    {
        .iv = 0,
        .lvl = 51,
        .species = SPECIES_FEAROW,
    },
    {
        .iv = 0,
        .lvl = 51,
        .species = SPECIES_PIDGEOT,
    },
    {
        .iv = 0,
        .lvl = 51,
        .species = SPECIES_FEAROW,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_PicnickerSusie2[] = {
    {
        .iv = 60,
        .lvl = 27,
        .species = SPECIES_PIDGEOTTO,
    },
    {
        .iv = 60,
        .lvl = 27,
        .species = SPECIES_MEOWTH,
    },
    {
        .iv = 60,
        .lvl = 27,
        .species = SPECIES_RATICATE,
    },
    {
        .iv = 60,
        .lvl = 27,
        .species = SPECIES_PIKACHU,
    },
    {
        .iv = 60,
        .lvl = 27,
        .species = SPECIES_MEOWTH,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_PicnickerSusie3[] = {
    {
        .iv = 80,
        .lvl = 47,
        .species = SPECIES_PIDGEOTTO,
    },
    {
        .iv = 80,
        .lvl = 47,
        .species = SPECIES_PERSIAN,
    },
    {
        .iv = 80,
        .lvl = 47,
        .species = SPECIES_RATICATE,
    },
    {
        .iv = 80,
        .lvl = 47,
        .species = SPECIES_PIKACHU,
    },
    {
        .iv = 80,
        .lvl = 47,
        .species = SPECIES_PERSIAN,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_PicnickerSusie4[] = {
    {
        .iv = 0,
        .lvl = 52,
        .species = SPECIES_MISDREAVUS,
    },
    {
        .iv = 0,
        .lvl = 52,
        .species = SPECIES_PERSIAN,
    },
    {
        .iv = 0,
        .lvl = 52,
        .species = SPECIES_DELCATTY,
    },
    {
        .iv = 0,
        .lvl = 52,
        .species = SPECIES_RAICHU,
    },
    {
        .iv = 0,
        .lvl = 52,
        .species = SPECIES_SUNFLORA,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_BikerLukas2[] = {
    {
        .iv = 0,
        .lvl = 52,
        .species = SPECIES_BEEDRILL,
    },
    {
        .iv = 0,
        .lvl = 52,
        .species = SPECIES_WEEZING,
    },
    {
        .iv = 0,
        .lvl = 52,
        .species = SPECIES_BEEDRILL,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_BirdKeeperBenny2[] = {
    {
        .iv = 0,
        .lvl = 34,
        .species = SPECIES_DODRIO,
    },
    {
        .iv = 0,
        .lvl = 34,
        .species = SPECIES_FEAROW,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_BirdKeeperBenny3[] = {
    {
        .iv = 0,
        .lvl = 51,
        .species = SPECIES_DODRIO,
    },
    {
        .iv = 0,
        .lvl = 51,
        .species = SPECIES_FEAROW,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_BirdKeeperMarlon2[] = {
    {
        .iv = 0,
        .lvl = 34,
        .species = SPECIES_PIDGEOTTO,
    },
    {
        .iv = 0,
        .lvl = 34,
        .species = SPECIES_DODRIO,
    },
    {
        .iv = 0,
        .lvl = 34,
        .species = SPECIES_FEAROW,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_BirdKeeperMarlon3[] = {
    {
        .iv = 0,
        .lvl = 52,
        .species = SPECIES_PIDGEOT,
    },
    {
        .iv = 0,
        .lvl = 52,
        .species = SPECIES_DODRIO,
    },
    {
        .iv = 0,
        .lvl = 52,
        .species = SPECIES_FEAROW,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_BeautyGrace2[] = {
    {
        .iv = 0,
        .lvl = 55,
        .species = SPECIES_GOLDUCK,
    },
    {
        .iv = 0,
        .lvl = 55,
        .species = SPECIES_WIGGLYTUFF,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_BirdKeeperChester2[] = {
    {
        .iv = 0,
        .lvl = 38,
        .species = SPECIES_DODRIO,
    },
    {
        .iv = 0,
        .lvl = 38,
        .species = SPECIES_PIDGEOT,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_BirdKeeperChester3[] = {
    {
        .iv = 0,
        .lvl = 56,
        .species = SPECIES_DODRIO,
    },
    {
        .iv = 0,
        .lvl = 56,
        .species = SPECIES_PIDGEOT,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_PicnickerBecky2[] = {
    {
        .iv = 60,
        .lvl = 32,
        .species = SPECIES_PIKACHU,
    },
    {
        .iv = 60,
        .lvl = 32,
        .species = SPECIES_RAICHU,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_PicnickerBecky3[] = {
    {
        .iv = 80,
        .lvl = 49,
        .species = SPECIES_PIKACHU,
    },
    {
        .iv = 80,
        .lvl = 49,
        .species = SPECIES_RAICHU,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_PicnickerBecky4[] = {
    {
        .iv = 0,
        .lvl = 54,
        .species = SPECIES_DELCATTY,
    },
    {
        .iv = 0,
        .lvl = 54,
        .species = SPECIES_RAICHU,
    },
};

static const struct TrainerMonItemDefaultMoves sParty_CrushKinRonMya2[] = {
    {
        .iv = 110,
        .lvl = 33,
        .species = SPECIES_HITMONCHAN,
        .heldItem = ITEM_BLACK_BELT,
    },
    {
        .iv = 110,
        .lvl = 33,
        .species = SPECIES_HITMONLEE,
        .heldItem = ITEM_BLACK_BELT,
    },
};

static const struct TrainerMonItemDefaultMoves sParty_CrushKinRonMya3[] = {
    {
        .iv = 130,
        .lvl = 51,
        .species = SPECIES_HITMONCHAN,
        .heldItem = ITEM_BLACK_BELT,
    },
    {
        .iv = 130,
        .lvl = 51,
        .species = SPECIES_HITMONLEE,
        .heldItem = ITEM_BLACK_BELT,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_CrushKinRonMya4[] = {
    {
        .iv = 0,
        .lvl = 56,
        .species = SPECIES_HITMONTOP,
    },
    {
        .iv = 0,
        .lvl = 56,
        .species = SPECIES_MEDICHAM,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_BikerRuben2[] = {
    {
        .iv = 0,
        .lvl = 53,
        .species = SPECIES_WEEZING,
    },
    {
        .iv = 0,
        .lvl = 53,
        .species = SPECIES_WEEZING,
    },
    {
        .iv = 0,
        .lvl = 53,
        .species = SPECIES_WEEZING,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_CueBallCamron2[] = {
    {
        .iv = 0,
        .lvl = 49,
        .species = SPECIES_PRIMEAPE,
    },
    {
        .iv = 0,
        .lvl = 49,
        .species = SPECIES_MACHAMP,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_BikerJaxon2[] = {
    {
        .iv = 0,
        .lvl = 52,
        .species = SPECIES_WEEZING,
    },
    {
        .iv = 0,
        .lvl = 52,
        .species = SPECIES_MUK,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_CueBallIsaiah2[] = {
    {
        .iv = 80,
        .lvl = 49,
        .species = SPECIES_MACHOKE,
    },
    {
        .iv = 80,
        .lvl = 49,
        .species = SPECIES_MACHAMP,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_CueBallCorey2[] = {
    {
        .iv = 0,
        .lvl = 52,
        .species = SPECIES_PRIMEAPE,
    },
    {
        .iv = 0,
        .lvl = 52,
        .species = SPECIES_MACHAMP,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_BirdKeeperJacob2[] = {
    {
        .iv = 0,
        .lvl = 34,
        .species = SPECIES_FARFETCHD,
    },
    {
        .iv = 0,
        .lvl = 34,
        .species = SPECIES_DODRIO,
    },
    {
        .iv = 0,
        .lvl = 34,
        .species = SPECIES_FEAROW,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_BirdKeeperJacob3[] = {
    {
        .iv = 0,
        .lvl = 53,
        .species = SPECIES_FARFETCHD,
    },
    {
        .iv = 0,
        .lvl = 53,
        .species = SPECIES_DODRIO,
    },
    {
        .iv = 0,
        .lvl = 53,
        .species = SPECIES_FEAROW,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_SwimmerFemaleAlice2[] = {
    {
        .iv = 80,
        .lvl = 49,
        .species = SPECIES_SEAKING,
    },
    {
        .iv = 80,
        .lvl = 49,
        .species = SPECIES_SEAKING,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_SwimmerMaleDarrin2[] = {
    {
        .iv = 0,
        .lvl = 52,
        .species = SPECIES_OCTILLERY,
    },
    {
        .iv = 0,
        .lvl = 52,
        .species = SPECIES_SEADRA,
    },
    {
        .iv = 0,
        .lvl = 52,
        .species = SPECIES_SHARPEDO,
    },
    {
        .iv = 0,
        .lvl = 52,
        .species = SPECIES_SEADRA,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_PicnickerMissy2[] = {
    {
        .iv = 0,
        .lvl = 59,
        .species = SPECIES_SEAKING,
    },
    {
        .iv = 0,
        .lvl = 59,
        .species = SPECIES_SEAKING,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_PicnickerMissy3[] = {
    {
        .iv = 0,
        .lvl = 64,
        .species = SPECIES_AZUMARILL,
    },
    {
        .iv = 0,
        .lvl = 64,
        .species = SPECIES_SEAKING,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_FishermanWade2[] = {
    {
        .iv = 0,
        .lvl = 50,
        .species = SPECIES_GYARADOS,
    },
    {
        .iv = 0,
        .lvl = 58,
        .species = SPECIES_GYARADOS,
    },
    {
        .iv = 0,
        .lvl = 58,
        .species = SPECIES_GYARADOS,
    },
    {
        .iv = 0,
        .lvl = 58,
        .species = SPECIES_GYARADOS,
    },
    {
        .iv = 0,
        .lvl = 58,
        .species = SPECIES_GYARADOS,
    },
    {
        .iv = 0,
        .lvl = 60,
        .species = SPECIES_GYARADOS,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_SwimmerMaleJack2[] = {
    {
        .iv = 80,
        .lvl = 50,
        .species = SPECIES_STARMIE,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_SisAndBroLilIan2[] = {
    {
        .iv = 80,
        .lvl = 50,
        .species = SPECIES_SEADRA,
    },
    {
        .iv = 80,
        .lvl = 50,
        .species = SPECIES_STARMIE,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_SisAndBroLilIan3[] = {
    {
        .iv = 0,
        .lvl = 55,
        .species = SPECIES_LANTURN,
    },
    {
        .iv = 0,
        .lvl = 55,
        .species = SPECIES_MANTINE,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_SwimmerMaleFinn2[] = {
    {
        .iv = 80,
        .lvl = 48,
        .species = SPECIES_TENTACRUEL,
    },
    {
        .iv = 80,
        .lvl = 49,
        .species = SPECIES_SEADRA,
    },
    {
        .iv = 80,
        .lvl = 50,
        .species = SPECIES_STARMIE,
    },
};

static const struct TrainerMonItemDefaultMoves sParty_CrushGirlSharon2[] = {
    {
        .iv = 130,
        .lvl = 47,
        .species = SPECIES_MACHOKE,
        .heldItem = ITEM_BLACK_BELT,
    },
    {
        .iv = 130,
        .lvl = 48,
        .species = SPECIES_PRIMEAPE,
        .heldItem = ITEM_BLACK_BELT,
    },
    {
        .iv = 130,
        .lvl = 50,
        .species = SPECIES_MACHAMP,
        .heldItem = ITEM_BLACK_BELT,
    },
};

static const struct TrainerMonItemDefaultMoves sParty_CrushGirlSharon3[] = {
    {
        .iv = 0,
        .lvl = 53,
        .species = SPECIES_MACHAMP,
        .heldItem = ITEM_BLACK_BELT,
    },
    {
        .iv = 0,
        .lvl = 54,
        .species = SPECIES_PRIMEAPE,
        .heldItem = ITEM_BLACK_BELT,
    },
    {
        .iv = 0,
        .lvl = 55,
        .species = SPECIES_POLIWRATH,
        .heldItem = ITEM_BLACK_BELT,
    },
};

static const struct TrainerMonItemDefaultMoves sParty_CrushGirlTanya2[] = {
    {
        .iv = 130,
        .lvl = 48,
        .species = SPECIES_PRIMEAPE,
        .heldItem = ITEM_BLACK_BELT,
    },
    {
        .iv = 130,
        .lvl = 50,
        .species = SPECIES_HITMONCHAN,
        .heldItem = ITEM_BLACK_BELT,
    },
};

static const struct TrainerMonItemDefaultMoves sParty_CrushGirlTanya3[] = {
    {
        .iv = 0,
        .lvl = 52,
        .species = SPECIES_PRIMEAPE,
        .heldItem = ITEM_BLACK_BELT,
    },
    {
        .iv = 0,
        .lvl = 54,
        .species = SPECIES_HITMONLEE,
        .heldItem = ITEM_BLACK_BELT,
    },
    {
        .iv = 0,
        .lvl = 55,
        .species = SPECIES_HITMONCHAN,
        .heldItem = ITEM_BLACK_BELT,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_BlackBeltShea2[] = {
    {
        .iv = 0,
        .lvl = 43,
        .species = SPECIES_POLIWRATH,
    },
    {
        .iv = 0,
        .lvl = 44,
        .species = SPECIES_MACHAMP,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_BlackBeltShea3[] = {
    {
        .iv = 0,
        .lvl = 47,
        .species = SPECIES_POLIWRATH,
    },
    {
        .iv = 0,
        .lvl = 48,
        .species = SPECIES_KINGLER,
    },
    {
        .iv = 0,
        .lvl = 49,
        .species = SPECIES_MACHAMP,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_BlackBeltHugh2[] = {
    {
        .iv = 0,
        .lvl = 62,
        .species = SPECIES_PRIMEAPE,
    },
    {
        .iv = 0,
        .lvl = 63,
        .species = SPECIES_MACHAMP,
    },
    {
        .iv = 0,
        .lvl = 65,
        .species = SPECIES_HITMONLEE,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_BlackBeltHugh3[] = {
    {
        .iv = 0,
        .lvl = 66,
        .species = SPECIES_PRIMEAPE,
    },
    {
        .iv = 0,
        .lvl = 68,
        .species = SPECIES_HITMONCHAN,
    },
    {
        .iv = 0,
        .lvl = 69,
        .species = SPECIES_MACHAMP,
    },
    {
        .iv = 0,
        .lvl = 70,
        .species = SPECIES_HITMONLEE,
    },
};

static const struct TrainerMonItemDefaultMoves sParty_CrushKinMikKia2[] = {
    {
        .iv = 130,
        .lvl = 51,
        .species = SPECIES_MACHAMP,
        .heldItem = ITEM_BLACK_BELT,
    },
    {
        .iv = 130,
        .lvl = 49,
        .species = SPECIES_PRIMEAPE,
        .heldItem = ITEM_BLACK_BELT,
    },
};

static const struct TrainerMonItemDefaultMoves sParty_CrushKinMikKia3[] = {
    {
        .iv = 0,
        .lvl = 56,
        .species = SPECIES_MACHAMP,
        .heldItem = ITEM_BLACK_BELT,
    },
    {
        .iv = 0,
        .lvl = 55,
        .species = SPECIES_PRIMEAPE,
        .heldItem = ITEM_BLACK_BELT,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_TuberAmira2[] = {
    {
        .iv = 80,
        .lvl = 45,
        .species = SPECIES_POLIWHIRL,
    },
    {
        .iv = 80,
        .lvl = 46,
        .species = SPECIES_GOLDUCK,
    },
    {
        .iv = 80,
        .lvl = 47,
        .species = SPECIES_POLIWRATH,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_TwinsJoyMeg2[] = {
    {
        .iv = 80,
        .lvl = 49,
        .species = SPECIES_CLEFABLE,
    },
    {
        .iv = 80,
        .lvl = 49,
        .species = SPECIES_CLEFABLE,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_PainterRayna2[] = {
    {
        .iv = 0,
        .lvl = 59,
        .species = SPECIES_SMEARGLE,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_YoungsterDestin2[] = {
    {
        .iv = 0,
        .lvl = 57,
        .species = SPECIES_DONPHAN,
    },
    {
        .iv = 0,
        .lvl = 60,
        .species = SPECIES_LINOONE,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_PkmnBreederAlize2[] = {
    {
        .iv = 0,
        .lvl = 57,
        .species = SPECIES_MILTANK,
    },
    {
        .iv = 0,
        .lvl = 58,
        .species = SPECIES_BLISSEY,
    },
    {
        .iv = 0,
        .lvl = 59,
        .species = SPECIES_FURRET,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_YoungCoupleGiaJes2[] = {
    {
        .iv = 60,
        .lvl = 30,
        .species = SPECIES_NIDORINA,
    },
    {
        .iv = 60,
        .lvl = 30,
        .species = SPECIES_NIDORINO,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_YoungCoupleGiaJes3[] = {
    {
        .iv = 0,
        .lvl = 55,
        .species = SPECIES_VOLBEAT,
    },
    {
        .iv = 0,
        .lvl = 55,
        .species = SPECIES_ILLUMISE,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_BirdKeeperMilo2[] = {
    {
        .iv = 0,
        .lvl = 57,
        .species = SPECIES_ALTARIA,
    },
    {
        .iv = 0,
        .lvl = 60,
        .species = SPECIES_PELIPPER,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_BirdKeeperChaz2[] = {
    {
        .iv = 0,
        .lvl = 57,
        .species = SPECIES_DELIBIRD,
    },
    {
        .iv = 0,
        .lvl = 60,
        .species = SPECIES_ALTARIA,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_BirdKeeperHarold2[] = {
    {
        .iv = 0,
        .lvl = 57,
        .species = SPECIES_SKARMORY,
    },
    {
        .iv = 0,
        .lvl = 60,
        .species = SPECIES_NOCTOWL,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_SwimmerFemaleNicole2[] = {
    {
        .iv = 0,
        .lvl = 60,
        .species = SPECIES_PELIPPER,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_PsychicJaclyn2[] = {
    {
        .iv = 0,
        .lvl = 58,
        .species = SPECIES_GIRAFARIG,
    },
    {
        .iv = 0,
        .lvl = 59,
        .species = SPECIES_MEDICHAM,
    },
    {
        .iv = 0,
        .lvl = 60,
        .species = SPECIES_ESPEON,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_SwimmerMaleSamir2[] = {
    {
        .iv = 0,
        .lvl = 60,
        .species = SPECIES_OCTILLERY,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_HikerEarl2[] = {
    {
        .iv = 0,
        .lvl = 58,
        .species = SPECIES_AGGRON,
    },
    {
        .iv = 0,
        .lvl = 61,
        .species = SPECIES_DONPHAN,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_RuinManiacLarry2[] = {
    {
        .iv = 0,
        .lvl = 58,
        .species = SPECIES_NOSEPASS,
    },
    {
        .iv = 0,
        .lvl = 61,
        .species = SPECIES_LUNATONE,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_PokemaniacHector2[] = {
    {
        .iv = 0,
        .lvl = 58,
        .species = SPECIES_MAWILE,
    },
    {
        .iv = 0,
        .lvl = 61,
        .species = SPECIES_SHUCKLE,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_PsychicDario2[] = {
    {
        .iv = 0,
        .lvl = 62,
        .species = SPECIES_GARDEVOIR,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_PsychicRodette2[] = {
    {
        .iv = 0,
        .lvl = 60,
        .species = SPECIES_HYPNO,
    },
    {
        .iv = 0,
        .lvl = 61,
        .species = SPECIES_CLAYDOL,
    },
    {
        .iv = 0,
        .lvl = 62,
        .species = SPECIES_GRUMPIG,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_JugglerMason2[] = {
    {
        .iv = 0,
        .lvl = 60,
        .species = SPECIES_SPINDA,
    },
    {
        .iv = 0,
        .lvl = 61,
        .species = SPECIES_HITMONTOP,
    },
    {
        .iv = 0,
        .lvl = 60,
        .species = SPECIES_FORRETRESS,
    },
    {
        .iv = 0,
        .lvl = 63,
        .species = SPECIES_CLAYDOL,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_PkmnRangerNicolas2[] = {
    {
        .iv = 0,
        .lvl = 60,
        .species = SPECIES_LUDICOLO,
    },
    {
        .iv = 0,
        .lvl = 63,
        .species = SPECIES_SWELLOW,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_PkmnRangerMadeline2[] = {
    {
        .iv = 0,
        .lvl = 60,
        .species = SPECIES_TROPIUS,
    },
    {
        .iv = 0,
        .lvl = 63,
        .species = SPECIES_XATU,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_CrushGirlCyndy2[] = {
    {
        .iv = 0,
        .lvl = 60,
        .species = SPECIES_MEDICHAM,
    },
    {
        .iv = 0,
        .lvl = 61,
        .species = SPECIES_HARIYAMA,
    },
    {
        .iv = 0,
        .lvl = 62,
        .species = SPECIES_BRELOOM,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_TamerEvan2[] = {
    {
        .iv = 0,
        .lvl = 60,
        .species = SPECIES_HOUNDOOM,
    },
    {
        .iv = 0,
        .lvl = 61,
        .species = SPECIES_GRANBULL,
    },
    {
        .iv = 0,
        .lvl = 62,
        .species = SPECIES_MIGHTYENA,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_PkmnRangerJackson2[] = {
    {
        .iv = 0,
        .lvl = 60,
        .species = SPECIES_SHIFTRY,
    },
    {
        .iv = 0,
        .lvl = 61,
        .species = SPECIES_XATU,
    },
    {
        .iv = 0,
        .lvl = 62,
        .species = SPECIES_BRELOOM,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_PkmnRangerKatelyn2[] = {
    {
        .iv = 0,
        .lvl = 62,
        .species = SPECIES_SCEPTILE,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_CooltrainerLeroy2[] = {
    {
        .iv = 0,
        .lvl = 60,
        .species = SPECIES_ABSOL,
    },
    {
        .iv = 0,
        .lvl = 61,
        .species = SPECIES_HERACROSS,
    },
    {
        .iv = 0,
        .lvl = 60,
        .species = SPECIES_FLYGON,
    },
    {
        .iv = 0,
        .lvl = 61,
        .species = SPECIES_KINGDRA,
    },
    {
        .iv = 0,
        .lvl = 62,
        .species = SPECIES_AMPHAROS,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_CooltrainerMichelle2[] = {
    {
        .iv = 0,
        .lvl = 60,
        .species = SPECIES_TYRANITAR,
    },
    {
        .iv = 0,
        .lvl = 61,
        .species = SPECIES_FLYGON,
    },
    {
        .iv = 0,
        .lvl = 60,
        .species = SPECIES_SALAMENCE,
    },
    {
        .iv = 0,
        .lvl = 61,
        .species = SPECIES_HOUNDOOM,
    },
    {
        .iv = 0,
        .lvl = 62,
        .species = SPECIES_KINGDRA,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_CoolCoupleLexNya2[] = {
    {
        .iv = 0,
        .lvl = 60,
        .species = SPECIES_ALTARIA,
    },
    {
        .iv = 0,
        .lvl = 63,
        .species = SPECIES_MILOTIC,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_BugCatcherColton2[] = {
    {
        .iv = 0,
        .lvl = 17,
        .species = SPECIES_BUTTERFREE,
    },
    {
        .iv = 0,
        .lvl = 17,
        .species = SPECIES_BEEDRILL,
    },
    {
        .iv = 0,
        .lvl = 19,
        .species = SPECIES_BUTTERFREE,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_BugCatcherColton3[] = {
    {
        .iv = 0,
        .lvl = 25,
        .species = SPECIES_BUTTERFREE,
    },
    {
        .iv = 0,
        .lvl = 25,
        .species = SPECIES_BEEDRILL,
    },
    {
        .iv = 0,
        .lvl = 27,
        .species = SPECIES_BUTTERFREE,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_BugCatcherColton4[] = {
    {
        .iv = 0,
        .lvl = 50,
        .species = SPECIES_NINJASK,
    },
    {
        .iv = 0,
        .lvl = 50,
        .species = SPECIES_BEEDRILL,
    },
    {
        .iv = 0,
        .lvl = 52,
        .species = SPECIES_HERACROSS,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_SwimmerMaleMatthew2[] = {
    {
        .iv = 80,
        .lvl = 49,
        .species = SPECIES_POLIWHIRL,
    },
    {
        .iv = 80,
        .lvl = 49,
        .species = SPECIES_POLIWRATH,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_SwimmerMaleTony2[] = {
    {
        .iv = 80,
        .lvl = 49,
        .species = SPECIES_SEADRA,
    },
    {
        .iv = 80,
        .lvl = 49,
        .species = SPECIES_SEADRA,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_SwimmerFemaleMelissa2[] = {
    {
        .iv = 80,
        .lvl = 49,
        .species = SPECIES_POLIWHIRL,
    },
    {
        .iv = 80,
        .lvl = 49,
        .species = SPECIES_SEAKING,
    },
};

static const struct TrainerMonItemCustomMoves sParty_EliteFourLorelei2[] = {
    {
        .iv = 250,
        .lvl = 78,
        .species = SPECIES_WALREIN,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_SURF, MOVE_ICE_BEAM, MOVE_BODY_SLAM, MOVE_ENCORE},
    },
    {
        .iv = 250,
        .lvl = 78,
        .species = SPECIES_STARMIE,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_SURF, MOVE_THUNDER, MOVE_THUNDER_WAVE, MOVE_RECOVER},
    },
    {
        .iv = 250,
        .lvl = 78,
        .species = SPECIES_CLOYSTER,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_ICE_BEAM, MOVE_TOXIC, MOVE_EXPLOSION, MOVE_SPIKES},
    },
    {
        .iv = 250,
        .lvl = 78,
        .species = SPECIES_GLALIE,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_ICE_BEAM, MOVE_CRUNCH, MOVE_LIGHT_SCREEN, MOVE_EXPLOSION},
    },
    {
        .iv = 250,
        .lvl = 78,
        .species = SPECIES_SLOWKING,
        .heldItem = ITEM_LEFTOVERS,
        .moves = {MOVE_SURF, MOVE_PSYCHIC, MOVE_ICE_BEAM, MOVE_CALM_MIND},
    },
    {
        .iv = 250,
        .lvl = 78,
        .species = SPECIES_LAPRAS,
        .heldItem = ITEM_SITRUS_BERRY,
        .moves = {MOVE_SURF, MOVE_PSYCHIC, MOVE_CONFUSE_RAY, MOVE_ICE_BEAM},
    },
};

static const struct TrainerMonItemCustomMoves sParty_EliteFourBruno2[] = {
    {
        .iv = 250,
        .lvl = 79,
        .species = SPECIES_HITMONTOP,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_TRIPLE_KICK, MOVE_ROCK_SLIDE, MOVE_COUNTER, MOVE_DETECT},
    },
    {
        .iv = 250,
        .lvl = 79,
        .species = SPECIES_HARIYAMA,
        .heldItem = ITEM_QUICK_CLAW,
        .moves = {MOVE_CROSS_CHOP, MOVE_ROCK_SLIDE, MOVE_BULK_UP, MOVE_EARTHQUAKE},
    },
    {
        .iv = 250,
        .lvl = 79,
        .species = SPECIES_BRELOOM,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_SPORE, MOVE_SKY_UPPERCUT, MOVE_MACH_PUNCH, MOVE_LEECH_SEED},
    },
    {
        .iv = 250,
        .lvl = 79,
        .species = SPECIES_MEDICHAM,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_HI_JUMP_KICK, MOVE_ROCK_SLIDE, MOVE_PSYCHIC, MOVE_THUNDER_PUNCH},
    },
    {
        .iv = 250,
        .lvl = 79,
        .species = SPECIES_STEELIX,
        .heldItem = ITEM_LEFTOVERS,
        .moves = {MOVE_EARTHQUAKE, MOVE_IRON_TAIL, MOVE_ROCK_SLIDE, MOVE_EXPLOSION},
    },
    {
        .iv = 250,
        .lvl = 79,
        .species = SPECIES_MACHAMP,
        .heldItem = ITEM_SITRUS_BERRY,
        .moves = {MOVE_CROSS_CHOP, MOVE_EARTHQUAKE, MOVE_ROCK_SLIDE, MOVE_HYPER_BEAM},
    },
};

static const struct TrainerMonItemCustomMoves sParty_EliteFourAgatha2[] = {
    {
        .iv = 250,
        .lvl = 80,
        .species = SPECIES_MISDREAVUS,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_SHADOW_BALL, MOVE_THUNDERBOLT, MOVE_MEAN_LOOK, MOVE_PERISH_SONG},
    },
    {
        .iv = 250,
        .lvl = 80,
        .species = SPECIES_CROBAT,
        .heldItem = ITEM_LEFTOVERS,
        .moves = {MOVE_FLY, MOVE_TOXIC, MOVE_CONFUSE_RAY, MOVE_BITE},
    },
    {
        .iv = 250,
        .lvl = 80,
        .species = SPECIES_DUSCLOPS,
        .heldItem = ITEM_CHESTO_BERRY,
        .moves = {MOVE_SHADOW_BALL, MOVE_WILL_O_WISP, MOVE_ICE_BEAM, MOVE_REST},
    },
    {
        .iv = 250,
        .lvl = 80,
        .species = SPECIES_BANETTE,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_SHADOW_BALL, MOVE_WILL_O_WISP, MOVE_THUNDERBOLT, MOVE_GRUDGE},
    },
    {
        .iv = 250,
        .lvl = 80,
        .species = SPECIES_HOUNDOOM,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_FLAMETHROWER, MOVE_CRUNCH, MOVE_SOLAR_BEAM, MOVE_SUNNY_DAY},
    },
    {
        .iv = 250,
        .lvl = 80,
        .species = SPECIES_GENGAR,
        .heldItem = ITEM_SITRUS_BERRY,
        .moves = {MOVE_PSYCHIC, MOVE_CONFUSE_RAY, MOVE_EXPLOSION, MOVE_THUNDERBOLT},
    },
};

static const struct TrainerMonItemCustomMoves sParty_EliteFourLance2[] = {
    {
        .iv = 250,
        .lvl = 81,
        .species = SPECIES_KINGDRA,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_SURF, MOVE_ICE_BEAM, MOVE_DRAGON_BREATH, MOVE_SMOKESCREEN},
    },
    {
        .iv = 250,
        .lvl = 81,
        .species = SPECIES_ALTARIA,
        .heldItem = ITEM_LEFTOVERS,
        .moves = {MOVE_DRAGON_DANCE, MOVE_DRAGON_BREATH, MOVE_EARTHQUAKE, MOVE_AERIAL_ACE},
    },
    {
        .iv = 250,
        .lvl = 81,
        .species = SPECIES_FLYGON,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_EARTHQUAKE, MOVE_DRAGON_BREATH, MOVE_ROCK_SLIDE, MOVE_CRUNCH},
    },
    {
        .iv = 250,
        .lvl = 81,
        .species = SPECIES_AERODACTYL,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_ROCK_SLIDE, MOVE_EARTHQUAKE, MOVE_WING_ATTACK, MOVE_HYPER_BEAM},
    },
    {
        .iv = 250,
        .lvl = 81,
        .species = SPECIES_SALAMENCE,
        .heldItem = ITEM_SCOPE_LENS,
        .moves = {MOVE_DRAGON_CLAW, MOVE_FLY, MOVE_CRUNCH, MOVE_FLAMETHROWER},
    },
    {
        .iv = 250,
        .lvl = 81,
        .species = SPECIES_DRAGONITE,
        .heldItem = ITEM_SITRUS_BERRY,
        .moves = {MOVE_BLIZZARD, MOVE_THUNDER, MOVE_THUNDER_WAVE, MOVE_HYPER_BEAM},
    },
};

static const struct TrainerMonItemCustomMoves sParty_ChampionRematchSquirtle[] = {
    {
        .iv = 255,
        .lvl = 81,
        .species = SPECIES_ALAKAZAM,
        .heldItem = ITEM_SITRUS_BERRY,
        .moves = {MOVE_PSYCHIC, MOVE_THUNDER_WAVE, MOVE_RECOVER, MOVE_REFLECT},
    },
    {
        .iv = 255,
        .lvl = 81,
        .species = SPECIES_MACHAMP,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_CROSS_CHOP, MOVE_ROCK_SLIDE, MOVE_EARTHQUAKE, MOVE_BODY_SLAM},
    },
    {
        .iv = 255,
        .lvl = 81,
        .species = SPECIES_TYRANITAR,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_ROCK_SLIDE, MOVE_CRUNCH, MOVE_EARTHQUAKE, MOVE_FLAMETHROWER},
    },
    {
        .iv = 255,
        .lvl = 81,
        .species = SPECIES_GYARADOS,
        .heldItem = ITEM_LEFTOVERS,
        .moves = {MOVE_SURF, MOVE_DOUBLE_TEAM, MOVE_BODY_SLAM, MOVE_BLIZZARD},
    },
    {
        .iv = 255,
        .lvl = 81,
        .species = SPECIES_SALAMENCE,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_DRAGON_CLAW, MOVE_FLY, MOVE_EARTHQUAKE, MOVE_FLAMETHROWER},
    },
    {
        .iv = 255,
        .lvl = 82,
        .species = SPECIES_ARCANINE,
        .heldItem = ITEM_CHESTO_BERRY,
        .moves = {MOVE_FIRE_BLAST, MOVE_BODY_SLAM, MOVE_REST, MOVE_EXTREME_SPEED},
    },
};

static const struct TrainerMonItemCustomMoves sParty_ChampionRematchBulbasaur[] = {
    {
        .iv = 255,
        .lvl = 81,
        .species = SPECIES_ALAKAZAM,
        .heldItem = ITEM_SITRUS_BERRY,
        .moves = {MOVE_PSYCHIC, MOVE_THUNDER_WAVE, MOVE_RECOVER, MOVE_REFLECT},
    },
    {
        .iv = 255,
        .lvl = 81,
        .species = SPECIES_MACHAMP,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_CROSS_CHOP, MOVE_ROCK_SLIDE, MOVE_EARTHQUAKE, MOVE_BODY_SLAM},
    },
    {
        .iv = 255,
        .lvl = 81,
        .species = SPECIES_TYRANITAR,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_ROCK_SLIDE, MOVE_CRUNCH, MOVE_EARTHQUAKE, MOVE_FLAMETHROWER},
    },
    {
        .iv = 255,
        .lvl = 81,
        .species = SPECIES_GYARADOS,
        .heldItem = ITEM_LEFTOVERS,
        .moves = {MOVE_SURF, MOVE_DOUBLE_TEAM, MOVE_BODY_SLAM, MOVE_BLIZZARD},
    },
    {
        .iv = 255,
        .lvl = 81,
        .species = SPECIES_SALAMENCE,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_DRAGON_CLAW, MOVE_FLY, MOVE_EARTHQUAKE, MOVE_FLAMETHROWER},
    },
    {
        .iv = 255,
        .lvl = 82,
        .species = SPECIES_ARCANINE,
        .heldItem = ITEM_CHESTO_BERRY,
        .moves = {MOVE_FIRE_BLAST, MOVE_BODY_SLAM, MOVE_REST, MOVE_EXTREME_SPEED},
    },
};

static const struct TrainerMonItemCustomMoves sParty_ChampionRematchCharmander[] = {
    {
        .iv = 255,
        .lvl = 81,
        .species = SPECIES_ALAKAZAM,
        .heldItem = ITEM_SITRUS_BERRY,
        .moves = {MOVE_PSYCHIC, MOVE_THUNDER_WAVE, MOVE_RECOVER, MOVE_REFLECT},
    },
    {
        .iv = 255,
        .lvl = 81,
        .species = SPECIES_MACHAMP,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_CROSS_CHOP, MOVE_ROCK_SLIDE, MOVE_EARTHQUAKE, MOVE_BODY_SLAM},
    },
    {
        .iv = 255,
        .lvl = 81,
        .species = SPECIES_TYRANITAR,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_ROCK_SLIDE, MOVE_CRUNCH, MOVE_EARTHQUAKE, MOVE_FLAMETHROWER},
    },
    {
        .iv = 255,
        .lvl = 81,
        .species = SPECIES_GYARADOS,
        .heldItem = ITEM_LEFTOVERS,
        .moves = {MOVE_SURF, MOVE_DOUBLE_TEAM, MOVE_BODY_SLAM, MOVE_BLIZZARD},
    },
    {
        .iv = 255,
        .lvl = 81,
        .species = SPECIES_SALAMENCE,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_DRAGON_CLAW, MOVE_FLY, MOVE_EARTHQUAKE, MOVE_FLAMETHROWER},
    },
    {
        .iv = 255,
        .lvl = 82,
        .species = SPECIES_ARCANINE,
        .heldItem = ITEM_CHESTO_BERRY,
        .moves = {MOVE_FIRE_BLAST, MOVE_BODY_SLAM, MOVE_REST, MOVE_EXTREME_SPEED},
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_CueBallPaxton[] = {
    {
        .iv = 50,
        .lvl = 37,
        .species = SPECIES_PRIMEAPE,
    },
    {
        .iv = 50,
        .lvl = 38,
        .species = SPECIES_MUK,
    },
    {
        .iv = 50,
        .lvl = 39,
        .species = SPECIES_WEEZING,
    },
};

static const struct TrainerMonItemCustomMoves sParty_LeaderBrockRematch[] = {
    {
        .iv = 255,
        .lvl = 69,
        .species = SPECIES_OMASTAR,
        .heldItem = ITEM_QUICK_CLAW,
        .moves = {MOVE_BLIZZARD, MOVE_SURF, MOVE_ROCK_SLIDE, MOVE_SPIKES},
    },
    {
        .iv = 255,
        .lvl = 69,
        .species = SPECIES_ONIX,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_FISSURE, MOVE_EARTHQUAKE, MOVE_ROCK_SLIDE, MOVE_SCREECH},
    },
    {
        .iv = 255,
        .lvl = 69,
        .species = SPECIES_KABUTOPS,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_SLASH, MOVE_SURF, MOVE_ROCK_SLIDE, MOVE_SWORDS_DANCE},
    },
    {
        .iv = 255,
        .lvl = 69,
        .species = SPECIES_GOLEM,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_BODY_SLAM, MOVE_EARTHQUAKE, MOVE_ROCK_SLIDE, MOVE_EXPLOSION},
    },
    {
        .iv = 255,
        .lvl = 69,
        .species = SPECIES_NINETALES,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_FIRE_BLAST, MOVE_SOLAR_BEAM, MOVE_CONFUSE_RAY, MOVE_WILL_O_WISP},
    },
    {
        .iv = 255,
        .lvl = 70,
        .species = SPECIES_AERODACTYL,
        .heldItem = ITEM_SITRUS_BERRY,
        .moves = {MOVE_FLY, MOVE_EARTHQUAKE, MOVE_DOUBLE_EDGE, MOVE_ROCK_SLIDE},
    },
};

static const struct TrainerMonItemCustomMoves sParty_LeaderMistyRematch[] = {
    {
        .iv = 255,
        .lvl = 69,
        .species = SPECIES_SEADRA,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_HYDRO_PUMP, MOVE_ICE_BEAM, MOVE_DOUBLE_TEAM, MOVE_SMOKESCREEN},
    },
    {
        .iv = 255,
        .lvl = 69,
        .species = SPECIES_GOLDUCK,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_SURF, MOVE_BLIZZARD, MOVE_CONFUSION, MOVE_DISABLE},
    },
    {
        .iv = 255,
        .lvl = 69,
        .species = SPECIES_LAPRAS,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_SURF, MOVE_PSYCHIC, MOVE_ICE_BEAM, MOVE_BODY_SLAM},
    },
    {
        .iv = 255,
        .lvl = 69,
        .species = SPECIES_BLASTOISE,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_SURF, MOVE_EARTHQUAKE, MOVE_REFLECT, MOVE_ICE_BEAM},
    },
    {
        .iv = 255,
        .lvl = 69,
        .species = SPECIES_VAPOREON,
        .heldItem = ITEM_LEFTOVERS,
        .moves = {MOVE_SURF, MOVE_SUBSTITUTE, MOVE_BLIZZARD, MOVE_ACID_ARMOR},
    },
    {
        .iv = 255,
        .lvl = 70,
        .species = SPECIES_STARMIE,
        .heldItem = ITEM_SITRUS_BERRY,
        .moves = {MOVE_SURF, MOVE_RECOVER, MOVE_THUNDERBOLT, MOVE_PSYCHIC},
    },
};

static const struct TrainerMonItemCustomMoves sParty_LeaderLtSurgeRematch[] = {
    {
        .iv = 255,
        .lvl = 69,
        .species = SPECIES_ELECTRODE,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_THUNDERBOLT, MOVE_THUNDER_WAVE, MOVE_EXPLOSION, MOVE_SCREECH},
    },
    {
        .iv = 255,
        .lvl = 69,
        .species = SPECIES_MAGNETON,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_THUNDERBOLT, MOVE_THUNDER_WAVE, MOVE_REFLECT, MOVE_TRI_ATTACK},
    },
    {
        .iv = 255,
        .lvl = 69,
        .species = SPECIES_JOLTEON,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_THUNDERBOLT, MOVE_DIG, MOVE_PIN_MISSILE, MOVE_THUNDER_WAVE},
    },
    {
        .iv = 255,
        .lvl = 69,
        .species = SPECIES_PORYGON,
        .heldItem = ITEM_QUICK_CLAW,
        .moves = {MOVE_THUNDER, MOVE_BLIZZARD, MOVE_RECOVER, MOVE_TRI_ATTACK},
    },
    {
        .iv = 255,
        .lvl = 69,
        .species = SPECIES_ELECTABUZZ,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_THUNDERBOLT, MOVE_ICE_PUNCH, MOVE_PSYCHIC, MOVE_THUNDER_PUNCH},
    },
    {
        .iv = 255,
        .lvl = 70,
        .species = SPECIES_RAICHU,
        .heldItem = ITEM_SITRUS_BERRY,
        .moves = {MOVE_THUNDER, MOVE_SURF, MOVE_BODY_SLAM, MOVE_THUNDER_WAVE},
    },
};

static const struct TrainerMonItemCustomMoves sParty_LeaderErikaRematch[] = {
    {
        .iv = 255,
        .lvl = 69,
        .species = SPECIES_TANGELA,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_GIGA_DRAIN, MOVE_BIND, MOVE_STUN_SPORE, MOVE_GROWTH},
    },
    {
        .iv = 255,
        .lvl = 69,
        .species = SPECIES_VENUSAUR,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_RAZOR_LEAF, MOVE_LEECH_SEED, MOVE_SLEEP_POWDER, MOVE_GROWTH},
    },
    {
        .iv = 255,
        .lvl = 69,
        .species = SPECIES_PARASECT,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_SPORE, MOVE_LEECH_LIFE, MOVE_SOLAR_BEAM, MOVE_SLASH},
    },
    {
        .iv = 255,
        .lvl = 69,
        .species = SPECIES_EXEGGUTOR,
        .heldItem = ITEM_LEFTOVERS,
        .moves = {MOVE_GIGA_DRAIN, MOVE_SUBSTITUTE, MOVE_PSYCHIC, MOVE_SLEEP_POWDER},
    },
    {
        .iv = 255,
        .lvl = 69,
        .species = SPECIES_VICTREEBEL,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_GIGA_DRAIN, MOVE_GROWTH, MOVE_SLUDGE_BOMB, MOVE_SLEEP_POWDER},
    },
    {
        .iv = 255,
        .lvl = 70,
        .species = SPECIES_VILEPLUME,
        .heldItem = ITEM_SITRUS_BERRY,
        .moves = {MOVE_GIGA_DRAIN, MOVE_SUBSTITUTE, MOVE_SLEEP_POWDER, MOVE_SLUDGE_BOMB},
    },
};

static const struct TrainerMonItemCustomMoves sParty_LeaderKogaRematch[] = {
    {
        .iv = 255,
        .lvl = 69,
        .species = SPECIES_GOLBAT,
        .heldItem = ITEM_LEFTOVERS,
        .moves = {MOVE_FLY, MOVE_TOXIC, MOVE_DOUBLE_TEAM, MOVE_CONFUSE_RAY},
    },
    {
        .iv = 255,
        .lvl = 69,
        .species = SPECIES_MUK,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_SLUDGE_BOMB, MOVE_GIGA_DRAIN, MOVE_MINIMIZE, MOVE_ACID_ARMOR},
    },
    {
        .iv = 255,
        .lvl = 69,
        .species = SPECIES_TENTACRUEL,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_SURF, MOVE_BLIZZARD, MOVE_BARRIER, MOVE_SLUDGE_BOMB},
    },
    {
        .iv = 255,
        .lvl = 69,
        .species = SPECIES_WEEZING,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_SLUDGE_BOMB, MOVE_FIRE_BLAST, MOVE_THUNDERBOLT, MOVE_EXPLOSION},
    },
    {
        .iv = 255,
        .lvl = 69,
        .species = SPECIES_ARBOK,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_SLUDGE_BOMB, MOVE_EARTHQUAKE, MOVE_ROCK_SLIDE, MOVE_GLARE},
    },
    {
        .iv = 255,
        .lvl = 70,
        .species = SPECIES_VENOMOTH,
        .heldItem = ITEM_SITRUS_BERRY,
        .moves = {MOVE_PSYCHIC, MOVE_DOUBLE_TEAM, MOVE_SIGNAL_BEAM, MOVE_SLEEP_POWDER},
    },
};

static const struct TrainerMonItemCustomMoves sParty_LeaderSabrinaRematch[] = {
    {
        .iv = 255,
        .lvl = 69,
        .species = SPECIES_MR_MIME,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_PSYCHIC, MOVE_THUNDERBOLT, MOVE_THUNDER_WAVE, MOVE_LIGHT_SCREEN},
    },
    {
        .iv = 255,
        .lvl = 69,
        .species = SPECIES_HYPNO,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_PSYCHIC, MOVE_SUBSTITUTE, MOVE_HYPNOSIS, MOVE_DREAM_EATER},
    },
    {
        .iv = 255,
        .lvl = 69,
        .species = SPECIES_SLOWBRO,
        .heldItem = ITEM_LEFTOVERS,
        .moves = {MOVE_SURF, MOVE_PSYCHIC, MOVE_REFLECT, MOVE_AMNESIA},
    },
    {
        .iv = 255,
        .lvl = 69,
        .species = SPECIES_JYNX,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_LOVELY_KISS, MOVE_DREAM_EATER, MOVE_WATER_PULSE, MOVE_PSYCHIC},
    },
    {
        .iv = 255,
        .lvl = 69,
        .species = SPECIES_GENGAR,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_PSYCHIC, MOVE_DOUBLE_TEAM, MOVE_GIGA_DRAIN, MOVE_HYPNOSIS},
    },
    {
        .iv = 255,
        .lvl = 70,
        .species = SPECIES_ALAKAZAM,
        .heldItem = ITEM_SITRUS_BERRY,
        .moves = {MOVE_PSYCHIC, MOVE_THUNDER_WAVE, MOVE_RECOVER, MOVE_CALM_MIND},
    },
};

static const struct TrainerMonItemCustomMoves sParty_LeaderBlaineRematch[] = {
    {
        .iv = 255,
        .lvl = 69,
        .species = SPECIES_RAPIDASH,
        .heldItem = ITEM_QUICK_CLAW,
        .moves = {MOVE_FIRE_BLAST, MOVE_AGILITY, MOVE_HI_JUMP_KICK, MOVE_HORN_DRILL},
    },
    {
        .iv = 255,
        .lvl = 69,
        .species = SPECIES_FLAREON,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_FLAMETHROWER, MOVE_DIG, MOVE_BITE, MOVE_QUICK_ATTACK},
    },
    {
        .iv = 255,
        .lvl = 69,
        .species = SPECIES_CHARIZARD,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_FIRE_BLAST, MOVE_EARTHQUAKE, MOVE_SWORDS_DANCE, MOVE_WING_ATTACK},
    },
    {
        .iv = 255,
        .lvl = 69,
        .species = SPECIES_NINETALES,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_FLAMETHROWER, MOVE_CONFUSE_RAY, MOVE_SOLAR_BEAM, MOVE_SHADOW_BALL},
    },
    {
        .iv = 255,
        .lvl = 69,
        .species = SPECIES_ARCANINE,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_FIRE_BLAST, MOVE_DIG, MOVE_DOUBLE_EDGE, MOVE_EXTREME_SPEED},
    },
    {
        .iv = 255,
        .lvl = 70,
        .species = SPECIES_MAGMAR,
        .heldItem = ITEM_SITRUS_BERRY,
        .moves = {MOVE_FIRE_BLAST, MOVE_THUNDER_PUNCH, MOVE_PSYCHIC, MOVE_CONFUSE_RAY},
    },
};

static const struct TrainerMonItemCustomMoves sParty_ProfOak[] = {
    {
        .iv = 255,
        .lvl = 69,
        .species = SPECIES_TAUROS,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_HYPER_BEAM, MOVE_EARTHQUAKE, MOVE_BLIZZARD, MOVE_THUNDER},
    },
    {
        .iv = 255,
        .lvl = 69,
        .species = SPECIES_MUK,
        .heldItem = ITEM_LEFTOVERS,
        .moves = {MOVE_SLUDGE_BOMB, MOVE_EARTHQUAKE, MOVE_SHADOW_BALL, MOVE_HYPER_BEAM},
    },
    {
        .iv = 255,
        .lvl = 69,
        .species = SPECIES_MR_MIME,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_PSYCHIC, MOVE_THUNDERBOLT, MOVE_SHADOW_BALL, MOVE_CALM_MIND},
    },
    {
        .iv = 255,
        .lvl = 69,
        .species = SPECIES_ELECTRODE,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_THUNDERBOLT, MOVE_THUNDER, MOVE_EXPLOSION, MOVE_REFLECT},
    },
    {
        .iv = 255,
        .lvl = 70,
        .species = SPECIES_VENUSAUR,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_SLUDGE, MOVE_SWORDS_DANCE, MOVE_EARTHQUAKE, MOVE_SLEEP_POWDER},
    },
    {
        .iv = 255,
        .lvl = 70,
        .species = SPECIES_CHARIZARD,
        .heldItem = ITEM_SITRUS_BERRY,
        .moves = {MOVE_FIRE_BLAST, MOVE_EARTHQUAKE, MOVE_SLASH, MOVE_DOUBLE_TEAM},
    },
};

static const struct TrainerMonItemCustomMoves sParty_CooltrainerSmith[] = {
    {
        .iv = 200,
        .lvl = 65,
        .species = SPECIES_AERODACTYL,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_SKY_ATTACK, MOVE_ROCK_SLIDE, MOVE_EARTHQUAKE, MOVE_HYPER_BEAM},
    },
    {
        .iv = 200,
        .lvl = 65,
        .species = SPECIES_GENGAR,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_GIGA_DRAIN, MOVE_HYPNOSIS, MOVE_PSYCHIC, MOVE_THUNDERBOLT},
    },
    {
        .iv = 200,
        .lvl = 65,
        .species = SPECIES_TENTACRUEL,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_SURF, MOVE_SLUDGE_BOMB, MOVE_ICE_BEAM, MOVE_SWORDS_DANCE},
    },
    {
        .iv = 200,
        .lvl = 65,
        .species = SPECIES_ALAKAZAM,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_PSYCHIC, MOVE_THUNDER_WAVE, MOVE_RECOVER, MOVE_REFLECT},
    },
    {
        .iv = 200,
        .lvl = 65,
        .species = SPECIES_TAUROS,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_BLIZZARD, MOVE_FIRE_BLAST, MOVE_HYPER_BEAM, MOVE_EARTHQUAKE},
    },
    {
        .iv = 200,
        .lvl = 65,
        .species = SPECIES_STARMIE,
        .heldItem = ITEM_SITRUS_BERRY,
        .moves = {MOVE_RECOVER, MOVE_PSYCHIC, MOVE_SURF, MOVE_THUNDERBOLT},
    },
};

static const struct TrainerMonItemCustomMoves sParty_CooltrainerCraig[] = {
    {
        .iv = 200,
        .lvl = 55,
        .species = SPECIES_JOLTEON,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_THUNDERBOLT, MOVE_THUNDER_WAVE, MOVE_PIN_MISSILE, MOVE_DOUBLE_TEAM},
    },
    {
        .iv = 200,
        .lvl = 55,
        .species = SPECIES_AERODACTYL,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_ROCK_SLIDE, MOVE_EARTHQUAKE, MOVE_WING_ATTACK, MOVE_HYPER_BEAM},
    },
    {
        .iv = 200,
        .lvl = 55,
        .species = SPECIES_EXEGGUTOR,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_PSYCHIC, MOVE_GIGA_DRAIN, MOVE_SLEEP_POWDER, MOVE_LEECH_SEED},
    },
    {
        .iv = 200,
        .lvl = 55,
        .species = SPECIES_SNORLAX,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_BODY_SLAM, MOVE_EARTHQUAKE, MOVE_REST, MOVE_ROCK_SLIDE},
    },
    {
        .iv = 200,
        .lvl = 55,
        .species = SPECIES_CLOYSTER,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_SURF, MOVE_ICE_BEAM, MOVE_EXPLOSION, MOVE_SPIKES},
    },
    {
        .iv = 200,
        .lvl = 55,
        .species = SPECIES_ARCANINE,
        .heldItem = ITEM_SITRUS_BERRY,
        .moves = {MOVE_FLAMETHROWER, MOVE_EXTREME_SPEED, MOVE_DOUBLE_EDGE, MOVE_DIG},
    },
};

static const struct TrainerMonNoItemCustomMoves sParty_BugCatcherVictor[] = {
    {
        .iv = 100,
        .lvl = 53,
        .species = SPECIES_SCYTHER,
        .moves = {MOVE_SLASH, MOVE_WING_ATTACK, MOVE_SWORDS_DANCE, MOVE_AGILITY},
    },
    {
        .iv = 100,
        .lvl = 53,
        .species = SPECIES_KABUTOPS,
        .moves = {MOVE_SLASH, MOVE_SURF, MOVE_ROCK_SLIDE, MOVE_SWORDS_DANCE},
    },
    {
        .iv = 100,
        .lvl = 53,
        .species = SPECIES_STARMIE,
        .moves = {MOVE_SURF, MOVE_PSYCHIC, MOVE_RECOVER, MOVE_THUNDERBOLT},
    },
    {
        .iv = 100,
        .lvl = 53,
        .species = SPECIES_BLASTOISE,
        .moves = {MOVE_SURF, MOVE_ICE_BEAM, MOVE_EARTHQUAKE, MOVE_BITE},
    },
};

// FRLG Legacy: GIOVANNI postgame rematch teams (Ground, ace Rhydon). He no longer
// dissolves his gym, so he rematches like the other seven Kanto leaders.
static const struct TrainerMonItemCustomMoves sParty_LeaderGiovanniRematch[] = {  // Tier 1 (Kanto-only)
    {
        .iv = 200,
        .lvl = 69,
        .species = SPECIES_DUGTRIO,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_EARTHQUAKE, MOVE_ROCK_SLIDE, MOVE_SAND_TOMB, MOVE_AERIAL_ACE},
    },
    {
        .iv = 200,
        .lvl = 69,
        .species = SPECIES_MAROWAK,
        .heldItem = ITEM_THICK_CLUB,
        .moves = {MOVE_EARTHQUAKE, MOVE_ROCK_SLIDE, MOVE_SWORDS_DANCE, MOVE_DOUBLE_EDGE},
    },
    {
        .iv = 200,
        .lvl = 69,
        .species = SPECIES_PERSIAN,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_RETURN, MOVE_SLASH, MOVE_SHADOW_BALL, MOVE_IRON_TAIL},
    },
    {
        .iv = 200,
        .lvl = 69,
        .species = SPECIES_NIDOQUEEN,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_EARTHQUAKE, MOVE_SLUDGE_BOMB, MOVE_ICE_BEAM, MOVE_BODY_SLAM},
    },
    {
        .iv = 200,
        .lvl = 69,
        .species = SPECIES_NIDOKING,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_EARTHQUAKE, MOVE_SLUDGE_BOMB, MOVE_THUNDERBOLT, MOVE_MEGAHORN},
    },
    {
        .iv = 250,
        .lvl = 70,
        .species = SPECIES_RHYDON,
        .heldItem = ITEM_LEFTOVERS,
        .moves = {MOVE_EARTHQUAKE, MOVE_ROCK_SLIDE, MOVE_MEGAHORN, MOVE_BRICK_BREAK},
    },
};

static const struct TrainerMonItemCustomMoves sParty_LeaderGiovanniRematch2[] = {  // Tier 2 (mixed)
    {
        .iv = 200,
        .lvl = 69,
        .species = SPECIES_DUGTRIO,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_EARTHQUAKE, MOVE_ROCK_SLIDE, MOVE_SAND_TOMB, MOVE_AERIAL_ACE},
    },
    {
        .iv = 200,
        .lvl = 69,
        .species = SPECIES_STEELIX,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_EARTHQUAKE, MOVE_ROCK_SLIDE, MOVE_IRON_TAIL, MOVE_EXPLOSION},
    },
    {
        .iv = 200,
        .lvl = 69,
        .species = SPECIES_DONPHAN,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_EARTHQUAKE, MOVE_ROCK_SLIDE, MOVE_RAPID_SPIN, MOVE_BODY_SLAM},
    },
    {
        .iv = 200,
        .lvl = 69,
        .species = SPECIES_NIDOKING,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_EARTHQUAKE, MOVE_SLUDGE_BOMB, MOVE_THUNDERBOLT, MOVE_MEGAHORN},
    },
    {
        .iv = 200,
        .lvl = 69,
        .species = SPECIES_FLYGON,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_EARTHQUAKE, MOVE_DRAGON_CLAW, MOVE_ROCK_SLIDE, MOVE_CRUNCH},
    },
    {
        .iv = 250,
        .lvl = 70,
        .species = SPECIES_RHYDON,
        .heldItem = ITEM_LEFTOVERS,
        .moves = {MOVE_EARTHQUAKE, MOVE_ROCK_SLIDE, MOVE_MEGAHORN, MOVE_BRICK_BREAK},
    },
};

static const struct TrainerMonItemCustomMoves sParty_GiovanniR3[] = {  // Tier 3 (post-Johto)
    {
        .iv = 250,
        .lvl = 91,
        .species = SPECIES_DUGTRIO,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_EARTHQUAKE, MOVE_ROCK_SLIDE, MOVE_SAND_TOMB, MOVE_AERIAL_ACE},
    },
    {
        .iv = 250,
        .lvl = 91,
        .species = SPECIES_GOLEM,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_EARTHQUAKE, MOVE_ROCK_SLIDE, MOVE_EXPLOSION, MOVE_BRICK_BREAK},
    },
    {
        .iv = 250,
        .lvl = 91,
        .species = SPECIES_STEELIX,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_EARTHQUAKE, MOVE_ROCK_SLIDE, MOVE_IRON_TAIL, MOVE_CRUNCH},
    },
    {
        .iv = 250,
        .lvl = 91,
        .species = SPECIES_NIDOQUEEN,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_EARTHQUAKE, MOVE_SLUDGE_BOMB, MOVE_ICE_BEAM, MOVE_SURF},
    },
    {
        .iv = 250,
        .lvl = 91,
        .species = SPECIES_NIDOKING,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_EARTHQUAKE, MOVE_SLUDGE_BOMB, MOVE_THUNDERBOLT, MOVE_MEGAHORN},
    },
    {
        .iv = 255,
        .lvl = 92,
        .species = SPECIES_RHYDON,
        .heldItem = ITEM_LEFTOVERS,
        .moves = {MOVE_EARTHQUAKE, MOVE_ROCK_SLIDE, MOVE_MEGAHORN, MOVE_BRICK_BREAK},
    },
};

// FRLG Legacy: Janine, KOGA's daughter — optional Fuchsia Gym tribute trainer (YL parity).
static const struct TrainerMonNoItemCustomMoves sParty_Janine[] = {
    {
        .iv = 150,
        .lvl = 40,
        .species = SPECIES_GOLBAT,
        .moves = {MOVE_WING_ATTACK, MOVE_CONFUSE_RAY, MOVE_SLUDGE_BOMB, MOVE_TOXIC},
    },
    {
        .iv = 150,
        .lvl = 40,
        .species = SPECIES_VENOMOTH,
        .moves = {MOVE_PSYCHIC, MOVE_SLUDGE_BOMB, MOVE_SLEEP_POWDER, MOVE_STUN_SPORE},
    },
    {
        .iv = 150,
        .lvl = 40,
        .species = SPECIES_NIDOQUEEN,
        .moves = {MOVE_EARTHQUAKE, MOVE_BODY_SLAM, MOVE_SLUDGE_BOMB, MOVE_DOUBLE_KICK},
    },
};

// FRLG Legacy: NURSE JOY — secret post-game boss in the Fuchsia Pokémon Center (YL tribute).
static const struct TrainerMonNoItemCustomMoves sParty_NurseJoy[] = {
    {
        .iv = 250,
        .lvl = 65,
        .species = SPECIES_KANGASKHAN,
        .moves = {MOVE_REST, MOVE_DOUBLE_TEAM, MOVE_FISSURE, MOVE_DOUBLE_EDGE},
    },
    {
        .iv = 250,
        .lvl = 65,
        .species = SPECIES_SNORLAX,
        .moves = {MOVE_REST, MOVE_ICE_BEAM, MOVE_AMNESIA, MOVE_DOUBLE_TEAM},
    },
    {
        .iv = 250,
        .lvl = 65,
        .species = SPECIES_STARMIE,
        .moves = {MOVE_RECOVER, MOVE_PSYCHIC, MOVE_THUNDER_WAVE, MOVE_SUBSTITUTE},
    },
    {
        .iv = 250,
        .lvl = 65,
        .species = SPECIES_PORYGON,
        .moves = {MOVE_REFLECT, MOVE_BLIZZARD, MOVE_RECOVER, MOVE_THUNDER_WAVE},
    },
    {
        .iv = 250,
        .lvl = 65,
        .species = SPECIES_EXEGGUTOR,
        .moves = {MOVE_SOFT_BOILED, MOVE_REFLECT, MOVE_DREAM_EATER, MOVE_SLEEP_POWDER},
    },
    {
        .iv = 250,
        .lvl = 65,
        .species = SPECIES_CHANSEY,
        .moves = {MOVE_SOFT_BOILED, MOVE_REFLECT, MOVE_EGG_BOMB, MOVE_THUNDER_WAVE},
    },
};

// FRLG Legacy: OFFICER JENNY — secret post-game boss in Vermilion City (YL tribute).
static const struct TrainerMonNoItemCustomMoves sParty_OfficerJenny[] = {
    {
        .iv = 250,
        .lvl = 65,
        .species = SPECIES_PIDGEOT,
        .moves = {MOVE_TAKE_DOWN, MOVE_AGILITY, MOVE_SKY_ATTACK, MOVE_TOXIC},
    },
    {
        .iv = 250,
        .lvl = 65,
        .species = SPECIES_BLASTOISE,
        .moves = {MOVE_SURF, MOVE_EARTHQUAKE, MOVE_ICE_BEAM, MOVE_BODY_SLAM},
    },
    {
        .iv = 250,
        .lvl = 65,
        .species = SPECIES_TANGELA,
        .moves = {MOVE_MEGA_DRAIN, MOVE_SLEEP_POWDER, MOVE_MIMIC, MOVE_BIND},
    },
    {
        .iv = 250,
        .lvl = 65,
        .species = SPECIES_GENGAR,
        .moves = {MOVE_PSYCHIC, MOVE_NIGHT_SHADE, MOVE_HYPNOSIS, MOVE_THUNDERBOLT},
    },
    {
        .iv = 250,
        .lvl = 65,
        .species = SPECIES_PARASECT,
        .moves = {MOVE_SPORE, MOVE_MEGA_DRAIN, MOVE_SLASH, MOVE_LEECH_LIFE},
    },
    {
        .iv = 250,
        .lvl = 65,
        .species = SPECIES_ARCANINE,
        .moves = {MOVE_REFLECT, MOVE_FIRE_BLAST, MOVE_BODY_SLAM, MOVE_DIG},
    },
};

static const struct TrainerMonNoItemCustomMoves sParty_BeautyViola[] = {
    {
        .iv = 100,
        .lvl = 53,
        .species = SPECIES_RAICHU,
        .moves = {MOVE_THUNDERBOLT, MOVE_THUNDER_WAVE, MOVE_BODY_SLAM, MOVE_QUICK_ATTACK},
    },
    {
        .iv = 100,
        .lvl = 53,
        .species = SPECIES_HYPNO,
        .moves = {MOVE_PSYCHIC, MOVE_HYPNOSIS, MOVE_DREAM_EATER, MOVE_THUNDER_WAVE},
    },
    {
        .iv = 100,
        .lvl = 53,
        .species = SPECIES_PERSIAN,
        .moves = {MOVE_SLASH, MOVE_FAKE_OUT, MOVE_WATER_PULSE, MOVE_HYPER_BEAM},
    },
    {
        .iv = 100,
        .lvl = 53,
        .species = SPECIES_TAUROS,
        .moves = {MOVE_BODY_SLAM, MOVE_EARTHQUAKE, MOVE_BLIZZARD, MOVE_FIRE_BLAST},
    },
};

static const struct TrainerMonNoItemCustomMoves sParty_BurglarSid[] = {
    {
        .iv = 100,
        .lvl = 53,
        .species = SPECIES_FLAREON,
        .moves = {MOVE_FLAMETHROWER, MOVE_DIG, MOVE_BITE, MOVE_QUICK_ATTACK},
    },
    {
        .iv = 100,
        .lvl = 53,
        .species = SPECIES_TENTACRUEL,
        .moves = {MOVE_SURF, MOVE_SLUDGE_BOMB, MOVE_ICE_BEAM, MOVE_BARRIER},
    },
    {
        .iv = 100,
        .lvl = 53,
        .species = SPECIES_NINETALES,
        .moves = {MOVE_FLAMETHROWER, MOVE_CONFUSE_RAY, MOVE_SOLAR_BEAM, MOVE_WILL_O_WISP},
    },
    {
        .iv = 100,
        .lvl = 53,
        .species = SPECIES_DEWGONG,
        .moves = {MOVE_SURF, MOVE_ICE_BEAM, MOVE_REST, MOVE_SLEEP_TALK},
    },
};

static const struct TrainerMonNoItemCustomMoves sParty_HikerBruce[] = {
    {
        .iv = 100,
        .lvl = 52,
        .species = SPECIES_AERODACTYL,
        .moves = {MOVE_ROCK_SLIDE, MOVE_EARTHQUAKE, MOVE_WING_ATTACK, MOVE_HYPER_BEAM},
    },
    {
        .iv = 100,
        .lvl = 52,
        .species = SPECIES_PARASECT,
        .moves = {MOVE_SPORE, MOVE_GIGA_DRAIN, MOVE_SLASH, MOVE_LEECH_LIFE},
    },
    {
        .iv = 100,
        .lvl = 52,
        .species = SPECIES_JOLTEON,
        .moves = {MOVE_THUNDERBOLT, MOVE_THUNDER_WAVE, MOVE_PIN_MISSILE, MOVE_DOUBLE_TEAM},
    },
    {
        .iv = 100,
        .lvl = 52,
        .species = SPECIES_ARCANINE,
        .moves = {MOVE_FLAMETHROWER, MOVE_EXTREME_SPEED, MOVE_DIG, MOVE_DOUBLE_EDGE},
    },
};

static const struct TrainerMonItemCustomMoves sParty_LeaderBrockRematch2[] = {
    {
        .iv = 255,
        .lvl = 69,
        .species = SPECIES_OMASTAR,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_SURF, MOVE_ICE_BEAM, MOVE_ROCK_SLIDE, MOVE_SPIKES},
    },
    {
        .iv = 255,
        .lvl = 69,
        .species = SPECIES_CRADILY,
        .heldItem = ITEM_LEFTOVERS,
        .moves = {MOVE_GIGA_DRAIN, MOVE_ROCK_SLIDE, MOVE_TOXIC, MOVE_RECOVER},
    },
    {
        .iv = 255,
        .lvl = 69,
        .species = SPECIES_ARMALDO,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_ROCK_SLIDE, MOVE_AERIAL_ACE, MOVE_SLASH, MOVE_PROTECT},
    },
    {
        .iv = 255,
        .lvl = 69,
        .species = SPECIES_STEELIX,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_EARTHQUAKE, MOVE_IRON_TAIL, MOVE_ROCK_SLIDE, MOVE_SCREECH},
    },
    {
        .iv = 255,
        .lvl = 69,
        .species = SPECIES_AERODACTYL,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_FLY, MOVE_EARTHQUAKE, MOVE_DOUBLE_EDGE, MOVE_ROCK_SLIDE},
    },
    {
        .iv = 255,
        .lvl = 70,
        .species = SPECIES_AGGRON,
        .heldItem = ITEM_SITRUS_BERRY,
        .moves = {MOVE_IRON_TAIL, MOVE_EARTHQUAKE, MOVE_ROCK_SLIDE, MOVE_THUNDERBOLT},
    },
};

static const struct TrainerMonItemCustomMoves sParty_LeaderMistyRematch2[] = {
    {
        .iv = 255,
        .lvl = 69,
        .species = SPECIES_LANTURN,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_SURF, MOVE_THUNDERBOLT, MOVE_THUNDER_WAVE, MOVE_CONFUSE_RAY},
    },
    {
        .iv = 255,
        .lvl = 69,
        .species = SPECIES_POLITOED,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_SURF, MOVE_HYPNOSIS, MOVE_PERISH_SONG, MOVE_BODY_SLAM},
    },
    {
        .iv = 255,
        .lvl = 69,
        .species = SPECIES_LUDICOLO,
        .heldItem = ITEM_LEFTOVERS,
        .moves = {MOVE_SURF, MOVE_GIGA_DRAIN, MOVE_ICE_BEAM, MOVE_LEECH_SEED},
    },
    {
        .iv = 255,
        .lvl = 69,
        .species = SPECIES_KINGDRA,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_SURF, MOVE_ICE_BEAM, MOVE_DRAGON_BREATH, MOVE_SMOKESCREEN},
    },
    {
        .iv = 255,
        .lvl = 69,
        .species = SPECIES_STARMIE,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_SURF, MOVE_PSYCHIC, MOVE_THUNDERBOLT, MOVE_RECOVER},
    },
    {
        .iv = 255,
        .lvl = 70,
        .species = SPECIES_MILOTIC,
        .heldItem = ITEM_SITRUS_BERRY,
        .moves = {MOVE_SURF, MOVE_ICE_BEAM, MOVE_RECOVER, MOVE_TOXIC},
    },
};

static const struct TrainerMonItemCustomMoves sParty_LeaderLtSurgeRematch2[] = {
    {
        .iv = 255,
        .lvl = 69,
        .species = SPECIES_ELECTRODE,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_THUNDERBOLT, MOVE_THUNDER_WAVE, MOVE_EXPLOSION, MOVE_SCREECH},
    },
    {
        .iv = 255,
        .lvl = 69,
        .species = SPECIES_MAGNETON,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_THUNDERBOLT, MOVE_THUNDER_WAVE, MOVE_REFLECT, MOVE_TRI_ATTACK},
    },
    {
        .iv = 255,
        .lvl = 69,
        .species = SPECIES_AMPHAROS,
        .heldItem = ITEM_LEFTOVERS,
        .moves = {MOVE_THUNDERBOLT, MOVE_FIRE_PUNCH, MOVE_THUNDER_WAVE, MOVE_LIGHT_SCREEN},
    },
    {
        .iv = 255,
        .lvl = 69,
        .species = SPECIES_MANECTRIC,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_THUNDERBOLT, MOVE_BITE, MOVE_QUICK_ATTACK, MOVE_THUNDER_WAVE},
    },
    {
        .iv = 255,
        .lvl = 69,
        .species = SPECIES_JOLTEON,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_THUNDERBOLT, MOVE_PIN_MISSILE, MOVE_DOUBLE_KICK, MOVE_THUNDER_WAVE},
    },
    {
        .iv = 255,
        .lvl = 70,
        .species = SPECIES_RAICHU,
        .heldItem = ITEM_SITRUS_BERRY,
        .moves = {MOVE_THUNDER, MOVE_SURF, MOVE_BODY_SLAM, MOVE_THUNDER_WAVE},
    },
};

static const struct TrainerMonItemCustomMoves sParty_LeaderErikaRematch2[] = {
    {
        .iv = 255,
        .lvl = 69,
        .species = SPECIES_BELLOSSOM,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_GIGA_DRAIN, MOVE_SLEEP_POWDER, MOVE_STUN_SPORE, MOVE_TOXIC},
    },
    {
        .iv = 255,
        .lvl = 69,
        .species = SPECIES_JUMPLUFF,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_SLEEP_POWDER, MOVE_LEECH_SEED, MOVE_GIGA_DRAIN, MOVE_COTTON_SPORE},
    },
    {
        .iv = 255,
        .lvl = 69,
        .species = SPECIES_TROPIUS,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_SOLAR_BEAM, MOVE_SUNNY_DAY, MOVE_AERIAL_ACE, MOVE_SYNTHESIS},
    },
    {
        .iv = 255,
        .lvl = 69,
        .species = SPECIES_SHIFTRY,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_GIGA_DRAIN, MOVE_FAINT_ATTACK, MOVE_EXPLOSION, MOVE_GROWTH},
    },
    {
        .iv = 255,
        .lvl = 69,
        .species = SPECIES_MEGANIUM,
        .heldItem = ITEM_LEFTOVERS,
        .moves = {MOVE_GIGA_DRAIN, MOVE_BODY_SLAM, MOVE_LIGHT_SCREEN, MOVE_SYNTHESIS},
    },
    {
        .iv = 255,
        .lvl = 70,
        .species = SPECIES_VILEPLUME,
        .heldItem = ITEM_SITRUS_BERRY,
        .moves = {MOVE_GIGA_DRAIN, MOVE_SLUDGE_BOMB, MOVE_SLEEP_POWDER, MOVE_SOLAR_BEAM},
    },
};

static const struct TrainerMonItemCustomMoves sParty_LeaderKogaRematch2[] = {
    {
        .iv = 255,
        .lvl = 69,
        .species = SPECIES_ARIADOS,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_SLUDGE_BOMB, MOVE_SIGNAL_BEAM, MOVE_SPIDER_WEB, MOVE_TOXIC},
    },
    {
        .iv = 255,
        .lvl = 69,
        .species = SPECIES_SWALOT,
        .heldItem = ITEM_LEFTOVERS,
        .moves = {MOVE_SLUDGE_BOMB, MOVE_TOXIC, MOVE_YAWN, MOVE_ENCORE},
    },
    {
        .iv = 255,
        .lvl = 69,
        .species = SPECIES_DUSTOX,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_TOXIC, MOVE_LIGHT_SCREEN, MOVE_MOONLIGHT, MOVE_SILVER_WIND},
    },
    {
        .iv = 255,
        .lvl = 69,
        .species = SPECIES_SEVIPER,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_SLUDGE_BOMB, MOVE_CRUNCH, MOVE_GLARE, MOVE_FLAMETHROWER},
    },
    {
        .iv = 255,
        .lvl = 69,
        .species = SPECIES_CROBAT,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_FLY, MOVE_TOXIC, MOVE_CONFUSE_RAY, MOVE_DOUBLE_TEAM},
    },
    {
        .iv = 255,
        .lvl = 70,
        .species = SPECIES_VENOMOTH,
        .heldItem = ITEM_SITRUS_BERRY,
        .moves = {MOVE_PSYCHIC, MOVE_DOUBLE_TEAM, MOVE_SIGNAL_BEAM, MOVE_SLEEP_POWDER},
    },
};

static const struct TrainerMonItemCustomMoves sParty_LeaderSabrinaRematch2[] = {
    {
        .iv = 255,
        .lvl = 69,
        .species = SPECIES_XATU,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_PSYCHIC, MOVE_CONFUSE_RAY, MOVE_LIGHT_SCREEN, MOVE_FLY},
    },
    {
        .iv = 255,
        .lvl = 69,
        .species = SPECIES_GRUMPIG,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_PSYCHIC, MOVE_LIGHT_SCREEN, MOVE_CONFUSE_RAY, MOVE_BOUNCE},
    },
    {
        .iv = 255,
        .lvl = 69,
        .species = SPECIES_WOBBUFFET,
        .heldItem = ITEM_LEFTOVERS,
        .moves = {MOVE_COUNTER, MOVE_MIRROR_COAT, MOVE_SAFEGUARD, MOVE_DESTINY_BOND},
    },
    {
        .iv = 255,
        .lvl = 69,
        .species = SPECIES_GARDEVOIR,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_PSYCHIC, MOVE_CALM_MIND, MOVE_THUNDERBOLT, MOVE_HYPNOSIS},
    },
    {
        .iv = 255,
        .lvl = 69,
        .species = SPECIES_ESPEON,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_PSYCHIC, MOVE_CALM_MIND, MOVE_SHADOW_BALL, MOVE_MORNING_SUN},
    },
    {
        .iv = 255,
        .lvl = 70,
        .species = SPECIES_ALAKAZAM,
        .heldItem = ITEM_SITRUS_BERRY,
        .moves = {MOVE_PSYCHIC, MOVE_THUNDER_WAVE, MOVE_RECOVER, MOVE_CALM_MIND},
    },
};

static const struct TrainerMonItemCustomMoves sParty_LeaderBlaineRematch2[] = {
    {
        .iv = 255,
        .lvl = 69,
        .species = SPECIES_TORKOAL,
        .heldItem = ITEM_LEFTOVERS,
        .moves = {MOVE_FLAMETHROWER, MOVE_BODY_SLAM, MOVE_YAWN, MOVE_AMNESIA},
    },
    {
        .iv = 255,
        .lvl = 69,
        .species = SPECIES_CAMERUPT,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_FLAMETHROWER, MOVE_EARTHQUAKE, MOVE_ROCK_SLIDE, MOVE_SANDSTORM},
    },
    {
        .iv = 255,
        .lvl = 69,
        .species = SPECIES_HOUNDOOM,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_FLAMETHROWER, MOVE_CRUNCH, MOVE_SOLAR_BEAM, MOVE_SUNNY_DAY},
    },
    {
        .iv = 255,
        .lvl = 69,
        .species = SPECIES_TYPHLOSION,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_FLAMETHROWER, MOVE_THUNDER_PUNCH, MOVE_EARTHQUAKE, MOVE_SMOKESCREEN},
    },
    {
        .iv = 255,
        .lvl = 69,
        .species = SPECIES_ARCANINE,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_FIRE_BLAST, MOVE_DIG, MOVE_DOUBLE_EDGE, MOVE_EXTREME_SPEED},
    },
    {
        .iv = 255,
        .lvl = 70,
        .species = SPECIES_MAGMAR,
        .heldItem = ITEM_SITRUS_BERRY,
        .moves = {MOVE_FIRE_BLAST, MOVE_THUNDER_PUNCH, MOVE_PSYCHIC, MOVE_CONFUSE_RAY},
    },
};

static const struct TrainerMonItemCustomMoves sParty_JohtoFalkner[] = {
    {
        .iv = 250,
        .lvl = 87,
        .species = SPECIES_SWELLOW,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_AERIAL_ACE, MOVE_QUICK_ATTACK, MOVE_DOUBLE_TEAM, MOVE_STEEL_WING},
    },
    {
        .iv = 250,
        .lvl = 87,
        .species = SPECIES_DODRIO,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_DRILL_PECK, MOVE_TRI_ATTACK, MOVE_STEEL_WING, MOVE_AGILITY},
    },
    {
        .iv = 250,
        .lvl = 87,
        .species = SPECIES_NOCTOWL,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_FLY, MOVE_HYPNOSIS, MOVE_DREAM_EATER, MOVE_CONFUSION},
    },
    {
        .iv = 250,
        .lvl = 87,
        .species = SPECIES_SKARMORY,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_FLY, MOVE_STEEL_WING, MOVE_TOXIC, MOVE_SAND_ATTACK},
    },
    {
        .iv = 250,
        .lvl = 88,
        .species = SPECIES_PIDGEOT,
        .heldItem = ITEM_SITRUS_BERRY,
        .moves = {MOVE_FLY, MOVE_QUICK_ATTACK, MOVE_DOUBLE_TEAM, MOVE_WING_ATTACK},
    },
};

static const struct TrainerMonItemCustomMoves sParty_JohtoBugsy[] = {
    {
        .iv = 250,
        .lvl = 87,
        .species = SPECIES_PINSIR,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_GUILLOTINE, MOVE_SUBMISSION, MOVE_STRENGTH, MOVE_SWORDS_DANCE},
    },
    {
        .iv = 250,
        .lvl = 87,
        .species = SPECIES_BEEDRILL,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_SLUDGE_BOMB, MOVE_TWINEEDLE, MOVE_AERIAL_ACE, MOVE_SWORDS_DANCE},
    },
    {
        .iv = 250,
        .lvl = 87,
        .species = SPECIES_ARIADOS,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_SLUDGE_BOMB, MOVE_SIGNAL_BEAM, MOVE_SHADOW_BALL, MOVE_SPIDER_WEB},
    },
    {
        .iv = 250,
        .lvl = 87,
        .species = SPECIES_FORRETRESS,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_EXPLOSION, MOVE_SIGNAL_BEAM, MOVE_TOXIC, MOVE_SPIKES},
    },
    {
        .iv = 250,
        .lvl = 87,
        .species = SPECIES_HERACROSS,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_MEGAHORN, MOVE_BRICK_BREAK, MOVE_AERIAL_ACE, MOVE_SWORDS_DANCE},
    },
    {
        .iv = 250,
        .lvl = 88,
        .species = SPECIES_SCIZOR,
        .heldItem = ITEM_SITRUS_BERRY,
        .moves = {MOVE_SILVER_WIND, MOVE_STEEL_WING, MOVE_AERIAL_ACE, MOVE_SWORDS_DANCE},
    },
};

static const struct TrainerMonItemCustomMoves sParty_JohtoWhitney[] = {
    {
        .iv = 250,
        .lvl = 87,
        .species = SPECIES_FURRET,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_DOUBLE_EDGE, MOVE_SHADOW_BALL, MOVE_QUICK_ATTACK, MOVE_SURF},
    },
    {
        .iv = 250,
        .lvl = 87,
        .species = SPECIES_GRANBULL,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_RETURN, MOVE_CRUNCH, MOVE_EARTHQUAKE, MOVE_THUNDER_PUNCH},
    },
    {
        .iv = 250,
        .lvl = 87,
        .species = SPECIES_GIRAFARIG,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_PSYCHIC, MOVE_CRUNCH, MOVE_THUNDERBOLT, MOVE_CALM_MIND},
    },
    {
        .iv = 250,
        .lvl = 87,
        .species = SPECIES_SNORLAX,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_BODY_SLAM, MOVE_EARTHQUAKE, MOVE_REST, MOVE_SHADOW_BALL},
    },
    {
        .iv = 250,
        .lvl = 87,
        .species = SPECIES_BLISSEY,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_DOUBLE_EDGE, MOVE_ICE_BEAM, MOVE_THUNDERBOLT, MOVE_SOFT_BOILED},
    },
    {
        .iv = 250,
        .lvl = 88,
        .species = SPECIES_MILTANK,
        .heldItem = ITEM_LEFTOVERS,
        .moves = {MOVE_BODY_SLAM, MOVE_MILK_DRINK, MOVE_EARTHQUAKE, MOVE_ATTRACT},
    },
};

static const struct TrainerMonItemCustomMoves sParty_JohtoMorty[] = {
    {
        .iv = 250,
        .lvl = 87,
        .species = SPECIES_SABLEYE,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_SHADOW_BALL, MOVE_FAINT_ATTACK, MOVE_TOXIC, MOVE_DOUBLE_TEAM},
    },
    {
        .iv = 250,
        .lvl = 87,
        .species = SPECIES_BANETTE,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_SHADOW_BALL, MOVE_WILL_O_WISP, MOVE_THUNDERBOLT, MOVE_PSYCHIC},
    },
    {
        .iv = 250,
        .lvl = 87,
        .species = SPECIES_MISDREAVUS,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_SHADOW_BALL, MOVE_THUNDERBOLT, MOVE_MEAN_LOOK, MOVE_PERISH_SONG},
    },
    {
        .iv = 250,
        .lvl = 87,
        .species = SPECIES_DUSCLOPS,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_SHADOW_BALL, MOVE_ICE_BEAM, MOVE_WILL_O_WISP, MOVE_REST},
    },
    {
        .iv = 250,
        .lvl = 87,
        .species = SPECIES_HAUNTER,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_SHADOW_BALL, MOVE_SLUDGE_BOMB, MOVE_HYPNOSIS, MOVE_DREAM_EATER},
    },
    {
        .iv = 250,
        .lvl = 88,
        .species = SPECIES_GENGAR,
        .heldItem = ITEM_SITRUS_BERRY,
        .moves = {MOVE_SHADOW_BALL, MOVE_THUNDERBOLT, MOVE_GIGA_DRAIN, MOVE_DESTINY_BOND},
    },
};

static const struct TrainerMonItemCustomMoves sParty_JohtoChuck[] = {
    {
        .iv = 250,
        .lvl = 87,
        .species = SPECIES_PRIMEAPE,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_CROSS_CHOP, MOVE_ROCK_SLIDE, MOVE_EARTHQUAKE, MOVE_BULK_UP},
    },
    {
        .iv = 250,
        .lvl = 87,
        .species = SPECIES_HITMONTOP,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_TRIPLE_KICK, MOVE_ROCK_SLIDE, MOVE_EARTHQUAKE, MOVE_DETECT},
    },
    {
        .iv = 250,
        .lvl = 87,
        .species = SPECIES_BRELOOM,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_SKY_UPPERCUT, MOVE_MACH_PUNCH, MOVE_SPORE, MOVE_LEECH_SEED},
    },
    {
        .iv = 250,
        .lvl = 87,
        .species = SPECIES_HARIYAMA,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_CROSS_CHOP, MOVE_ROCK_SLIDE, MOVE_EARTHQUAKE, MOVE_BULK_UP},
    },
    {
        .iv = 250,
        .lvl = 87,
        .species = SPECIES_HERACROSS,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_MEGAHORN, MOVE_BRICK_BREAK, MOVE_EARTHQUAKE, MOVE_ROCK_SLIDE},
    },
    {
        .iv = 250,
        .lvl = 88,
        .species = SPECIES_MACHAMP,
        .heldItem = ITEM_SITRUS_BERRY,
        .moves = {MOVE_CROSS_CHOP, MOVE_EARTHQUAKE, MOVE_ROCK_SLIDE, MOVE_BULK_UP},
    },
};

static const struct TrainerMonItemCustomMoves sParty_JohtoJasmine[] = {
    {
        .iv = 250,
        .lvl = 87,
        .species = SPECIES_MAGNETON,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_THUNDERBOLT, MOVE_THUNDER_WAVE, MOVE_TRI_ATTACK, MOVE_LIGHT_SCREEN},
    },
    {
        .iv = 250,
        .lvl = 87,
        .species = SPECIES_SKARMORY,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_STEEL_WING, MOVE_FLY, MOVE_TOXIC, MOVE_SPIKES},
    },
    {
        .iv = 250,
        .lvl = 87,
        .species = SPECIES_FORRETRESS,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_EXPLOSION, MOVE_EARTHQUAKE, MOVE_TOXIC, MOVE_SPIKES},
    },
    {
        .iv = 250,
        .lvl = 87,
        .species = SPECIES_AGGRON,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_IRON_TAIL, MOVE_EARTHQUAKE, MOVE_ROCK_SLIDE, MOVE_THUNDER_WAVE},
    },
    {
        .iv = 250,
        .lvl = 87,
        .species = SPECIES_METAGROSS,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_METEOR_MASH, MOVE_PSYCHIC, MOVE_EARTHQUAKE, MOVE_AGILITY},
    },
    {
        .iv = 250,
        .lvl = 88,
        .species = SPECIES_STEELIX,
        .heldItem = ITEM_SITRUS_BERRY,
        .moves = {MOVE_IRON_TAIL, MOVE_EARTHQUAKE, MOVE_ROCK_SLIDE, MOVE_EXPLOSION},
    },
};

static const struct TrainerMonItemCustomMoves sParty_JohtoPryce[] = {
    {
        .iv = 250,
        .lvl = 87,
        .species = SPECIES_DEWGONG,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_SURF, MOVE_ICE_BEAM, MOVE_REST, MOVE_SLEEP_TALK},
    },
    {
        .iv = 250,
        .lvl = 87,
        .species = SPECIES_CLOYSTER,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_SURF, MOVE_ICE_BEAM, MOVE_SPIKES, MOVE_EXPLOSION},
    },
    {
        .iv = 250,
        .lvl = 87,
        .species = SPECIES_PILOSWINE,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_EARTHQUAKE, MOVE_BLIZZARD, MOVE_ROCK_SLIDE, MOVE_BODY_SLAM},
    },
    {
        .iv = 250,
        .lvl = 87,
        .species = SPECIES_GLALIE,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_ICE_BEAM, MOVE_CRUNCH, MOVE_EXPLOSION, MOVE_LIGHT_SCREEN},
    },
    {
        .iv = 250,
        .lvl = 87,
        .species = SPECIES_WALREIN,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_SURF, MOVE_ICE_BEAM, MOVE_BODY_SLAM, MOVE_REST},
    },
    {
        .iv = 250,
        .lvl = 88,
        .species = SPECIES_LAPRAS,
        .heldItem = ITEM_LEFTOVERS,
        .moves = {MOVE_SURF, MOVE_ICE_BEAM, MOVE_THUNDERBOLT, MOVE_PSYCHIC},
    },
};

static const struct TrainerMonItemCustomMoves sParty_JohtoClair[] = {
    {
        .iv = 250,
        .lvl = 87,
        .species = SPECIES_ALTARIA,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_DRAGON_DANCE, MOVE_DRAGON_BREATH, MOVE_AERIAL_ACE, MOVE_EARTHQUAKE},
    },
    {
        .iv = 250,
        .lvl = 87,
        .species = SPECIES_GYARADOS,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_DRAGON_DANCE, MOVE_EARTHQUAKE, MOVE_SURF, MOVE_ICE_BEAM},
    },
    {
        .iv = 250,
        .lvl = 87,
        .species = SPECIES_FLYGON,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_DRAGON_BREATH, MOVE_EARTHQUAKE, MOVE_ROCK_SLIDE, MOVE_CRUNCH},
    },
    {
        .iv = 250,
        .lvl = 87,
        .species = SPECIES_KINGDRA,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_SURF, MOVE_ICE_BEAM, MOVE_DRAGON_BREATH, MOVE_SMOKESCREEN},
    },
    {
        .iv = 250,
        .lvl = 87,
        .species = SPECIES_SALAMENCE,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_DRAGON_CLAW, MOVE_FLY, MOVE_EARTHQUAKE, MOVE_FLAMETHROWER},
    },
    {
        .iv = 250,
        .lvl = 88,
        .species = SPECIES_DRAGONITE,
        .heldItem = ITEM_SITRUS_BERRY,
        .moves = {MOVE_DRAGON_DANCE, MOVE_DRAGON_CLAW, MOVE_EARTHQUAKE, MOVE_THUNDERBOLT},
    },
};

static const struct TrainerMonItemCustomMoves sParty_BrockR3[] = {
    {
        .iv = 250,
        .lvl = 91,
        .species = SPECIES_OMASTAR,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_SURF, MOVE_ICE_BEAM, MOVE_ROCK_SLIDE, MOVE_SPIKES},
    },
    {
        .iv = 250,
        .lvl = 91,
        .species = SPECIES_ARMALDO,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_ROCK_SLIDE, MOVE_AERIAL_ACE, MOVE_EARTHQUAKE, MOVE_SWORDS_DANCE},
    },
    {
        .iv = 250,
        .lvl = 91,
        .species = SPECIES_GOLEM,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_EARTHQUAKE, MOVE_ROCK_SLIDE, MOVE_EXPLOSION, MOVE_BODY_SLAM},
    },
    {
        .iv = 250,
        .lvl = 91,
        .species = SPECIES_STEELIX,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_EARTHQUAKE, MOVE_IRON_TAIL, MOVE_ROCK_SLIDE, MOVE_EXPLOSION},
    },
    {
        .iv = 250,
        .lvl = 91,
        .species = SPECIES_AERODACTYL,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_ROCK_SLIDE, MOVE_EARTHQUAKE, MOVE_FLY, MOVE_DOUBLE_EDGE},
    },
    {
        .iv = 250,
        .lvl = 92,
        .species = SPECIES_AGGRON,
        .heldItem = ITEM_SITRUS_BERRY,
        .moves = {MOVE_IRON_TAIL, MOVE_EARTHQUAKE, MOVE_ROCK_SLIDE, MOVE_THUNDERBOLT},
    },
};

static const struct TrainerMonItemCustomMoves sParty_MistyR3[] = {
    {
        .iv = 250,
        .lvl = 91,
        .species = SPECIES_LANTURN,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_SURF, MOVE_THUNDERBOLT, MOVE_ICE_BEAM, MOVE_CONFUSE_RAY},
    },
    {
        .iv = 250,
        .lvl = 91,
        .species = SPECIES_LUDICOLO,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_SURF, MOVE_GIGA_DRAIN, MOVE_ICE_BEAM, MOVE_LEECH_SEED},
    },
    {
        .iv = 250,
        .lvl = 91,
        .species = SPECIES_KINGDRA,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_SURF, MOVE_ICE_BEAM, MOVE_DRAGON_BREATH, MOVE_SMOKESCREEN},
    },
    {
        .iv = 250,
        .lvl = 91,
        .species = SPECIES_GYARADOS,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_DRAGON_DANCE, MOVE_EARTHQUAKE, MOVE_SURF, MOVE_ICE_BEAM},
    },
    {
        .iv = 250,
        .lvl = 91,
        .species = SPECIES_STARMIE,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_SURF, MOVE_PSYCHIC, MOVE_THUNDERBOLT, MOVE_RECOVER},
    },
    {
        .iv = 250,
        .lvl = 92,
        .species = SPECIES_MILOTIC,
        .heldItem = ITEM_LEFTOVERS,
        .moves = {MOVE_SURF, MOVE_ICE_BEAM, MOVE_RECOVER, MOVE_TOXIC},
    },
};

static const struct TrainerMonItemCustomMoves sParty_LtSurgeR3[] = {
    {
        .iv = 250,
        .lvl = 91,
        .species = SPECIES_ELECTRODE,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_THUNDERBOLT, MOVE_THUNDER_WAVE, MOVE_EXPLOSION, MOVE_SIGNAL_BEAM},
    },
    {
        .iv = 250,
        .lvl = 91,
        .species = SPECIES_MAGNETON,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_THUNDERBOLT, MOVE_THUNDER_WAVE, MOVE_TRI_ATTACK, MOVE_LIGHT_SCREEN},
    },
    {
        .iv = 250,
        .lvl = 91,
        .species = SPECIES_AMPHAROS,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_THUNDERBOLT, MOVE_FIRE_PUNCH, MOVE_THUNDER_WAVE, MOVE_LIGHT_SCREEN},
    },
    {
        .iv = 250,
        .lvl = 91,
        .species = SPECIES_MANECTRIC,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_THUNDERBOLT, MOVE_CRUNCH, MOVE_QUICK_ATTACK, MOVE_THUNDER_WAVE},
    },
    {
        .iv = 250,
        .lvl = 91,
        .species = SPECIES_JOLTEON,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_THUNDERBOLT, MOVE_PIN_MISSILE, MOVE_DOUBLE_KICK, MOVE_AGILITY},
    },
    {
        .iv = 250,
        .lvl = 92,
        .species = SPECIES_RAICHU,
        .heldItem = ITEM_SITRUS_BERRY,
        .moves = {MOVE_THUNDER, MOVE_SURF, MOVE_BRICK_BREAK, MOVE_THUNDER_WAVE},
    },
};

static const struct TrainerMonItemCustomMoves sParty_ErikaR3[] = {
    {
        .iv = 250,
        .lvl = 91,
        .species = SPECIES_BELLOSSOM,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_GIGA_DRAIN, MOVE_SLEEP_POWDER, MOVE_STUN_SPORE, MOVE_MOONLIGHT},
    },
    {
        .iv = 250,
        .lvl = 91,
        .species = SPECIES_JUMPLUFF,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_GIGA_DRAIN, MOVE_SLEEP_POWDER, MOVE_LEECH_SEED, MOVE_TOXIC},
    },
    {
        .iv = 250,
        .lvl = 91,
        .species = SPECIES_SHIFTRY,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_GIGA_DRAIN, MOVE_FAINT_ATTACK, MOVE_EXPLOSION, MOVE_SWORDS_DANCE},
    },
    {
        .iv = 250,
        .lvl = 91,
        .species = SPECIES_MEGANIUM,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_GIGA_DRAIN, MOVE_BODY_SLAM, MOVE_LIGHT_SCREEN, MOVE_SYNTHESIS},
    },
    {
        .iv = 250,
        .lvl = 91,
        .species = SPECIES_SCEPTILE,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_LEAF_BLADE, MOVE_CRUNCH, MOVE_EARTHQUAKE, MOVE_DRAGON_CLAW},
    },
    {
        .iv = 250,
        .lvl = 92,
        .species = SPECIES_VENUSAUR,
        .heldItem = ITEM_LEFTOVERS,
        .moves = {MOVE_GIGA_DRAIN, MOVE_SLUDGE_BOMB, MOVE_SLEEP_POWDER, MOVE_SYNTHESIS},
    },
};

static const struct TrainerMonItemCustomMoves sParty_KogaR3[] = {
    {
        .iv = 250,
        .lvl = 91,
        .species = SPECIES_ARIADOS,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_SLUDGE_BOMB, MOVE_SIGNAL_BEAM, MOVE_SHADOW_BALL, MOVE_SPIDER_WEB},
    },
    {
        .iv = 250,
        .lvl = 91,
        .species = SPECIES_SWALOT,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_SLUDGE_BOMB, MOVE_GIGA_DRAIN, MOVE_TOXIC, MOVE_YAWN},
    },
    {
        .iv = 250,
        .lvl = 91,
        .species = SPECIES_TENTACRUEL,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_SURF, MOVE_SLUDGE_BOMB, MOVE_ICE_BEAM, MOVE_BARRIER},
    },
    {
        .iv = 250,
        .lvl = 91,
        .species = SPECIES_WEEZING,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_SLUDGE_BOMB, MOVE_FIRE_BLAST, MOVE_THUNDERBOLT, MOVE_EXPLOSION},
    },
    {
        .iv = 250,
        .lvl = 91,
        .species = SPECIES_CROBAT,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_FLY, MOVE_SLUDGE_BOMB, MOVE_CONFUSE_RAY, MOVE_TOXIC},
    },
    {
        .iv = 250,
        .lvl = 92,
        .species = SPECIES_VENOMOTH,
        .heldItem = ITEM_SITRUS_BERRY,
        .moves = {MOVE_PSYCHIC, MOVE_SIGNAL_BEAM, MOVE_SLUDGE_BOMB, MOVE_SLEEP_POWDER},
    },
};

static const struct TrainerMonItemCustomMoves sParty_SabrinaR3[] = {
    {
        .iv = 250,
        .lvl = 91,
        .species = SPECIES_ESPEON,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_PSYCHIC, MOVE_CALM_MIND, MOVE_SHADOW_BALL, MOVE_MORNING_SUN},
    },
    {
        .iv = 250,
        .lvl = 91,
        .species = SPECIES_GARDEVOIR,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_PSYCHIC, MOVE_CALM_MIND, MOVE_THUNDERBOLT, MOVE_WILL_O_WISP},
    },
    {
        .iv = 250,
        .lvl = 91,
        .species = SPECIES_SLOWKING,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_SURF, MOVE_PSYCHIC, MOVE_ICE_BEAM, MOVE_CALM_MIND},
    },
    {
        .iv = 250,
        .lvl = 91,
        .species = SPECIES_METAGROSS,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_METEOR_MASH, MOVE_PSYCHIC, MOVE_EARTHQUAKE, MOVE_AGILITY},
    },
    {
        .iv = 250,
        .lvl = 91,
        .species = SPECIES_JYNX,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_PSYCHIC, MOVE_ICE_BEAM, MOVE_LOVELY_KISS, MOVE_CALM_MIND},
    },
    {
        .iv = 250,
        .lvl = 92,
        .species = SPECIES_ALAKAZAM,
        .heldItem = ITEM_SITRUS_BERRY,
        .moves = {MOVE_PSYCHIC, MOVE_CALM_MIND, MOVE_THUNDER_PUNCH, MOVE_RECOVER},
    },
};

static const struct TrainerMonItemCustomMoves sParty_BlaineR3[] = {
    {
        .iv = 250,
        .lvl = 91,
        .species = SPECIES_NINETALES,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_FLAMETHROWER, MOVE_SOLAR_BEAM, MOVE_CONFUSE_RAY, MOVE_SUNNY_DAY},
    },
    {
        .iv = 250,
        .lvl = 91,
        .species = SPECIES_CAMERUPT,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_FLAMETHROWER, MOVE_EARTHQUAKE, MOVE_ROCK_SLIDE, MOVE_AMNESIA},
    },
    {
        .iv = 250,
        .lvl = 91,
        .species = SPECIES_HOUNDOOM,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_FLAMETHROWER, MOVE_CRUNCH, MOVE_SOLAR_BEAM, MOVE_SUNNY_DAY},
    },
    {
        .iv = 250,
        .lvl = 91,
        .species = SPECIES_TYPHLOSION,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_FLAMETHROWER, MOVE_THUNDER_PUNCH, MOVE_EARTHQUAKE, MOVE_QUICK_ATTACK},
    },
    {
        .iv = 250,
        .lvl = 91,
        .species = SPECIES_MAGMAR,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_FIRE_BLAST, MOVE_THUNDER_PUNCH, MOVE_CROSS_CHOP, MOVE_PSYCHIC},
    },
    {
        .iv = 250,
        .lvl = 92,
        .species = SPECIES_CHARIZARD,
        .heldItem = ITEM_SITRUS_BERRY,
        .moves = {MOVE_FIRE_BLAST, MOVE_FLY, MOVE_EARTHQUAKE, MOVE_DRAGON_CLAW},
    },
};

static const struct TrainerMonItemCustomMoves sParty_LoreleiR3[] = {
    {
        .iv = 250,
        .lvl = 96,
        .species = SPECIES_DEWGONG,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_SURF, MOVE_ICE_BEAM, MOVE_REST, MOVE_SLEEP_TALK},
    },
    {
        .iv = 250,
        .lvl = 96,
        .species = SPECIES_CLOYSTER,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_SURF, MOVE_ICE_BEAM, MOVE_SPIKES, MOVE_EXPLOSION},
    },
    {
        .iv = 250,
        .lvl = 96,
        .species = SPECIES_GLALIE,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_ICE_BEAM, MOVE_CRUNCH, MOVE_EXPLOSION, MOVE_LIGHT_SCREEN},
    },
    {
        .iv = 250,
        .lvl = 96,
        .species = SPECIES_WALREIN,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_SURF, MOVE_ICE_BEAM, MOVE_BODY_SLAM, MOVE_REST},
    },
    {
        .iv = 250,
        .lvl = 96,
        .species = SPECIES_SLOWKING,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_SURF, MOVE_PSYCHIC, MOVE_ICE_BEAM, MOVE_CALM_MIND},
    },
    {
        .iv = 250,
        .lvl = 96,
        .species = SPECIES_LAPRAS,
        .heldItem = ITEM_LEFTOVERS,
        .moves = {MOVE_SURF, MOVE_ICE_BEAM, MOVE_THUNDERBOLT, MOVE_PSYCHIC},
    },
};

static const struct TrainerMonItemCustomMoves sParty_BrunoR3[] = {
    {
        .iv = 250,
        .lvl = 97,
        .species = SPECIES_HITMONTOP,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_TRIPLE_KICK, MOVE_ROCK_SLIDE, MOVE_EARTHQUAKE, MOVE_DETECT},
    },
    {
        .iv = 250,
        .lvl = 97,
        .species = SPECIES_HARIYAMA,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_CROSS_CHOP, MOVE_ROCK_SLIDE, MOVE_EARTHQUAKE, MOVE_BULK_UP},
    },
    {
        .iv = 250,
        .lvl = 97,
        .species = SPECIES_BRELOOM,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_SKY_UPPERCUT, MOVE_MACH_PUNCH, MOVE_SPORE, MOVE_LEECH_SEED},
    },
    {
        .iv = 250,
        .lvl = 97,
        .species = SPECIES_STEELIX,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_EARTHQUAKE, MOVE_IRON_TAIL, MOVE_ROCK_SLIDE, MOVE_EXPLOSION},
    },
    {
        .iv = 250,
        .lvl = 97,
        .species = SPECIES_HERACROSS,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_MEGAHORN, MOVE_BRICK_BREAK, MOVE_EARTHQUAKE, MOVE_ROCK_SLIDE},
    },
    {
        .iv = 250,
        .lvl = 97,
        .species = SPECIES_MACHAMP,
        .heldItem = ITEM_SITRUS_BERRY,
        .moves = {MOVE_CROSS_CHOP, MOVE_EARTHQUAKE, MOVE_ROCK_SLIDE, MOVE_BULK_UP},
    },
};

static const struct TrainerMonItemCustomMoves sParty_AgathaR3[] = {
    {
        .iv = 250,
        .lvl = 98,
        .species = SPECIES_MISDREAVUS,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_SHADOW_BALL, MOVE_THUNDERBOLT, MOVE_MEAN_LOOK, MOVE_PERISH_SONG},
    },
    {
        .iv = 250,
        .lvl = 98,
        .species = SPECIES_BANETTE,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_SHADOW_BALL, MOVE_WILL_O_WISP, MOVE_THUNDERBOLT, MOVE_DESTINY_BOND},
    },
    {
        .iv = 250,
        .lvl = 98,
        .species = SPECIES_DUSCLOPS,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_SHADOW_BALL, MOVE_ICE_BEAM, MOVE_WILL_O_WISP, MOVE_REST},
    },
    {
        .iv = 250,
        .lvl = 98,
        .species = SPECIES_HOUNDOOM,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_FLAMETHROWER, MOVE_CRUNCH, MOVE_SHADOW_BALL, MOVE_SUNNY_DAY},
    },
    {
        .iv = 250,
        .lvl = 98,
        .species = SPECIES_CROBAT,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_FLY, MOVE_SLUDGE_BOMB, MOVE_SHADOW_BALL, MOVE_CONFUSE_RAY},
    },
    {
        .iv = 250,
        .lvl = 98,
        .species = SPECIES_GENGAR,
        .heldItem = ITEM_SITRUS_BERRY,
        .moves = {MOVE_SHADOW_BALL, MOVE_THUNDERBOLT, MOVE_GIGA_DRAIN, MOVE_DESTINY_BOND},
    },
};

static const struct TrainerMonItemCustomMoves sParty_LanceR3[] = {
    {
        .iv = 250,
        .lvl = 99,
        .species = SPECIES_KINGDRA,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_SURF, MOVE_ICE_BEAM, MOVE_DRAGON_BREATH, MOVE_SMOKESCREEN},
    },
    {
        .iv = 250,
        .lvl = 99,
        .species = SPECIES_ALTARIA,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_DRAGON_DANCE, MOVE_DRAGON_BREATH, MOVE_AERIAL_ACE, MOVE_EARTHQUAKE},
    },
    {
        .iv = 250,
        .lvl = 99,
        .species = SPECIES_FLYGON,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_DRAGON_BREATH, MOVE_EARTHQUAKE, MOVE_ROCK_SLIDE, MOVE_CRUNCH},
    },
    {
        .iv = 250,
        .lvl = 99,
        .species = SPECIES_GYARADOS,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_DRAGON_DANCE, MOVE_EARTHQUAKE, MOVE_SURF, MOVE_ICE_BEAM},
    },
    {
        .iv = 250,
        .lvl = 99,
        .species = SPECIES_SALAMENCE,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_DRAGON_CLAW, MOVE_FLY, MOVE_EARTHQUAKE, MOVE_FLAMETHROWER},
    },
    {
        .iv = 250,
        .lvl = 99,
        .species = SPECIES_DRAGONITE,
        .heldItem = ITEM_SITRUS_BERRY,
        .moves = {MOVE_DRAGON_DANCE, MOVE_DRAGON_CLAW, MOVE_EARTHQUAKE, MOVE_THUNDERBOLT},
    },
};

static const struct TrainerMonItemCustomMoves sParty_ChampionR3[] = {
    {
        .iv = 250,
        .lvl = 100,
        .species = SPECIES_ALAKAZAM,
        .heldItem = ITEM_SITRUS_BERRY,
        .moves = {MOVE_PSYCHIC, MOVE_CALM_MIND, MOVE_THUNDER_PUNCH, MOVE_RECOVER},
    },
    {
        .iv = 250,
        .lvl = 100,
        .species = SPECIES_MACHAMP,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_CROSS_CHOP, MOVE_EARTHQUAKE, MOVE_ROCK_SLIDE, MOVE_BULK_UP},
    },
    {
        .iv = 250,
        .lvl = 100,
        .species = SPECIES_TYRANITAR,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_ROCK_SLIDE, MOVE_CRUNCH, MOVE_EARTHQUAKE, MOVE_FLAMETHROWER},
    },
    {
        .iv = 250,
        .lvl = 100,
        .species = SPECIES_GYARADOS,
        .heldItem = ITEM_LEFTOVERS,
        .moves = {MOVE_DRAGON_DANCE, MOVE_EARTHQUAKE, MOVE_SURF, MOVE_ICE_BEAM},
    },
    {
        .iv = 250,
        .lvl = 100,
        .species = SPECIES_SALAMENCE,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_DRAGON_CLAW, MOVE_FLY, MOVE_EARTHQUAKE, MOVE_FLAMETHROWER},
    },
    {
        .iv = 250,
        .lvl = 100,
        .species = SPECIES_ARCANINE,
        .heldItem = ITEM_CHESTO_BERRY,
        .moves = {MOVE_FLAMETHROWER, MOVE_EXTREME_SPEED, MOVE_CRUNCH, MOVE_REST},
    },
};

static const struct TrainerMonItemCustomMoves sParty_Hoenn21[] = {
    {
        .iv = 250,
        .lvl = 87,
        .species = SPECIES_TROPIUS,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_AERIAL_ACE, MOVE_SOLAR_BEAM, MOVE_SUNNY_DAY, MOVE_SYNTHESIS},
    },
    {
        .iv = 250,
        .lvl = 87,
        .species = SPECIES_PELIPPER,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_SURF, MOVE_FLY, MOVE_ICE_BEAM, MOVE_SUPERSONIC},
    },
    {
        .iv = 250,
        .lvl = 87,
        .species = SPECIES_SWELLOW,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_AERIAL_ACE, MOVE_QUICK_ATTACK, MOVE_DOUBLE_TEAM, MOVE_STEEL_WING},
    },
    {
        .iv = 250,
        .lvl = 87,
        .species = SPECIES_SKARMORY,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_FLY, MOVE_STEEL_WING, MOVE_TOXIC, MOVE_SPIKES},
    },
    {
        .iv = 250,
        .lvl = 88,
        .species = SPECIES_ALTARIA,
        .heldItem = ITEM_SITRUS_BERRY,
        .moves = {MOVE_DRAGON_DANCE, MOVE_AERIAL_ACE, MOVE_DRAGON_BREATH, MOVE_EARTHQUAKE},
    },
};

static const struct TrainerMonItemCustomMoves sParty_Hoenn22[] = {
    {
        .iv = 250,
        .lvl = 87,
        .species = SPECIES_ELECTRODE,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_THUNDERBOLT, MOVE_THUNDER_WAVE, MOVE_EXPLOSION, MOVE_SCREECH},
    },
    {
        .iv = 250,
        .lvl = 87,
        .species = SPECIES_MAGNETON,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_THUNDERBOLT, MOVE_THUNDER_WAVE, MOVE_TRI_ATTACK, MOVE_LIGHT_SCREEN},
    },
    {
        .iv = 250,
        .lvl = 87,
        .species = SPECIES_RAICHU,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_THUNDERBOLT, MOVE_SURF, MOVE_BRICK_BREAK, MOVE_THUNDER_WAVE},
    },
    {
        .iv = 250,
        .lvl = 87,
        .species = SPECIES_AMPHAROS,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_THUNDERBOLT, MOVE_FIRE_PUNCH, MOVE_THUNDER_WAVE, MOVE_LIGHT_SCREEN},
    },
    {
        .iv = 250,
        .lvl = 88,
        .species = SPECIES_MANECTRIC,
        .heldItem = ITEM_SITRUS_BERRY,
        .moves = {MOVE_THUNDERBOLT, MOVE_CRUNCH, MOVE_QUICK_ATTACK, MOVE_THUNDER_WAVE},
    },
};

static const struct TrainerMonItemCustomMoves sParty_Hoenn23[] = {
    {
        .iv = 250,
        .lvl = 87,
        .species = SPECIES_LINOONE,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_HEADBUTT, MOVE_SURF, MOVE_SHADOW_BALL, MOVE_BELLY_DRUM},
    },
    {
        .iv = 250,
        .lvl = 87,
        .species = SPECIES_KECLEON,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_RETURN, MOVE_SHADOW_BALL, MOVE_THUNDERBOLT, MOVE_RECOVER},
    },
    {
        .iv = 250,
        .lvl = 87,
        .species = SPECIES_VIGOROTH,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_FACADE, MOVE_SLASH, MOVE_BRICK_BREAK, MOVE_BULK_UP},
    },
    {
        .iv = 250,
        .lvl = 87,
        .species = SPECIES_ZANGOOSE,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_RETURN, MOVE_CRUSH_CLAW, MOVE_BRICK_BREAK, MOVE_SWORDS_DANCE},
    },
    {
        .iv = 250,
        .lvl = 88,
        .species = SPECIES_SLAKING,
        .heldItem = ITEM_SITRUS_BERRY,
        .moves = {MOVE_RETURN, MOVE_EARTHQUAKE, MOVE_SHADOW_BALL, MOVE_BRICK_BREAK},
    },
};

static const struct TrainerMonItemCustomMoves sParty_Hoenn24[] = {
    {
        .iv = 250,
        .lvl = 87,
        .species = SPECIES_XATU,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_PSYCHIC, MOVE_FLY, MOVE_CONFUSE_RAY, MOVE_CALM_MIND},
    },
    {
        .iv = 250,
        .lvl = 87,
        .species = SPECIES_GRUMPIG,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_PSYCHIC, MOVE_THUNDERBOLT, MOVE_CALM_MIND, MOVE_REST},
    },
    {
        .iv = 250,
        .lvl = 87,
        .species = SPECIES_SOLROCK,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_PSYCHIC, MOVE_ROCK_SLIDE, MOVE_FLAMETHROWER, MOVE_EXPLOSION},
    },
    {
        .iv = 250,
        .lvl = 87,
        .species = SPECIES_LUNATONE,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_PSYCHIC, MOVE_ICE_BEAM, MOVE_HYPNOSIS, MOVE_CALM_MIND},
    },
    {
        .iv = 250,
        .lvl = 87,
        .species = SPECIES_CLAYDOL,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_PSYCHIC, MOVE_EARTHQUAKE, MOVE_ICE_BEAM, MOVE_EXPLOSION},
    },
    {
        .iv = 250,
        .lvl = 88,
        .species = SPECIES_GARDEVOIR,
        .heldItem = ITEM_SITRUS_BERRY,
        .moves = {MOVE_PSYCHIC, MOVE_THUNDERBOLT, MOVE_CALM_MIND, MOVE_WILL_O_WISP},
    },
};

static const struct TrainerMonItemCustomMoves sParty_Hoenn25[] = {
    {
        .iv = 250,
        .lvl = 87,
        .species = SPECIES_HITMONLEE,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_HI_JUMP_KICK, MOVE_ROCK_SLIDE, MOVE_EARTHQUAKE, MOVE_MIND_READER},
    },
    {
        .iv = 250,
        .lvl = 87,
        .species = SPECIES_HITMONCHAN,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_SKY_UPPERCUT, MOVE_THUNDER_PUNCH, MOVE_ICE_PUNCH, MOVE_MACH_PUNCH},
    },
    {
        .iv = 250,
        .lvl = 87,
        .species = SPECIES_MEDICHAM,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_HI_JUMP_KICK, MOVE_ROCK_SLIDE, MOVE_PSYCHIC, MOVE_SHADOW_BALL},
    },
    {
        .iv = 250,
        .lvl = 87,
        .species = SPECIES_POLIWRATH,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_BRICK_BREAK, MOVE_SURF, MOVE_ICE_BEAM, MOVE_BULK_UP},
    },
    {
        .iv = 250,
        .lvl = 87,
        .species = SPECIES_MACHAMP,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_CROSS_CHOP, MOVE_ROCK_SLIDE, MOVE_EARTHQUAKE, MOVE_BULK_UP},
    },
    {
        .iv = 250,
        .lvl = 88,
        .species = SPECIES_HARIYAMA,
        .heldItem = ITEM_SITRUS_BERRY,
        .moves = {MOVE_CROSS_CHOP, MOVE_ROCK_SLIDE, MOVE_EARTHQUAKE, MOVE_BULK_UP},
    },
};

static const struct TrainerMonItemCustomMoves sParty_Hoenn26[] = {
    {
        .iv = 250,
        .lvl = 87,
        .species = SPECIES_GOLEM,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_EARTHQUAKE, MOVE_ROCK_SLIDE, MOVE_EXPLOSION, MOVE_BODY_SLAM},
    },
    {
        .iv = 250,
        .lvl = 87,
        .species = SPECIES_RHYDON,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_EARTHQUAKE, MOVE_ROCK_SLIDE, MOVE_MEGAHORN, MOVE_SURF},
    },
    {
        .iv = 250,
        .lvl = 87,
        .species = SPECIES_KABUTOPS,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_ROCK_SLIDE, MOVE_SURF, MOVE_SLASH, MOVE_SWORDS_DANCE},
    },
    {
        .iv = 250,
        .lvl = 87,
        .species = SPECIES_AERODACTYL,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_ROCK_SLIDE, MOVE_EARTHQUAKE, MOVE_FLY, MOVE_DOUBLE_EDGE},
    },
    {
        .iv = 250,
        .lvl = 87,
        .species = SPECIES_CRADILY,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_GIGA_DRAIN, MOVE_ROCK_SLIDE, MOVE_TOXIC, MOVE_RECOVER},
    },
    {
        .iv = 250,
        .lvl = 88,
        .species = SPECIES_AGGRON,
        .heldItem = ITEM_SITRUS_BERRY,
        .moves = {MOVE_IRON_TAIL, MOVE_EARTHQUAKE, MOVE_ROCK_SLIDE, MOVE_THUNDERBOLT},
    },
};

static const struct TrainerMonItemCustomMoves sParty_Hoenn27[] = {
    {
        .iv = 250,
        .lvl = 87,
        .species = SPECIES_SHARPEDO,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_SURF, MOVE_CRUNCH, MOVE_ICE_BEAM, MOVE_EARTHQUAKE},
    },
    {
        .iv = 250,
        .lvl = 87,
        .species = SPECIES_WHISCASH,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_SURF, MOVE_EARTHQUAKE, MOVE_ICE_BEAM, MOVE_AMNESIA},
    },
    {
        .iv = 250,
        .lvl = 87,
        .species = SPECIES_LUDICOLO,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_SURF, MOVE_GIGA_DRAIN, MOVE_ICE_BEAM, MOVE_LEECH_SEED},
    },
    {
        .iv = 250,
        .lvl = 87,
        .species = SPECIES_GYARADOS,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_DRAGON_DANCE, MOVE_EARTHQUAKE, MOVE_SURF, MOVE_ICE_BEAM},
    },
    {
        .iv = 250,
        .lvl = 87,
        .species = SPECIES_STARMIE,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_SURF, MOVE_PSYCHIC, MOVE_THUNDERBOLT, MOVE_RECOVER},
    },
    {
        .iv = 250,
        .lvl = 88,
        .species = SPECIES_MILOTIC,
        .heldItem = ITEM_LEFTOVERS,
        .moves = {MOVE_SURF, MOVE_ICE_BEAM, MOVE_RECOVER, MOVE_TOXIC},
    },
};

static const struct TrainerMonItemCustomMoves sParty_Hoenn28[] = {
    {
        .iv = 250,
        .lvl = 87,
        .species = SPECIES_MAGCARGO,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_FLAMETHROWER, MOVE_ROCK_SLIDE, MOVE_BODY_SLAM, MOVE_RECOVER},
    },
    {
        .iv = 250,
        .lvl = 87,
        .species = SPECIES_NINETALES,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_FLAMETHROWER, MOVE_SOLAR_BEAM, MOVE_CONFUSE_RAY, MOVE_SUNNY_DAY},
    },
    {
        .iv = 250,
        .lvl = 87,
        .species = SPECIES_CAMERUPT,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_FLAMETHROWER, MOVE_EARTHQUAKE, MOVE_ROCK_SLIDE, MOVE_AMNESIA},
    },
    {
        .iv = 250,
        .lvl = 87,
        .species = SPECIES_HOUNDOOM,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_FLAMETHROWER, MOVE_CRUNCH, MOVE_SOLAR_BEAM, MOVE_SUNNY_DAY},
    },
    {
        .iv = 250,
        .lvl = 87,
        .species = SPECIES_ARCANINE,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_FLAMETHROWER, MOVE_EXTREME_SPEED, MOVE_CRUNCH, MOVE_DIG},
    },
    {
        .iv = 250,
        .lvl = 88,
        .species = SPECIES_TORKOAL,
        .heldItem = ITEM_SITRUS_BERRY,
        .moves = {MOVE_FLAMETHROWER, MOVE_SOLAR_BEAM, MOVE_SUNNY_DAY, MOVE_BODY_SLAM},
    },
};

// FRLG Legacy: order-based scaling teams for the flexible gyms (badge tiers).
static const struct TrainerMonNoItemDefaultMoves sParty_LeaderErikaT4[] = {
    {
        .iv = 130,
        .lvl = 40,
        .species = SPECIES_IVYSAUR,
    },
    {
        .iv = 130,
        .lvl = 41,
        .species = SPECIES_TANGELA,
    },
    {
        .iv = 130,
        .lvl = 42,
        .species = SPECIES_VICTREEBEL,
    },
    {
        .iv = 130,
        .lvl = 42,
        .species = SPECIES_EXEGGUTOR,
    },
    {
        .iv = 130,
        .lvl = 43,
        .species = SPECIES_VILEPLUME,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_LeaderErikaT5[] = {
    {
        .iv = 130,
        .lvl = 48,
        .species = SPECIES_TANGELA,
    },
    {
        .iv = 130,
        .lvl = 49,
        .species = SPECIES_VICTREEBEL,
    },
    {
        .iv = 130,
        .lvl = 49,
        .species = SPECIES_EXEGGUTOR,
    },
    {
        .iv = 130,
        .lvl = 50,
        .species = SPECIES_VENUSAUR,
    },
    {
        .iv = 130,
        .lvl = 50,
        .species = SPECIES_VILEPLUME,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_LeaderErikaT6[] = {
    {
        .iv = 130,
        .lvl = 51,
        .species = SPECIES_TANGELA,
    },
    {
        .iv = 130,
        .lvl = 52,
        .species = SPECIES_BELLOSSOM,
    },
    {
        .iv = 130,
        .lvl = 52,
        .species = SPECIES_VICTREEBEL,
    },
    {
        .iv = 130,
        .lvl = 52,
        .species = SPECIES_EXEGGUTOR,
    },
    {
        .iv = 130,
        .lvl = 53,
        .species = SPECIES_VENUSAUR,
    },
    {
        .iv = 130,
        .lvl = 53,
        .species = SPECIES_VILEPLUME,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_LeaderKogaT3[] = {
    {
        .iv = 130,
        .lvl = 33,
        .species = SPECIES_KOFFING,
    },
    {
        .iv = 130,
        .lvl = 33,
        .species = SPECIES_GOLBAT,
    },
    {
        .iv = 130,
        .lvl = 34,
        .species = SPECIES_MUK,
    },
    {
        .iv = 130,
        .lvl = 35,
        .species = SPECIES_VENOMOTH,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_LeaderKogaT5[] = {
    {
        .iv = 130,
        .lvl = 48,
        .species = SPECIES_TENTACRUEL,
    },
    {
        .iv = 130,
        .lvl = 49,
        .species = SPECIES_WEEZING,
    },
    {
        .iv = 130,
        .lvl = 49,
        .species = SPECIES_MUK,
    },
    {
        .iv = 130,
        .lvl = 50,
        .species = SPECIES_CROBAT,
    },
    {
        .iv = 130,
        .lvl = 50,
        .species = SPECIES_VENOMOTH,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_LeaderKogaT6[] = {
    {
        .iv = 130,
        .lvl = 51,
        .species = SPECIES_ARIADOS,
    },
    {
        .iv = 130,
        .lvl = 51,
        .species = SPECIES_TENTACRUEL,
    },
    {
        .iv = 130,
        .lvl = 52,
        .species = SPECIES_WEEZING,
    },
    {
        .iv = 130,
        .lvl = 52,
        .species = SPECIES_MUK,
    },
    {
        .iv = 130,
        .lvl = 52,
        .species = SPECIES_CROBAT,
    },
    {
        .iv = 130,
        .lvl = 53,
        .species = SPECIES_VENOMOTH,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_LeaderSabrinaT3[] = {
    {
        .iv = 130,
        .lvl = 34,
        .species = SPECIES_KADABRA,
    },
    {
        .iv = 130,
        .lvl = 33,
        .species = SPECIES_MR_MIME,
    },
    {
        .iv = 130,
        .lvl = 35,
        .species = SPECIES_HYPNO,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_LeaderSabrinaT4[] = {
    {
        .iv = 130,
        .lvl = 41,
        .species = SPECIES_MR_MIME,
    },
    {
        .iv = 130,
        .lvl = 42,
        .species = SPECIES_HYPNO,
    },
    {
        .iv = 130,
        .lvl = 42,
        .species = SPECIES_KADABRA,
    },
    {
        .iv = 130,
        .lvl = 43,
        .species = SPECIES_ALAKAZAM,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_LeaderSabrinaT6[] = {
    {
        .iv = 130,
        .lvl = 51,
        .species = SPECIES_HYPNO,
    },
    {
        .iv = 130,
        .lvl = 51,
        .species = SPECIES_MR_MIME,
    },
    {
        .iv = 130,
        .lvl = 52,
        .species = SPECIES_SLOWBRO,
    },
    {
        .iv = 130,
        .lvl = 52,
        .species = SPECIES_JYNX,
    },
    {
        .iv = 130,
        .lvl = 52,
        .species = SPECIES_KADABRA,
    },
    {
        .iv = 130,
        .lvl = 53,
        .species = SPECIES_ALAKAZAM,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_LeaderBlaineT3[] = {
    {
        .iv = 130,
        .lvl = 34,
        .species = SPECIES_GROWLITHE,
    },
    {
        .iv = 130,
        .lvl = 33,
        .species = SPECIES_VULPIX,
    },
    {
        .iv = 130,
        .lvl = 34,
        .species = SPECIES_PONYTA,
    },
    {
        .iv = 130,
        .lvl = 35,
        .species = SPECIES_MAGMAR,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_LeaderBlaineT4[] = {
    {
        .iv = 130,
        .lvl = 41,
        .species = SPECIES_NINETALES,
    },
    {
        .iv = 130,
        .lvl = 42,
        .species = SPECIES_RAPIDASH,
    },
    {
        .iv = 130,
        .lvl = 42,
        .species = SPECIES_ARCANINE,
    },
    {
        .iv = 130,
        .lvl = 43,
        .species = SPECIES_MAGMAR,
    },
};

static const struct TrainerMonNoItemDefaultMoves sParty_LeaderBlaineT5[] = {
    {
        .iv = 130,
        .lvl = 48,
        .species = SPECIES_NINETALES,
    },
    {
        .iv = 130,
        .lvl = 49,
        .species = SPECIES_RAPIDASH,
    },
    {
        .iv = 130,
        .lvl = 49,
        .species = SPECIES_ARCANINE,
    },
    {
        .iv = 130,
        .lvl = 50,
        .species = SPECIES_CHARIZARD,
    },
    {
        .iv = 130,
        .lvl = 50,
        .species = SPECIES_MAGMAR,
    },
};


// Tiered-team proof case (not a real team): a single level-99 Steelix.
static const struct TrainerMonItemCustomMoves sParty_LeaderBrockTier2[] = {
    {
        .iv = 255,
        .lvl = 99,
        .species = SPECIES_STEELIX,
        .heldItem = ITEM_NONE,
        .moves = {MOVE_EARTHQUAKE, MOVE_IRON_TAIL, MOVE_ROCK_SLIDE, MOVE_SANDSTORM},
    },
};
