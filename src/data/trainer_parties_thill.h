// v3 Johto Trainer Hill. Levels are DATA levels; JohtoRouteScaleLevel() rescales the whole group at party creation.
static const struct TrainerMonItemCustomMoves sParty_ThillAmos[] = {
    { .iv = 90, .lvl = 48, .species = SPECIES_HITMONLEE, .heldItem = ITEM_NONE, .moves = {MOVE_HI_JUMP_KICK, MOVE_BRICK_BREAK, MOVE_ROCK_SLIDE, MOVE_ENDURE} },
    { .iv = 90, .lvl = 50, .species = SPECIES_MACHOKE, .heldItem = ITEM_NONE, .moves = {MOVE_CROSS_CHOP, MOVE_EARTHQUAKE, MOVE_ROCK_SLIDE, MOVE_BULK_UP} },
    { .iv = 90, .lvl = 51, .species = SPECIES_PRIMEAPE, .heldItem = ITEM_NONE, .moves = {MOVE_CROSS_CHOP, MOVE_ROCK_SLIDE, MOVE_SCREECH, MOVE_THRASH} },
};

static const struct TrainerMonItemCustomMoves sParty_ThillBeth[] = {
    { .iv = 90, .lvl = 48, .species = SPECIES_GOLDUCK, .heldItem = ITEM_NONE, .moves = {MOVE_SURF, MOVE_PSYCHIC, MOVE_ICE_BEAM, MOVE_DISABLE} },
    { .iv = 90, .lvl = 50, .species = SPECIES_SEAKING, .heldItem = ITEM_NONE, .moves = {MOVE_WATERFALL, MOVE_ICE_BEAM, MOVE_MEGAHORN, MOVE_AGILITY} },
    { .iv = 90, .lvl = 51, .species = SPECIES_STARMIE, .heldItem = ITEM_NONE, .moves = {MOVE_SURF, MOVE_PSYCHIC, MOVE_ICE_BEAM, MOVE_RECOVER} },
};

static const struct TrainerMonItemCustomMoves sParty_ThillCarl[] = {
    { .iv = 100, .lvl = 52, .species = SPECIES_GOLEM, .heldItem = ITEM_NONE, .moves = {MOVE_EARTHQUAKE, MOVE_ROCK_SLIDE, MOVE_EXPLOSION, MOVE_DEFENSE_CURL} },
    { .iv = 100, .lvl = 53, .species = SPECIES_STEELIX, .heldItem = ITEM_METAL_COAT, .moves = {MOVE_IRON_TAIL, MOVE_EARTHQUAKE, MOVE_ROCK_SLIDE, MOVE_SANDSTORM} },
    { .iv = 100, .lvl = 53, .species = SPECIES_DONPHAN, .heldItem = ITEM_NONE, .moves = {MOVE_EARTHQUAKE, MOVE_ROCK_SLIDE, MOVE_BODY_SLAM, MOVE_ROLLOUT} },
    { .iv = 100, .lvl = 54, .species = SPECIES_RHYDON, .heldItem = ITEM_HARD_STONE, .moves = {MOVE_EARTHQUAKE, MOVE_ROCK_SLIDE, MOVE_MEGAHORN, MOVE_SWORDS_DANCE} },
};

static const struct TrainerMonItemCustomMoves sParty_ThillDora[] = {
    { .iv = 100, .lvl = 52, .species = SPECIES_ARCANINE, .heldItem = ITEM_CHARCOAL, .moves = {MOVE_FLAMETHROWER, MOVE_EXTREME_SPEED, MOVE_CRUNCH, MOVE_IRON_TAIL} },
    { .iv = 100, .lvl = 53, .species = SPECIES_MILOTIC, .heldItem = ITEM_NONE, .moves = {MOVE_SURF, MOVE_ICE_BEAM, MOVE_RECOVER, MOVE_TOXIC} },
    { .iv = 100, .lvl = 53, .species = SPECIES_VENUSAUR, .heldItem = ITEM_MIRACLE_SEED, .moves = {MOVE_SOLAR_BEAM, MOVE_SLUDGE_BOMB, MOVE_SLEEP_POWDER, MOVE_SYNTHESIS} },
    { .iv = 100, .lvl = 54, .species = SPECIES_GYARADOS, .heldItem = ITEM_MYSTIC_WATER, .moves = {MOVE_WATERFALL, MOVE_DRAGON_DANCE, MOVE_EARTHQUAKE, MOVE_HYPER_BEAM} },
};

static const struct TrainerMonItemCustomMoves sParty_ThillEmil[] = {
    { .iv = 115, .lvl = 56, .species = SPECIES_ALAKAZAM, .heldItem = ITEM_TWISTED_SPOON, .moves = {MOVE_PSYCHIC, MOVE_RECOVER, MOVE_SHADOW_BALL, MOVE_THUNDER_WAVE} },
    { .iv = 115, .lvl = 56, .species = SPECIES_GENGAR, .heldItem = ITEM_SPELL_TAG, .moves = {MOVE_SHADOW_BALL, MOVE_SLUDGE_BOMB, MOVE_THUNDERBOLT, MOVE_HYPNOSIS} },
    { .iv = 115, .lvl = 57, .species = SPECIES_WEEZING, .heldItem = ITEM_NONE, .moves = {MOVE_SLUDGE_BOMB, MOVE_THUNDERBOLT, MOVE_FIRE_BLAST, MOVE_EXPLOSION} },
    { .iv = 115, .lvl = 57, .species = SPECIES_MAGNETON, .heldItem = ITEM_MAGNET, .moves = {MOVE_THUNDERBOLT, MOVE_THUNDER_WAVE, MOVE_TRI_ATTACK, MOVE_SCREECH} },
};

static const struct TrainerMonItemCustomMoves sParty_ThillFaye[] = {
    { .iv = 115, .lvl = 56, .species = SPECIES_JYNX, .heldItem = ITEM_NEVER_MELT_ICE, .moves = {MOVE_ICE_BEAM, MOVE_PSYCHIC, MOVE_LOVELY_KISS, MOVE_SHADOW_BALL} },
    { .iv = 115, .lvl = 57, .species = SPECIES_CLEFABLE, .heldItem = ITEM_NONE, .moves = {MOVE_SOFT_BOILED, MOVE_THUNDERBOLT, MOVE_ICE_BEAM, MOVE_MINIMIZE} },
    { .iv = 115, .lvl = 57, .species = SPECIES_ROSELIA, .heldItem = ITEM_NONE, .moves = {MOVE_GIGA_DRAIN, MOVE_SLUDGE_BOMB, MOVE_SLEEP_POWDER, MOVE_TOXIC} },
    { .iv = 115, .lvl = 58, .species = SPECIES_GARDEVOIR, .heldItem = ITEM_TWISTED_SPOON, .moves = {MOVE_PSYCHIC, MOVE_THUNDERBOLT, MOVE_CALM_MIND, MOVE_SHADOW_BALL} },
    { .iv = 115, .lvl = 58, .species = SPECIES_SLOWKING, .heldItem = ITEM_LEFTOVERS, .moves = {MOVE_SURF, MOVE_PSYCHIC, MOVE_YAWN, MOVE_CALM_MIND} },
};

static const struct TrainerMonItemCustomMoves sParty_ThillGus[] = {
    { .iv = 135, .lvl = 61, .species = SPECIES_DRAGONITE, .heldItem = ITEM_DRAGON_FANG, .moves = {MOVE_OUTRAGE, MOVE_EARTHQUAKE, MOVE_EXTREME_SPEED, MOVE_DRAGON_DANCE} },
    { .iv = 135, .lvl = 61, .species = SPECIES_KINGDRA, .heldItem = ITEM_NONE, .moves = {MOVE_SURF, MOVE_ICE_BEAM, MOVE_HYDRO_PUMP, MOVE_DRAGON_BREATH} },
    { .iv = 135, .lvl = 62, .species = SPECIES_FLYGON, .heldItem = ITEM_NONE, .moves = {MOVE_EARTHQUAKE, MOVE_DRAGON_CLAW, MOVE_FLAMETHROWER, MOVE_ROCK_SLIDE} },
    { .iv = 135, .lvl = 62, .species = SPECIES_SALAMENCE, .heldItem = ITEM_LEFTOVERS, .moves = {MOVE_DRAGON_CLAW, MOVE_FIRE_BLAST, MOVE_EARTHQUAKE, MOVE_DRAGON_DANCE} },
    { .iv = 135, .lvl = 63, .species = SPECIES_TYRANITAR, .heldItem = ITEM_SOFT_SAND, .moves = {MOVE_CRUNCH, MOVE_EARTHQUAKE, MOVE_ROCK_SLIDE, MOVE_FIRE_BLAST} },
};

static const struct TrainerMonItemCustomMoves sParty_ThillHana[] = {
    { .iv = 135, .lvl = 62, .species = SPECIES_VAPOREON, .heldItem = ITEM_NONE, .moves = {MOVE_SURF, MOVE_ICE_BEAM, MOVE_ACID_ARMOR, MOVE_WISH} },
    { .iv = 135, .lvl = 62, .species = SPECIES_JOLTEON, .heldItem = ITEM_MAGNET, .moves = {MOVE_THUNDERBOLT, MOVE_THUNDER_WAVE, MOVE_SHADOW_BALL, MOVE_PIN_MISSILE} },
    { .iv = 135, .lvl = 63, .species = SPECIES_FLAREON, .heldItem = ITEM_CHARCOAL, .moves = {MOVE_FIRE_BLAST, MOVE_QUICK_ATTACK, MOVE_SHADOW_BALL, MOVE_IRON_TAIL} },
    { .iv = 135, .lvl = 63, .species = SPECIES_ESPEON, .heldItem = ITEM_TWISTED_SPOON, .moves = {MOVE_PSYCHIC, MOVE_SHADOW_BALL, MOVE_MORNING_SUN, MOVE_REFLECT} },
    { .iv = 135, .lvl = 63, .species = SPECIES_UMBREON, .heldItem = ITEM_LEFTOVERS, .moves = {MOVE_FAINT_ATTACK, MOVE_TOXIC, MOVE_MOONLIGHT, MOVE_CONFUSE_RAY} },
    { .iv = 135, .lvl = 64, .species = SPECIES_SNORLAX, .heldItem = ITEM_LEFTOVERS, .moves = {MOVE_BODY_SLAM, MOVE_EARTHQUAKE, MOVE_SHADOW_BALL, MOVE_CURSE} },
};
