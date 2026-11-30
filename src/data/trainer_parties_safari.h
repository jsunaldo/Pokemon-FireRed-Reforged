// v3 Safari wardens. Levels are RELATIVE: E4Round2ScaleLevel() puts the top mon at GetProgressLevelCap() and keeps every
// other mon's gap below it. Movesets are Gen 1-3 era (learnable or TM/tutor in R/S/E/FRLG), items Gen 2-3.

// KANTO WARDEN: Tauros, Kangaskhan, Scyther, Pinsir, Gyarados, Dragonite (ace, last). The big Safari Zone catches.
static const struct TrainerMonItemCustomMoves sParty_WardenKanto[] = {
    { .iv = 250, .lvl = 66, .species = SPECIES_TAUROS, .heldItem = ITEM_SILK_SCARF, .moves = {MOVE_RETURN, MOVE_EARTHQUAKE, MOVE_ROCK_SLIDE, MOVE_HYPER_BEAM} },
    { .iv = 250, .lvl = 66, .species = SPECIES_KANGASKHAN, .heldItem = ITEM_LEFTOVERS, .moves = {MOVE_DOUBLE_EDGE, MOVE_EARTHQUAKE, MOVE_CRUNCH, MOVE_SUBSTITUTE} },
    { .iv = 250, .lvl = 67, .species = SPECIES_SCYTHER, .heldItem = ITEM_SILVER_POWDER, .moves = {MOVE_SWORDS_DANCE, MOVE_AERIAL_ACE, MOVE_SILVER_WIND, MOVE_QUICK_ATTACK} },
    { .iv = 250, .lvl = 67, .species = SPECIES_PINSIR, .heldItem = ITEM_SCOPE_LENS, .moves = {MOVE_SWORDS_DANCE, MOVE_RETURN, MOVE_EARTHQUAKE, MOVE_ROCK_SLIDE} },
    { .iv = 250, .lvl = 68, .species = SPECIES_GYARADOS, .heldItem = ITEM_MYSTIC_WATER, .moves = {MOVE_DRAGON_DANCE, MOVE_WATERFALL, MOVE_EARTHQUAKE, MOVE_HYPER_BEAM} },
    { .iv = 250, .lvl = 70, .species = SPECIES_DRAGONITE, .heldItem = ITEM_DRAGON_FANG, .moves = {MOVE_DRAGON_DANCE, MOVE_OUTRAGE, MOVE_EARTHQUAKE, MOVE_FIRE_PUNCH} },
};

// BAOBA: Miltank, Xatu, Octillery, Houndoom, Heracross, Tyranitar (ace, last). The Johto Safari catches.
static const struct TrainerMonItemCustomMoves sParty_WardenBaoba[] = {
    { .iv = 250, .lvl = 65, .species = SPECIES_MILTANK, .heldItem = ITEM_LEFTOVERS, .moves = {MOVE_BODY_SLAM, MOVE_MILK_DRINK, MOVE_HEAL_BELL, MOVE_EARTHQUAKE} },
    { .iv = 250, .lvl = 66, .species = SPECIES_XATU, .heldItem = ITEM_TWISTED_SPOON, .moves = {MOVE_PSYCHIC, MOVE_AERIAL_ACE, MOVE_FUTURE_SIGHT, MOVE_CALM_MIND} },
    { .iv = 250, .lvl = 66, .species = SPECIES_OCTILLERY, .heldItem = ITEM_MYSTIC_WATER, .moves = {MOVE_SURF, MOVE_ICE_BEAM, MOVE_FLAMETHROWER, MOVE_PSYBEAM} },
    { .iv = 250, .lvl = 67, .species = SPECIES_HOUNDOOM, .heldItem = ITEM_CHARCOAL, .moves = {MOVE_FIRE_BLAST, MOVE_CRUNCH, MOVE_SHADOW_BALL, MOVE_WILL_O_WISP} },
    { .iv = 250, .lvl = 68, .species = SPECIES_HERACROSS, .heldItem = ITEM_BLACK_BELT, .moves = {MOVE_MEGAHORN, MOVE_BRICK_BREAK, MOVE_EARTHQUAKE, MOVE_ROCK_SLIDE} },
    { .iv = 250, .lvl = 70, .species = SPECIES_TYRANITAR, .heldItem = ITEM_LEFTOVERS, .moves = {MOVE_CRUNCH, MOVE_EARTHQUAKE, MOVE_ROCK_SLIDE, MOVE_FIRE_BLAST} },
};
