// v3 Hoenn side trainers (branch v3-hoenn-side). Levels are RELATIVE: IsCapScaledRematchTrainer() puts the top mon at
// GetProgressLevelCap() (100 once the Hoenn League is cleared) and keeps every other mon's gap. Movesets are Gen 3 era
// (learnable or TM/tutor in R/S/E/FRLG), items Gen 2-3.

// REED, Hoenn Safari Chief: Tropius, Medicham, Absol, Milotic, Flygon, Salamence (ace, last). The Hoenn Safari catches.
static const struct TrainerMonItemCustomMoves sParty_WardenReed[] = {
    // Miracle Seed boosts Solar Beam; Leech Seed + Synthesis keep the orchard's fruit-tree Pokemon standing.
    { .iv = 255, .lvl = 65, .species = SPECIES_TROPIUS, .heldItem = ITEM_MIRACLE_SEED, .moves = {MOVE_SOLAR_BEAM, MOVE_LEECH_SEED, MOVE_SYNTHESIS, MOVE_AERIAL_ACE} },
    // Black Belt boosts Pure Power Hi Jump Kick; Psychic and Ice Punch cover Fighting's walls.
    { .iv = 255, .lvl = 66, .species = SPECIES_MEDICHAM, .heldItem = ITEM_BLACK_BELT, .moves = {MOVE_HI_JUMP_KICK, MOVE_PSYCHIC, MOVE_ICE_PUNCH, MOVE_ROCK_SLIDE} },
    // Scope Lens stacks with Super Luck and Slash for constant criticals; Swords Dance turns it into a sweeper.
    { .iv = 255, .lvl = 66, .species = SPECIES_ABSOL, .heldItem = ITEM_SCOPE_LENS, .moves = {MOVE_SWORDS_DANCE, MOVE_SLASH, MOVE_FAINT_ATTACK, MOVE_EARTHQUAKE} },
    // The Safari's prize catch: Leftovers + Recover make a wall, Toxic and Ice Beam punish Dragons and Grass.
    { .iv = 255, .lvl = 67, .species = SPECIES_MILOTIC, .heldItem = ITEM_LEFTOVERS, .moves = {MOVE_SURF, MOVE_ICE_BEAM, MOVE_RECOVER, MOVE_TOXIC} },
    // Soft Sand boosts Earthquake; Dragon Claw and Rock Slide hit the Ice and Flying types REED's team fears, Fire Blast covers Steel.
    { .iv = 255, .lvl = 68, .species = SPECIES_FLYGON, .heldItem = ITEM_SOFT_SAND, .moves = {MOVE_EARTHQUAKE, MOVE_DRAGON_CLAW, MOVE_ROCK_SLIDE, MOVE_FIRE_BLAST} },
    // The ace: Dragon Fang powers Dragon Claw after a Dragon Dance; Fire Blast and Earthquake finish what resists it.
    { .iv = 255, .lvl = 70, .species = SPECIES_SALAMENCE, .heldItem = ITEM_DRAGON_FANG, .moves = {MOVE_DRAGON_DANCE, MOVE_DRAGON_CLAW, MOVE_EARTHQUAKE, MOVE_FIRE_BLAST} },
};
