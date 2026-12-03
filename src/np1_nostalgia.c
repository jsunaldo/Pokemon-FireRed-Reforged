#include "global.h"
#include "event_data.h"
#include "load_save.h"
#include "pokemon.h"
#include "random.h"

// np1 nostalgia pack A: Birch and the Zigzagoon (Route 101).
// The player's real party is Champion-strength, so the scripted fight is run with a one-mon party:
// the Lv 5 starter chosen from Birch's bag. SavePlayerParty() stashes the real party in the save
// block's playerParty copy (the same stash Battle Tower / Trainer Tower use); the battle's end
// callback (CB2_EndScriptedWildBattle) calls NP1_RestorePartyAfterStarterBattle() on EVERY exit
// (win, run, whiteout), so the real party can never stay swapped out.
static EWRAM_DATA bool8 sNp1PartySwapped = FALSE;

// special: VAR_0x8004 = species of the starter (already randomizer-mapped)
void NP1_BeginStarterBattle(void)
{
    struct Pokemon starter;

    SavePlayerParty();
    CreateMon(&starter, gSpecialVar_0x8004, 5, 32, FALSE, 0, OT_ID_PLAYER_ID, 0);
    ZeroPlayerPartyMons();
    gPlayerParty[0] = starter;
    CalculatePlayerPartyCount();
    sNp1PartySwapped = TRUE;
}

void NP1_RestorePartyAfterStarterBattle(void)
{
    if (sNp1PartySwapped)
    {
        LoadPlayerParty();
        sNp1PartySwapped = FALSE;
    }
}
