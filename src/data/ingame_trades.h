static const struct InGameTrade sInGameTrades[] = {
    [INGAME_TRADE_MR_MIME] = 
    {
        .nickname = _("MIMIEN"),
        .species = SPECIES_MR_MIME,
        .ivs = {20, 15, 17, 24, 23, 22},
        .abilityNum = 0,
        .otId = 1985,
        .conditions = {5, 5, 5, 30, 5},
        .personality = 0x00009cae,
        .heldItem = ITEM_NONE,
        .mailNum = 255,
        .otName = _("REYLEY"),
        .otGender = MALE,
        .sheen = 10,
        .requestedSpecies = SPECIES_ABRA
    }, 
    [INGAME_TRADE_JYNX] = 
    {
        .nickname = _("ZYNX"),
        .species = SPECIES_JYNX,
        .ivs = {18, 17, 18, 22, 25, 21},
        .abilityNum = 0,
        .otId = 36728,
        .conditions = {5, 30, 5, 5, 5},
        .personality = 0x498a2e1d,
        .heldItem = ITEM_FAB_MAIL,
        .mailNum = 0,
        .otName = _("DONTAE"),
        .otGender = MALE,
        .sheen = 10,
        .requestedSpecies = SPECIES_POLIWHIRL
    }, 
    [INGAME_TRADE_NIDORAN] = 
    {
#if defined(FIRERED)
        .nickname = _("MS. NIDO"),
        .species = SPECIES_NIDORAN_F,
        .ivs = {22, 18, 25, 19, 15, 22},
        .abilityNum = 0,
        .otId = 63184,
        .conditions = {5, 5, 5, 5, 30},
        .personality = 0x4c970b89,
        .heldItem = ITEM_TINY_MUSHROOM,
        .mailNum = 255,
        .otName = _("SAIGE"),
        .otGender = FEMALE,
        .sheen = 10,
        .requestedSpecies = SPECIES_NIDORAN_M
#elif defined(LEAFGREEN)
        .nickname = _("MR. NIDO"),
        .species = SPECIES_NIDORAN_M,
        .ivs = {19, 25, 18, 22, 22, 15},
        .abilityNum = 0,
        .otId = 63184,
        .conditions = {30, 5, 5, 5, 5},
        .personality = 0x4c970b9e,
        .heldItem = ITEM_TINY_MUSHROOM,
        .mailNum = 255,
        .otName = _("SAIGE"),
        .otGender = FEMALE,
        .sheen = 10,
        .requestedSpecies = SPECIES_NIDORAN_F
#endif
    }, 
    [INGAME_TRADE_FARFETCHD] = 
    {
        .nickname = _("CH'DING"),
        .species = SPECIES_FARFETCHD,
        .ivs = {20, 25, 21, 24, 15, 20},
        .abilityNum = 0,
        .otId = 8810,
        .conditions = {30, 5, 5, 5, 5},
        .personality = 0x151943d7,
        .heldItem = ITEM_STICK,
        .mailNum = 255,
        .otName = _("ELYSSA"),
        .otGender = MALE,
        .sheen = 10,
        .requestedSpecies = SPECIES_SPEAROW
    }, 
    [INGAME_TRADE_NIDORINOA] = 
    {
#if defined(FIRERED)
        .nickname = _("NINA"),
        .species = SPECIES_NIDORINA,
        .ivs = {22, 25, 18, 19, 22, 15},
        .abilityNum = 0,
        .otId = 13637,
        .conditions = {5, 5, 30, 5, 5},
        .personality = 0x00eeca15,
        .heldItem = ITEM_NONE,
        .mailNum = 255,
        .otName = _("TURNER"),
        .otGender = MALE,
        .sheen = 10,
        .requestedSpecies = SPECIES_NIDORINO
#elif defined(LEAFGREEN)
        .nickname = _("NINO"),
        .species = SPECIES_NIDORINO,
        .ivs = {19, 18, 25, 22, 15, 22},
        .abilityNum = 0,
        .otId = 13637,
        .conditions = {5, 5, 5, 5, 30},
        .personality = 0x00eeca19,
        .heldItem = ITEM_NONE,
        .mailNum = 255,
        .otName = _("TURNER"),
        .otGender = MALE,
        .sheen = 10,
        .requestedSpecies = SPECIES_NIDORINA
#endif
    }, 
    [INGAME_TRADE_LICKITUNG] = 
    {
        .nickname = _("MARC"),
        .species = SPECIES_LICKITUNG,
        .ivs = {24, 19, 21, 15, 23, 21},
        .abilityNum = 0,
        .otId = 1239,
        .conditions = {5, 5, 5, 5, 30},
        .personality = 0x451308ab,
        .heldItem = ITEM_NONE,
        .mailNum = 255,
        .otName = _("HADEN"),
        .otGender = MALE,
        .sheen = 10,
#if defined(FIRERED)
        .requestedSpecies = SPECIES_GOLDUCK
#elif defined(LEAFGREEN)
        .requestedSpecies = SPECIES_SLOWBRO
#endif
    }, 
    [INGAME_TRADE_ELECTRODE] = 
    {
        .nickname = _("ESPHERE"),
        .species = SPECIES_ELECTRODE,
        .ivs = {19, 16, 18, 25, 25, 19},
        .abilityNum = 1,
        .otId = 50298,
        .conditions = {30, 5, 5, 5, 5},
        .personality = 0x06341016,
        .heldItem = ITEM_NONE,
        .mailNum = 255,
        .otName = _("CLIFTON"),
        .otGender = MALE,
        .sheen = 10,
        .requestedSpecies = SPECIES_RAICHU
    }, 
    [INGAME_TRADE_TANGELA] = 
    {
        .nickname = _("TANGENY"),
        .species = SPECIES_TANGELA,
        .ivs = {22, 17, 25, 16, 23, 20},
        .abilityNum = 0,
        .otId = 60042,
        .conditions = {5, 5, 30, 5, 5},
        .personality = 0x5c77ecfa,
        .heldItem = ITEM_STARDUST,
        .mailNum = 255,
        .otName = _("NORMA"),
        .otGender = FEMALE,
        .sheen = 10,
        .requestedSpecies = SPECIES_VENONAT
    },
    [INGAME_TRADE_SEEL] = 
    {
        .nickname = _("SEELOR"),
        .species = SPECIES_SEEL,
        .ivs = {24, 15, 22, 16, 23, 22},
        .abilityNum = 0,
        .otId = 9853,
        .conditions = {5, 5, 5, 5, 30},
        .personality = 0x482cac89,
        .heldItem = ITEM_NONE,
        .mailNum = 255,
        .otName = _("GARETT"),
        .otGender = MALE,
        .sheen = 10,
        .requestedSpecies = SPECIES_PONYTA
    },
    [INGAME_TRADE_LOUDRED] = 
    {
        .nickname = _("ECHO"),
        .species = SPECIES_LOUDRED,
        .ivs = {16, 17, 13, 13, 13, 13},
        .abilityNum = 0,
        .otId = 73997,
        .conditions = {5, 5, 30, 5, 5},
        .personality = 0x8B,
        .heldItem = ITEM_WOOD_MAIL,
        .mailNum = 2,
        .otName = _("ANTON"),
        .otGender = MALE,
        .sheen = 10,
        .requestedSpecies = SPECIES_KECLEON
    },
    [INGAME_TRADE_SNORUNT] = 
    {
        .nickname = _("NIPPY"),
        .species = SPECIES_SNORUNT,
        .ivs = {14, 14, 14, 15, 15, 14},
        .abilityNum = 0,
        .otId = 12345,
        .conditions = {10, 10, 10, 10, 10},
        .personality = 0x6F,
        .heldItem = ITEM_NONE,
        .mailNum = 255,
        .otName = _("DANIELLA"),
        .otGender = FEMALE,
        .sheen = 10,
        .requestedSpecies = SPECIES_WHISMUR
    },
    [INGAME_TRADE_BAGON] = 
    {
        .nickname = _("SEASOR"),
        .species = SPECIES_BAGON,
        .ivs = {13, 15, 14, 15, 15, 14},
        .abilityNum = 0,
        .otId = 46285,
        .conditions = {5, 5, 5, 5, 30},
        .personality = 0x7F,
        .heldItem = ITEM_WAVE_MAIL,
        .mailNum = 1,
        .otName = _("SKYLAR"),
        .otGender = MALE,
        .sheen = 10,
        .requestedSpecies = SPECIES_RELICANTH
    },
    [INGAME_TRADE_NUMEL] = 
    {
        .nickname = _("MEL"),
        .species = SPECIES_NUMEL,
        .ivs = {15, 16, 13, 13, 17, 15},
        .abilityNum = 0,
        .otId = 38727,
        .conditions = {30, 5, 5, 5, 5},
        .personality = 0x84,
        .heldItem = ITEM_CHESTO_BERRY,
        .mailNum = 255,
        .otName = _("MARLI"),
        .otGender = FEMALE,
        .sheen = 10,
        .requestedSpecies = SPECIES_SHROOMISH
    },
    [INGAME_TRADE_MACHOP] =
    {
        // Crystal Legacy: Mike (Goldenrod Dept Store 5F) trades MUSCLE the Machop for an Abra. DVs $37/$66 -> IV = 2*DV+1, HP DV 12.
        .nickname = _("MUSCLE"),
        .species = SPECIES_MACHOP,
        .ivs = {25, 7, 15, 13, 13, 13},
        .abilityNum = 0,
        .otId = 37460,
        .conditions = {0, 0, 0, 0, 0},
        .personality = 0x5A310021, // female (Gen 2 DVs: Atk 3 / Spd 6 -> female)
        .heldItem = ITEM_SITRUS_BERRY, // GOLD BERRY
        .mailNum = 255,
        .otName = _("MIKE"),
        .otGender = MALE,
        .sheen = 0,
        .requestedSpecies = SPECIES_ABRA
    },
    [INGAME_TRADE_ONIX] =
    {
        // Crystal Legacy: Kyle (Violet City) trades ROCKY the Onix for a Bellsprout. DVs $96/$66, HP DV 8.
        .nickname = _("ROCKY"),
        .species = SPECIES_ONIX,
        .ivs = {17, 19, 13, 13, 13, 13},
        .abilityNum = 0,
        .otId = 48926,
        .conditions = {0, 0, 0, 0, 0},
        .personality = 0x3C7E00B4, // male
        .heldItem = ITEM_HARD_STONE,
        .mailNum = 255,
        .otName = _("KYLE"),
        .otGender = MALE,
        .sheen = 0,
        .requestedSpecies = SPECIES_BELLSPROUT
    },
    [INGAME_TRADE_VOLTORB] =
    {
        // Crystal Legacy: Tim (Olivine City) trades VOLTY the Voltorb for a Krabby. DVs $98/$88, HP DV 8.
        .nickname = _("VOLTY"),
        .species = SPECIES_VOLTORB,
        .ivs = {17, 19, 17, 17, 17, 17},
        .abilityNum = 0,
        .otId = 29189,
        .conditions = {0, 0, 0, 0, 0},
        .personality = 0x61D20079,
        .heldItem = ITEM_MAGNET,
        .mailNum = 255,
        .otName = _("TIM"),
        .otGender = MALE,
        .sheen = 0,
        .requestedSpecies = SPECIES_KRABBY
    },
    [INGAME_TRADE_MR_MIME_J] =
    {
        // Crystal Legacy: Emy (Blackthorn City) trades DORIS the Mr. Mime for a FEMALE Dodrio. DVs $77/$66, HP DV 12.
        .nickname = _("DORIS"),
        .species = SPECIES_MR_MIME,
        .ivs = {25, 15, 15, 13, 13, 13},
        .abilityNum = 0,
        .otId = 283,
        .conditions = {0, 0, 0, 0, 0},
        .personality = 0x2F5C0037, // female
        .heldItem = ITEM_TWISTED_SPOON,
        .mailNum = 255,
        .otName = _("EMY"),
        .otGender = FEMALE,
        .sheen = 0,
        .requestedSpecies = SPECIES_DODRIO,
        .requestedGender = MON_FEMALE + 1
    }
};


static const u16 sInGameTradeMailMessages[][10] = {
    {
        EC_WORD_THAT_S,
        EC_WORD_A,
        EC_WORD_HEALTHY,
        EC_POKEMON(JYNX),
        EC_WORD_EXCL,
        EC_WORD_BE,
        EC_WORD_KIND,
        EC_WORD_TO,
        EC_WORD_IT
    },
    {
        EC_WORD_I,
        EC_WORD_WILL,
        EC_WORD_MAKE,
        EC_POKEMON(RELICANTH),
        EC_WORD_TOUGH,
        EC_WORD_PLEASE,
        EC_WORD_TRAIN,
        EC_POKEMON(BAGON),
        EC_WORD_WELL
    },
    {
        EC_WORD_BE,
        EC_WORD_NICE,
        EC_WORD_TO,
        EC_POKEMON(LOUDRED),
        EC_WORD_EXCL,
        EC_POKEMON(KECLEON),
        EC_WORD_WILL,
        EC_WORD_BE,
        EC_WORD_FANTASTIC
    }
};
