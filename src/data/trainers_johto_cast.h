// v3 Johto cast: included inside gTrainers[]. Battle art is existing FR art (no Gold/Silver/Elm pics exist in the ROM):
// Gold = YOUNGSTER (cap boy), Silver = NINJA BOY (red-haired, scarf), Elm = SCIENTIST (lab coat).
    [TRAINER_CAST_GOLD] = {
        .trainerClass = TRAINER_CLASS_PKMN_TRAINER,
        .encounterMusic_gender = TRAINER_ENCOUNTER_MUSIC_INTENSE,
        .trainerPic = TRAINER_PIC_YOUNGSTER,
        .trainerName = _("GOLD"),
        .items = {ITEM_FULL_RESTORE, ITEM_FULL_RESTORE},
        .doubleBattle = FALSE,
        .aiFlags = AI_SCRIPT_CHECK_BAD_MOVE | AI_SCRIPT_TRY_TO_FAINT | AI_SCRIPT_CHECK_VIABILITY,
        .party = ITEM_CUSTOM_MOVES(sParty_CastGold),
    },
    [TRAINER_CAST_SILVER] = {
        .trainerClass = TRAINER_CLASS_PKMN_TRAINER, // not RIVAL_LATE: that class prints the player's rival name in battle text
        .encounterMusic_gender = TRAINER_ENCOUNTER_MUSIC_INTENSE,
        .trainerPic = TRAINER_PIC_NINJA_BOY,
        .trainerName = _("SILVER"),
        .items = {ITEM_FULL_RESTORE, ITEM_FULL_RESTORE},
        .doubleBattle = FALSE,
        .aiFlags = AI_SCRIPT_CHECK_BAD_MOVE | AI_SCRIPT_TRY_TO_FAINT | AI_SCRIPT_CHECK_VIABILITY,
        .party = ITEM_CUSTOM_MOVES(sParty_CastSilver),
    },
    [TRAINER_CAST_ELM] = {
        .trainerClass = TRAINER_CLASS_PKMN_PROF,
        .encounterMusic_gender = TRAINER_ENCOUNTER_MUSIC_MALE,
        .trainerPic = TRAINER_PIC_SCIENTIST,
        .trainerName = _("ELM"),
        .items = {ITEM_FULL_RESTORE},
        .doubleBattle = FALSE,
        .aiFlags = AI_SCRIPT_CHECK_BAD_MOVE | AI_SCRIPT_TRY_TO_FAINT | AI_SCRIPT_CHECK_VIABILITY,
        .party = ITEM_CUSTOM_MOVES(sParty_CastElm),
    },
