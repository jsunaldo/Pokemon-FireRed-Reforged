// v3 Hoenn Jirachi side quest trainers: included inside gTrainers[]. BUTLER reuses the Emerald GENTLEMAN battle art with the
// JUGGLER class name (a showman), Magma encounter music (his old team).
    [TRAINER_BUTLER] = {
        .trainerClass = TRAINER_CLASS_RS_GENTLEMAN,
        .encounterMusic_gender = TRAINER_ENCOUNTER_MUSIC_MAGMA,
        .trainerPic = TRAINER_PIC_RS_GENTLEMAN,
        .trainerName = _("BUTLER"),
        .items = {ITEM_FULL_RESTORE, ITEM_FULL_RESTORE},
        .doubleBattle = FALSE,
        .aiFlags = AI_SCRIPT_CHECK_BAD_MOVE | AI_SCRIPT_TRY_TO_FAINT | AI_SCRIPT_CHECK_VIABILITY,
        .party = ITEM_CUSTOM_MOVES(sParty_Butler),
    },
