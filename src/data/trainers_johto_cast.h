// v3 Johto cast: included inside gTrainers[]. Battle art: Gold/Silver = official HeartGold/SoulSilver sprites (Game Freak / Nintendo), via Bulbagarden Archives;
// Elm = PROF_ELM (derivative edit of the FR Oak pic, HnS Elm colours). GBC fallbacks remain registered (TRAINER_PIC_GOLD_GBC/SILVER_GBC).
    [TRAINER_CAST_GOLD] = {
        .trainerClass = TRAINER_CLASS_PKMN_TRAINER,
        .encounterMusic_gender = TRAINER_ENCOUNTER_MUSIC_INTENSE,
        .trainerPic = TRAINER_PIC_GOLD_HGSS,
        .trainerName = _("GOLD"),
        .items = {ITEM_FULL_RESTORE, ITEM_FULL_RESTORE},
        .doubleBattle = FALSE,
        .aiFlags = AI_SCRIPT_CHECK_BAD_MOVE | AI_SCRIPT_TRY_TO_FAINT | AI_SCRIPT_CHECK_VIABILITY,
        .party = ITEM_CUSTOM_MOVES(sParty_CastGold),
    },
    [TRAINER_CAST_SILVER] = {
        .trainerClass = TRAINER_CLASS_PKMN_TRAINER, // not RIVAL_LATE: that class prints the player's rival name in battle text
        .encounterMusic_gender = TRAINER_ENCOUNTER_MUSIC_INTENSE,
        .trainerPic = TRAINER_PIC_SILVER_HGSS,
        .trainerName = _("SILVER"),
        .items = {ITEM_FULL_RESTORE, ITEM_FULL_RESTORE},
        .doubleBattle = FALSE,
        .aiFlags = AI_SCRIPT_CHECK_BAD_MOVE | AI_SCRIPT_TRY_TO_FAINT | AI_SCRIPT_CHECK_VIABILITY,
        .party = ITEM_CUSTOM_MOVES(sParty_CastSilver),
    },
    [TRAINER_CAST_ELM] = {
        .trainerClass = TRAINER_CLASS_PKMN_PROF,
        .encounterMusic_gender = TRAINER_ENCOUNTER_MUSIC_MALE,
        .trainerPic = TRAINER_PIC_PROF_ELM,
        .trainerName = _("ELM"),
        .items = {ITEM_FULL_RESTORE},
        .doubleBattle = FALSE,
        .aiFlags = AI_SCRIPT_CHECK_BAD_MOVE | AI_SCRIPT_TRY_TO_FAINT | AI_SCRIPT_CHECK_VIABILITY,
        .party = ITEM_CUSTOM_MOVES(sParty_CastElm),
    },
