// v3 nostalgia pack B (np2). Levels are RELATIVE: HoennScaleLevel() keeps each mon's gap below its own team's top mon.
static const struct TrainerMonItemDefaultMoves sParty_Np2BaseOwner[] = {
    { .iv = 150, .lvl = 36, .species = SPECIES_SANDSLASH, .heldItem = ITEM_ORAN_BERRY },
    { .iv = 150, .lvl = 36, .species = SPECIES_NOSEPASS, .heldItem = ITEM_ORAN_BERRY },
    { .iv = 150, .lvl = 38, .species = SPECIES_DUGTRIO, .heldItem = ITEM_ORAN_BERRY },
};

static const struct TrainerMonItemCustomMoves sParty_Np2StarCool[] = {
    { .iv = 200, .lvl = 40, .species = SPECIES_RAPIDASH, .heldItem = ITEM_CHARCOAL, .moves = {MOVE_FIRE_SPIN, MOVE_STOMP, MOVE_AGILITY, MOVE_FLAMETHROWER} },
    { .iv = 200, .lvl = 40, .species = SPECIES_SNEASEL, .heldItem = ITEM_NONE, .moves = {MOVE_SLASH, MOVE_ICY_WIND, MOVE_FAINT_ATTACK, MOVE_SCREECH} },
    { .iv = 200, .lvl = 41, .species = SPECIES_NINETALES, .heldItem = ITEM_NONE, .moves = {MOVE_FLAMETHROWER, MOVE_CONFUSE_RAY, MOVE_QUICK_ATTACK, MOVE_SAFEGUARD} },
    { .iv = 200, .lvl = 43, .species = SPECIES_ABSOL, .heldItem = ITEM_NONE, .moves = {MOVE_SLASH, MOVE_SWORDS_DANCE, MOVE_FAINT_ATTACK, MOVE_SUPERPOWER} },
};

static const struct TrainerMonItemCustomMoves sParty_Np2StarBeauty[] = {
    { .iv = 200, .lvl = 40, .species = SPECIES_ROSELIA, .heldItem = ITEM_NONE, .moves = {MOVE_MEGA_DRAIN, MOVE_TOXIC, MOVE_GRASS_WHISTLE, MOVE_SWEET_SCENT} },
    { .iv = 200, .lvl = 40, .species = SPECIES_SEAKING, .heldItem = ITEM_NONE, .moves = {MOVE_WATERFALL, MOVE_HORN_DRILL, MOVE_SUPERSONIC, MOVE_SURF} },
    { .iv = 200, .lvl = 41, .species = SPECIES_STARMIE, .heldItem = ITEM_NONE, .moves = {MOVE_SURF, MOVE_PSYCHIC, MOVE_RECOVER, MOVE_ICE_BEAM} },
    { .iv = 200, .lvl = 43, .species = SPECIES_MILOTIC, .heldItem = ITEM_MYSTIC_WATER, .moves = {MOVE_SURF, MOVE_ICE_BEAM, MOVE_RECOVER, MOVE_ATTRACT} },
};

static const struct TrainerMonItemCustomMoves sParty_Np2StarCute[] = {
    { .iv = 200, .lvl = 40, .species = SPECIES_PIKACHU, .heldItem = ITEM_NONE, .moves = {MOVE_THUNDERBOLT, MOVE_QUICK_ATTACK, MOVE_CHARM, MOVE_THUNDER_WAVE} },
    { .iv = 200, .lvl = 40, .species = SPECIES_CLEFABLE, .heldItem = ITEM_NONE, .moves = {MOVE_DOUBLE_SLAP, MOVE_METRONOME, MOVE_ATTRACT, MOVE_SOFT_BOILED} },
    { .iv = 200, .lvl = 41, .species = SPECIES_AZUMARILL, .heldItem = ITEM_NONE, .moves = {MOVE_SURF, MOVE_ENCORE, MOVE_CHARM, MOVE_BUBBLE_BEAM} },
    { .iv = 200, .lvl = 43, .species = SPECIES_DELCATTY, .heldItem = ITEM_SILK_SCARF, .moves = {MOVE_DOUBLE_EDGE, MOVE_ATTRACT, MOVE_SING, MOVE_SHADOW_BALL} },
};

static const struct TrainerMonItemCustomMoves sParty_Np2StarSmart[] = {
    { .iv = 200, .lvl = 40, .species = SPECIES_XATU, .heldItem = ITEM_SHARP_BEAK, .moves = {MOVE_FUTURE_SIGHT, MOVE_NIGHT_SHADE, MOVE_CONFUSE_RAY, MOVE_PSYCHIC} },
    { .iv = 200, .lvl = 40, .species = SPECIES_SLOWKING, .heldItem = ITEM_NONE, .moves = {MOVE_PSYCHIC, MOVE_SURF, MOVE_AMNESIA, MOVE_YAWN} },
    { .iv = 200, .lvl = 41, .species = SPECIES_CLAYDOL, .heldItem = ITEM_NONE, .moves = {MOVE_EARTHQUAKE, MOVE_PSYCHIC, MOVE_RAPID_SPIN, MOVE_REFLECT} },
    { .iv = 200, .lvl = 43, .species = SPECIES_ALAKAZAM, .heldItem = ITEM_TWISTED_SPOON, .moves = {MOVE_PSYCHIC, MOVE_RECOVER, MOVE_CALM_MIND, MOVE_THUNDER_PUNCH} },
};

static const struct TrainerMonItemCustomMoves sParty_Np2StarTough[] = {
    { .iv = 200, .lvl = 40, .species = SPECIES_GOLEM, .heldItem = ITEM_NONE, .moves = {MOVE_EARTHQUAKE, MOVE_ROCK_SLIDE, MOVE_EXPLOSION, MOVE_DEFENSE_CURL} },
    { .iv = 200, .lvl = 40, .species = SPECIES_STEELIX, .heldItem = ITEM_NONE, .moves = {MOVE_IRON_TAIL, MOVE_EARTHQUAKE, MOVE_SANDSTORM, MOVE_SCREECH} },
    { .iv = 200, .lvl = 41, .species = SPECIES_HARIYAMA, .heldItem = ITEM_NONE, .moves = {MOVE_CROSS_CHOP, MOVE_SEISMIC_TOSS, MOVE_BULK_UP, MOVE_KNOCK_OFF} },
    { .iv = 200, .lvl = 43, .species = SPECIES_MACHAMP, .heldItem = ITEM_BLACK_BELT, .moves = {MOVE_CROSS_CHOP, MOVE_ROCK_SLIDE, MOVE_EARTHQUAKE, MOVE_BULK_UP} },
};

