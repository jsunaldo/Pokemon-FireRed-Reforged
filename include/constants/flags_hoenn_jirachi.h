// v3 Hoenn Jirachi side quest, "Wish Maker" (branch v3-jirachi). FLAG_EXT_GENERAL(1824..1855) and VAR_EXT(200..203) only.
// Quest stage, VAR_JIRACHI_STAGE:
//   0 = not started (Cozmo has nothing yet; he shows up in his Fallarbor house after FLAG_HOENN_LEAGUE_CLEARED)
//   1 = Cozmo told the player about the comet and BUTLER's magic show (next: the Verdanturf stagehand)
//   2 = the stagehand said the show moved on to Lavaridge Town
//   3 = BUTLER beaten at his Lavaridge show, the cocoon hatched and JIRACHI waits at the Route 114 nook by Meteor Falls
//   4 = JIRACHI beaten or caught (quest over, nothing left on the map)
// The HIDE flags are recomputed from the stage by each map's OnTransition (set = hidden), so a fresh save starts hidden-correct.
#define FLAG_JIRACHI_HIDE_COZMO       FLAG_EXT_GENERAL(1824) // Prof. Cozmo in his Fallarbor house
#define FLAG_JIRACHI_HIDE_STAGEHAND   FLAG_EXT_GENERAL(1825) // Verdanturf Town stagehand
#define FLAG_JIRACHI_HIDE_BUTLER      FLAG_EXT_GENERAL(1826) // BUTLER, Lavaridge Town show
#define FLAG_JIRACHI_HIDE_FAN         FLAG_EXT_GENERAL(1827) // Lavaridge Town show fan
#define FLAG_JIRACHI_HIDE_JIRACHI     FLAG_EXT_GENERAL(1828) // JIRACHI, Route 114 nook
#define VAR_JIRACHI_STAGE             VAR_EXT(200)
