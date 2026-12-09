// v3 Tanoby Chambers: the phantom Entei. Included inside gTrainers[].
    [TRAINER_TANOBY_PHANTOM_ENTEI] = {
        .trainerClass = TRAINER_CLASS_UNOWN,
        .encounterMusic_gender = TRAINER_ENCOUNTER_MUSIC_INTENSE,
        .trainerPic = TRAINER_PIC_CHANNELER,
        .trainerName = _("ENTEI"),
        .items = {},
        .doubleBattle = FALSE,
        .aiFlags = AI_SCRIPT_CHECK_BAD_MOVE | AI_SCRIPT_TRY_TO_FAINT | AI_SCRIPT_CHECK_VIABILITY,
        .party = ITEM_CUSTOM_MOVES(sParty_TanobyPhantomEntei),
    },
