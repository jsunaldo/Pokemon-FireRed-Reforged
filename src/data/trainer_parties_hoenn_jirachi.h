// v3 Hoenn Jirachi side quest (branch v3-jirachi). Levels are RELATIVE: IsCapScaledRematchTrainer() puts the top mon at
// GetProgressLevelCap() and keeps every other mon's gap. Gen 3 era movesets and Gen 2-3 items.

// BUTLER, stage magician and ex-Team Magma: Mightyena, Camerupt, Torkoal, Crobat, Weezing, Claydol (ace, last).
static const struct TrainerMonItemCustomMoves sParty_Butler[] = {
    // His old Magma hound: Black Glasses power Crunch, Taunt shuts down stall, Shadow Ball covers Ghosts and Psychics.
    { .iv = 255, .lvl = 66, .species = SPECIES_MIGHTYENA, .heldItem = ITEM_BLACK_GLASSES, .moves = {MOVE_CRUNCH, MOVE_SHADOW_BALL, MOVE_TAUNT, MOVE_ROCK_SLIDE} },
    // The Groudon-cult pet: Charcoal powers Fire Blast, Earthquake and Rock Slide hit what resists it, Toxic wears down walls.
    { .iv = 255, .lvl = 67, .species = SPECIES_CAMERUPT, .heldItem = ITEM_CHARCOAL, .moves = {MOVE_FIRE_BLAST, MOVE_EARTHQUAKE, MOVE_ROCK_SLIDE, MOVE_TOXIC} },
    // The stage-smoke machine: Leftovers keeps it up, Yawn is the sleeping-trick, Rapid Spin clears hazards.
    { .iv = 255, .lvl = 67, .species = SPECIES_TORKOAL, .heldItem = ITEM_LEFTOVERS, .moves = {MOVE_FLAMETHROWER, MOVE_EARTHQUAKE, MOVE_YAWN, MOVE_RAPID_SPIN} },
    // The vanishing act: Confuse Ray is the illusion, Sharp Beak powers Aerial Ace, Sludge Bomb poisons Grass.
    { .iv = 255, .lvl = 68, .species = SPECIES_CROBAT, .heldItem = ITEM_SHARP_BEAK, .moves = {MOVE_AERIAL_ACE, MOVE_SLUDGE_BOMB, MOVE_CONFUSE_RAY, MOVE_SHADOW_BALL} },
    // The smoke screen and the grand finale: Will-O-Wisp cripples attackers, Explosion ends the show, Sitrus Berry buys a turn.
    { .iv = 255, .lvl = 68, .species = SPECIES_WEEZING, .heldItem = ITEM_SITRUS_BERRY, .moves = {MOVE_SLUDGE_BOMB, MOVE_THUNDERBOLT, MOVE_WILL_O_WISP, MOVE_EXPLOSION} },
    // The ace and his floating stage prop: Cosmic Power for the comet, Psychic and Ice Beam for coverage, Earthquake for Steel.
    { .iv = 255, .lvl = 70, .species = SPECIES_CLAYDOL, .heldItem = ITEM_LEFTOVERS, .moves = {MOVE_COSMIC_POWER, MOVE_PSYCHIC, MOVE_ICE_BEAM, MOVE_EARTHQUAKE} },
};
