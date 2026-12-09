// v3 Tanoby Chambers upgrade (branch v3-tanoby). FLAG_EXT_GENERAL(2007..2023) and VAR_EXT(234..235) only.
// Unown letters obtained: a 28-bit field, bit n = letter n (A=0 .. Z=25, !=26, ?=27, the same index as GET_UNOWN_LETTER).
//   VAR_TANOBY_LETTERS_LO = letters 0-15 (bits 0-15), VAR_TANOBY_LETTERS_HI = letters 16-27 (bits 0-11).
#define VAR_TANOBY_LETTERS_LO         VAR_EXT(234)
#define VAR_TANOBY_LETTERS_HI         VAR_EXT(235)

// Researcher outside the Monean Chamber (hidden until FLAG_SYS_UNLOCKED_TANOBY_RUINS; recomputed by the map's OnTransition).
#define FLAG_TANOBY_HIDE_RESEARCHER   FLAG_EXT_GENERAL(2007) // set = hidden
#define FLAG_TANOBY_REWARD_7          FLAG_EXT_GENERAL(2008) // MASTER BALL
#define FLAG_TANOBY_REWARD_14         FLAG_EXT_GENERAL(2009) // ABILITY CAPSULE
#define FLAG_TANOBY_REWARD_21         FLAG_EXT_GENERAL(2010) // GOLD BOTTLE CAP
#define FLAG_TANOBY_ALL_LETTERS       FLAG_EXT_GENERAL(2011) // 28 letters reported: the phantom may appear in the Viapois Chamber

// One prize per chamber wall, given once.
#define FLAG_TANOBY_PRIZE_MONEAN      FLAG_EXT_GENERAL(2012)
#define FLAG_TANOBY_PRIZE_LIPTOO      FLAG_EXT_GENERAL(2013)
#define FLAG_TANOBY_PRIZE_WEEPTH      FLAG_EXT_GENERAL(2014)
#define FLAG_TANOBY_PRIZE_DILFORD     FLAG_EXT_GENERAL(2015)
#define FLAG_TANOBY_PRIZE_SCUFIB      FLAG_EXT_GENERAL(2016)
#define FLAG_TANOBY_PRIZE_RIXY        FLAG_EXT_GENERAL(2017)
#define FLAG_TANOBY_PRIZE_VIAPOIS     FLAG_EXT_GENERAL(2018)

// Phantom Entei in the Viapois Chamber. Own flags only; never touches the Beasts / Mt. Mortar Entei story flags.
#define FLAG_TANOBY_HIDE_PHANTOM      FLAG_EXT_GENERAL(2019) // set = hidden (recomputed by the chamber's OnTransition)
#define FLAG_TANOBY_PHANTOM_DEFEATED  FLAG_EXT_GENERAL(2020) // battle won; the SACRED ASH ball appears
#define FLAG_TANOBY_HIDE_ASH          FLAG_EXT_GENERAL(2021) // set = SACRED ASH ball hidden / already picked up
#define FLAG_TANOBY_PHANTOM_BATTLE    FLAG_EXT_GENERAL(2022) // set only while the phantom battle runs: every ball throw fails (no catch)
#define FLAG_TANOBY_CHARM_GIVEN       FLAG_EXT_GENERAL(2023) // SHINY CHARM handed over after the phantom win (one-time)
