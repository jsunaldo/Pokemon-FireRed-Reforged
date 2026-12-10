// v3 beast story: Kimono Girl teams from Heart & Soul (one Eeveelution each, source level 48). The lone mon is rescaled like a Johto route trainer.
static const struct TrainerMonItemCustomMoves sParty_KimonoNaoko[] = {
    { .iv = 100, .lvl = 48, .species = SPECIES_ESPEON, .heldItem = ITEM_NONE, .moves = {MOVE_PSYCHIC, MOVE_PSYCH_UP, MOVE_SWIFT, MOVE_ENDEAVOR} },
};

static const struct TrainerMonItemCustomMoves sParty_KimonoSayo[] = {
    { .iv = 100, .lvl = 48, .species = SPECIES_JOLTEON, .heldItem = ITEM_NONE, .moves = {MOVE_THUNDERBOLT, MOVE_DOUBLE_TEAM, MOVE_THUNDER_WAVE, MOVE_ENDEAVOR} },
};

static const struct TrainerMonItemCustomMoves sParty_KimonoZuki[] = {
    { .iv = 100, .lvl = 48, .species = SPECIES_UMBREON, .heldItem = ITEM_NONE, .moves = {MOVE_FAINT_ATTACK, MOVE_CONFUSE_RAY, MOVE_SHADOW_BALL, MOVE_ENDEAVOR} },
};

static const struct TrainerMonItemCustomMoves sParty_KimonoKuni[] = {
    { .iv = 100, .lvl = 48, .species = SPECIES_VAPOREON, .heldItem = ITEM_NONE, .moves = {MOVE_SURF, MOVE_QUICK_ATTACK, MOVE_AURORA_BEAM, MOVE_ENDEAVOR} },
};

static const struct TrainerMonItemCustomMoves sParty_KimonoMiki[] = {
    { .iv = 100, .lvl = 48, .species = SPECIES_FLAREON, .heldItem = ITEM_NONE, .moves = {MOVE_FIRE_BLAST, MOVE_QUICK_ATTACK, MOVE_WILL_O_WISP, MOVE_ENDEAVOR} },
};


// Eusine (Mt. Silver grotto gate). Crystal's Drowzee 23 / Haunter 23 / Electrode 25, evolved. Data levels; Johto route scaling puts the top mon at
// 70 + Johto badges + 1 - 8 (his group is just himself), the other two keep their 2-level gap below it.
static const struct TrainerMonItemCustomMoves sParty_Eusine[] = {
    { .iv = 100, .lvl = 23, .species = SPECIES_HYPNO, .heldItem = ITEM_NONE, .moves = {MOVE_DREAM_EATER, MOVE_HYPNOSIS, MOVE_DISABLE, MOVE_PSYCHIC} },
    { .iv = 100, .lvl = 23, .species = SPECIES_GENGAR, .heldItem = ITEM_NONE, .moves = {MOVE_SHADOW_BALL, MOVE_HYPNOSIS, MOVE_MEAN_LOOK, MOVE_CURSE} },
    { .iv = 100, .lvl = 25, .species = SPECIES_ELECTRODE, .heldItem = ITEM_NONE, .moves = {MOVE_THUNDER, MOVE_SCREECH, MOVE_ROLLOUT, MOVE_SWIFT} },
};
