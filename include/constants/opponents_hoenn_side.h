// v3 Hoenn side systems (branch v3-hoenn-side). Trainer ids 2100..2149 are reserved for this branch.
//   2100        REED, the Hoenn Safari Chief (warden battle after the Hoenn League; stamps the RANGER PASS for Hoenn)
//   2101..2108  Hoenn leader rematches (after the Hoenn League; EL team, ace at the level cap). Same parties as the first-fight leaders.
// Rematch-style: IsCapScaledRematchTrainer() puts the top mon at GetProgressLevelCap() and keeps every other mon's level gap.
#define TRAINER_WARDEN_REED                      2100
#define TRAINER_HREMATCH_ROXANNE                 2101
#define TRAINER_HREMATCH_BRAWLY                  2102
#define TRAINER_HREMATCH_WATTSON                 2103
#define TRAINER_HREMATCH_FLANNERY                2104
#define TRAINER_HREMATCH_NORMAN                  2105
#define TRAINER_HREMATCH_WINONA                  2106
#define TRAINER_HREMATCH_TATE_LIZA               2107
#define TRAINER_HREMATCH_WALLACE                 2108
#define TRAINER_HREMATCH_FIRST                   2101
#define TRAINER_HREMATCH_LAST                    2108
#define TRAINER_HOENN_SIDE_FIRST                 2100
#define TRAINER_HOENN_SIDE_LAST                  2149
#define TRAINER_HOENN_SIDE_COUNT_END             2150 // first id after the Hoenn side block
