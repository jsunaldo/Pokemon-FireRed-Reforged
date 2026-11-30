// v3.0 Hoenn trainers / gyms / League (branch v3-hoenn-trainers). FLAG_EXT_GENERAL(1600..1799) and VAR_EXT(184..199) only.
//   1600..1607  leader TM already given (Stone, Knuckle, Dynamo, Heat, Balance, Feather, Mind, Rain)
//   1608..1609  Hoenn League clear + the "Hall of Fame was entered" bookkeeping
//   1610..1615  League room progress (Sidney, Phoebe, Glacia, Drake, Steven defeated; entry door closed)
//   1620..1699  gym puzzle state (per gym, see gym_puzzles.py)
#define FLAG_HOENN_GOT_TM_STONE      FLAG_EXT_GENERAL(1600)
#define FLAG_HOENN_GOT_TM_KNUCKLE    FLAG_EXT_GENERAL(1601)
#define FLAG_HOENN_GOT_TM_DYNAMO     FLAG_EXT_GENERAL(1602)
#define FLAG_HOENN_GOT_TM_HEAT       FLAG_EXT_GENERAL(1603)
#define FLAG_HOENN_GOT_TM_BALANCE    FLAG_EXT_GENERAL(1604)
#define FLAG_HOENN_GOT_TM_FEATHER    FLAG_EXT_GENERAL(1605)
#define FLAG_HOENN_GOT_TM_MIND       FLAG_EXT_GENERAL(1606)
#define FLAG_HOENN_GOT_TM_RAIN       FLAG_EXT_GENERAL(1607)

#define FLAG_HOENN_LEAGUE_CLEARED    FLAG_EXT_GENERAL(1608) // beat Champion Steven (also sets FLAG_E4_TIER3_CLEARED)
#define FLAG_HLEAGUE_SIDNEY          FLAG_EXT_GENERAL(1610) // defeated in the current League run
#define FLAG_HLEAGUE_PHOEBE          FLAG_EXT_GENERAL(1611)
#define FLAG_HLEAGUE_GLACIA          FLAG_EXT_GENERAL(1612)
#define FLAG_HLEAGUE_DRAKE           FLAG_EXT_GENERAL(1613)
#define FLAG_HLEAGUE_ENTERED         FLAG_EXT_GENERAL(1615) // the guards let the player through (all 8 badges shown)
#define FLAG_HLEAGUE_STEVEN          FLAG_EXT_GENERAL(1614)

// gym puzzle state (1620+)
#define FLAG_HGYM_MAUVILLE_ALT       FLAG_EXT_GENERAL(1620) // Mauville barriers in the alternate state
#define FLAG_HGYM_SOOTOPOLIS_STAIRS1 FLAG_EXT_GENERAL(1621)
#define FLAG_HGYM_SOOTOPOLIS_STAIRS2 FLAG_EXT_GENERAL(1622)
#define FLAG_HGYM_SOOTOPOLIS_STAIRS3 FLAG_EXT_GENERAL(1623)
#define FLAG_HGYM_MOSSDEEP_SWITCH1   FLAG_EXT_GENERAL(1624)
#define FLAG_HGYM_MOSSDEEP_SWITCH2   FLAG_EXT_GENERAL(1625)
#define FLAG_HGYM_MOSSDEEP_SWITCH3   FLAG_EXT_GENERAL(1626)
#define FLAG_HGYM_MOSSDEEP_SWITCH4   FLAG_EXT_GENERAL(1627)

// vars: VAR_EXT(184..199)
#define VAR_HLEAGUE_STATE            VAR_EXT(184)  // 0 = not started, 1 = entered (door closed behind the player)
#define VAR_HGYM_STATE               VAR_EXT(185)  // puzzle scratch (Mossdeep warp switches)
