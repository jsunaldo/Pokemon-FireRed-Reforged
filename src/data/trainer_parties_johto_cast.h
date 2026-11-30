// v3 Johto cast parties. Levels are RELATIVE: E4Round2ScaleLevel() puts the top mon at GetProgressLevelCap() and keeps every
// other mon's gap below it.

// GOLD: all three Johto starter lines + 3 extra slots (Aipom, Politoed, Raichu: PROPOSAL pending the owner's OK).
// Ace (Typhlosion) last, Crystal Legacy style.
static const struct TrainerMonItemCustomMoves sParty_CastGold[] = {
    { .iv = 250, .lvl = 66, .species = SPECIES_GLIGAR, .heldItem = ITEM_SOFT_SAND, .moves = {MOVE_EARTHQUAKE, MOVE_SLASH, MOVE_AERIAL_ACE, MOVE_TOXIC} },
    { .iv = 250, .lvl = 67, .species = SPECIES_URSARING, .heldItem = ITEM_SILK_SCARF, .moves = {MOVE_RETURN, MOVE_EARTHQUAKE, MOVE_BRICK_BREAK, MOVE_REST} },
    { .iv = 250, .lvl = 67, .species = SPECIES_AMPHAROS, .heldItem = ITEM_MAGNET, .moves = {MOVE_THUNDERBOLT, MOVE_THUNDER_PUNCH, MOVE_LIGHT_SCREEN, MOVE_THUNDER_WAVE} },
    { .iv = 250, .lvl = 69, .species = SPECIES_MEGANIUM, .heldItem = ITEM_MIRACLE_SEED, .moves = {MOVE_GIGA_DRAIN, MOVE_BODY_SLAM, MOVE_SYNTHESIS, MOVE_REFLECT} },
    { .iv = 250, .lvl = 69, .species = SPECIES_FERALIGATR, .heldItem = ITEM_MYSTIC_WATER, .moves = {MOVE_SURF, MOVE_ICE_BEAM, MOVE_SLASH, MOVE_EARTHQUAKE} },
    { .iv = 250, .lvl = 70, .species = SPECIES_TYPHLOSION, .heldItem = ITEM_CHARCOAL, .moves = {MOVE_FLAMETHROWER, MOVE_THUNDER_PUNCH, MOVE_EARTHQUAKE, MOVE_QUICK_ATTACK} },
};

// SILVER: Crystal Legacy's final rival team (RIVAL2 group, team 3, the Feraligatr variant), species/items/moves as in
// data/trainers/parties.asm. All six are flat Lv 64 in CL, so all six land on the cap. Pink Bow -> Silk Scarf (no Pink Bow in FR).
static const struct TrainerMonItemCustomMoves sParty_CastSilver[] = {
    { .iv = 250, .lvl = 64, .species = SPECIES_URSARING, .heldItem = ITEM_SILK_SCARF, .moves = {MOVE_SLASH, MOVE_FAINT_ATTACK, MOVE_ROCK_SMASH, MOVE_HYPER_BEAM} },
    { .iv = 250, .lvl = 64, .species = SPECIES_CROBAT, .heldItem = ITEM_LEFTOVERS, .moves = {MOVE_TOXIC, MOVE_DOUBLE_TEAM, MOVE_CONFUSE_RAY, MOVE_WING_ATTACK} },
    { .iv = 250, .lvl = 64, .species = SPECIES_VICTREEBEL, .heldItem = ITEM_SCOPE_LENS, .moves = {MOVE_SLUDGE_BOMB, MOVE_RAZOR_LEAF, MOVE_SLEEP_POWDER, MOVE_GROWTH} },
    { .iv = 250, .lvl = 64, .species = SPECIES_HOUNDOOM, .heldItem = ITEM_CHARCOAL, .moves = {MOVE_FIRE_BLAST, MOVE_IRON_TAIL, MOVE_CRUNCH, MOVE_DOUBLE_TEAM} },
    { .iv = 250, .lvl = 64, .species = SPECIES_FERALIGATR, .heldItem = ITEM_SCOPE_LENS, .moves = {MOVE_ICE_BEAM, MOVE_SURF, MOVE_SLASH, MOVE_EARTHQUAKE} },
    { .iv = 250, .lvl = 64, .species = SPECIES_TYRANITAR, .heldItem = ITEM_QUICK_CLAW, .moves = {MOVE_CRUNCH, MOVE_EARTHQUAKE, MOVE_ROCK_SLIDE, MOVE_FIRE_BLAST} },
};

// ELM: Corsola, Sudowoodo, Togetic, Crobat, Espeon, Porygon2 (ace, last).
static const struct TrainerMonItemCustomMoves sParty_CastElm[] = {
    { .iv = 200, .lvl = 56, .species = SPECIES_CORSOLA, .heldItem = ITEM_NONE, .moves = {MOVE_SURF, MOVE_ANCIENT_POWER, MOVE_RECOVER, MOVE_ROCK_SLIDE} },
    { .iv = 200, .lvl = 57, .species = SPECIES_SUDOWOODO, .heldItem = ITEM_NONE, .moves = {MOVE_ROCK_SLIDE, MOVE_EARTHQUAKE, MOVE_LOW_KICK, MOVE_FLAIL} },
    { .iv = 200, .lvl = 57, .species = SPECIES_TOGETIC, .heldItem = ITEM_NONE, .moves = {MOVE_RETURN, MOVE_FLY, MOVE_SAFEGUARD, MOVE_ENCORE} },
    { .iv = 200, .lvl = 58, .species = SPECIES_CROBAT, .heldItem = ITEM_NONE, .moves = {MOVE_WING_ATTACK, MOVE_SLUDGE_BOMB, MOVE_CONFUSE_RAY, MOVE_TOXIC} },
    { .iv = 200, .lvl = 59, .species = SPECIES_ESPEON, .heldItem = ITEM_TWISTED_SPOON, .moves = {MOVE_PSYCHIC, MOVE_SHADOW_BALL, MOVE_MORNING_SUN, MOVE_SWIFT} },
    { .iv = 200, .lvl = 60, .species = SPECIES_PORYGON2, .heldItem = ITEM_LEFTOVERS, .moves = {MOVE_TRI_ATTACK, MOVE_THUNDERBOLT, MOVE_ICE_BEAM, MOVE_RECOVER} },
};
