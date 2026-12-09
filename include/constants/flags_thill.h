// v3 Johto Trainer Hill (branch v3-thill).  Reserved: FLAG_EXT_GENERAL 1680..1689, VAR_EXT 100..109.
#define FLAG_THILL_PRIZE_DONE      FLAG_EXT_GENERAL(1680) // the roof owner's one-time gift has been handed over in full
#define FLAG_THILL_PRIZE_RARE_CANDY FLAG_EXT_GENERAL(1681) // gift part 1 given (parts are flagged one by one so a full bag never double-pays)
#define FLAG_THILL_PRIZE_PP_MAX    FLAG_EXT_GENERAL(1682) // gift part 2 given
#define FLAG_THILL_PRIZE_SUN_STONE FLAG_EXT_GENERAL(1683) // gift part 3 given

#define VAR_THILL_STATE            VAR_EXT(100) // 0 no run, 1 run in progress (clock running)
#define VAR_THILL_START_LO         VAR_EXT(101) // play-time frame counter at the start, low 16 bits
#define VAR_THILL_START_HI         VAR_EXT(102) // ... high 16 bits
#define VAR_THILL_BEST             VAR_EXT(103) // best time in seconds (0 = none yet; capped at 5999)
#define VAR_THILL_LAST             VAR_EXT(104) // last finished run in seconds
#define VAR_THILL_FROM_ELEVATOR    VAR_EXT(105) // 1 while the reception counter's side door is opening for the elevator ride down
