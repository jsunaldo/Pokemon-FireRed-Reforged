// np1 nostalgia pack A (branch np1). FLAG_EXT_GENERAL(640..831) and VAR_EXT(246..247) only.
// HIDE flags (set = hidden) are recomputed by each map's OnTransition, so a fresh save and an old save both start correct.
#define FLAG_NP1_R101_DONE            FLAG_EXT_GENERAL(640) // Birch and the Zigzagoon (Route 101) has been played once
#define FLAG_NP1_HIDE_R101_BIRCH      FLAG_EXT_GENERAL(641) // Birch on Route 101 (shown only while the scene is pending)
// FLAG_EXT_GENERAL(642): retired (was Birch's bag on Route 101, removed in the own-party redesign); left unused
#define FLAG_NP1_HIDE_R101_ZIGZAGOON  FLAG_EXT_GENERAL(643) // the Zigzagoon on Route 101
#define FLAG_NP1_HIDE_MATT            FLAG_EXT_GENERAL(644) // Matt, Slateport Harbor (shown after the Hoenn League)
#define FLAG_NP1_HIDE_TABITHA         FLAG_EXT_GENERAL(645) // Tabitha, Lavaridge hot springs (shown after the Hoenn League)
#define FLAG_NP1_HIDE_COURTNEY        FLAG_EXT_GENERAL(646) // Courtney, Meteor Falls (shown after the Hoenn League)
#define FLAG_NP1_STARTER_OWED         FLAG_EXT_GENERAL(647) // Birch owes the player a starter (set when the lab scene starts, cleared on receipt; Birch re-offers while set)
#define VAR_NP1_ROUTE101_STATE        VAR_EXT(246)          // 0 idle, 1 scene pending (set by OnTransition), 2 scene running (blocks the exits), 4 won: lab thank-you scene
#define VAR_NP1_OLDMAN_TALE           VAR_EXT(247)          // Mauville storyteller: index of the next tale (rotates)
