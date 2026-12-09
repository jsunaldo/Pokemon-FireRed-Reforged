#include "global.h"
#include "event_data.h"
#include "pokemon.h"
#include "pokemon_storage_system.h"
#include "constants/species.h"
#include "constants/vars.h"
#include "constants/flags.h"

// v3 Tanoby Chambers upgrade: which of the 28 Unown forms the player has obtained.
// A 28-bit field in two saved ext vars (bit n = letter n, the GET_UNOWN_LETTER index).
#define NUM_TANOBY_CHAMBERS 7

extern u32 GetTanobyChamberLetterMask(u8 chamber); // wild_encounter.c (derived from sUnownLetterSlots)

static void RecordLetter(u8 letter)
{
    if (letter < 16)
        VarSet(VAR_TANOBY_LETTERS_LO, VarGet(VAR_TANOBY_LETTERS_LO) | (1 << letter));
    else if (letter < NUM_UNOWN_FORMS)
        VarSet(VAR_TANOBY_LETTERS_HI, VarGet(VAR_TANOBY_LETTERS_HI) | (1 << (letter - 16)));
}

static u32 GetLetterField(void)
{
    return (u32)VarGet(VAR_TANOBY_LETTERS_LO) | ((u32)(VarGet(VAR_TANOBY_LETTERS_HI) & 0xFFF) << 16);
}

// Called from GiveMonToPlayer: every caught / gifted Unown counts.
void Tanoby_RecordUnownByPersonality(u32 personality)
{
    RecordLetter(GET_UNOWN_LETTER(personality));
}

static void ScanBoxMon(struct BoxPokemon *box)
{
    if (GetBoxMonData(box, MON_DATA_SPECIES, NULL) == SPECIES_UNOWN && !GetBoxMonData(box, MON_DATA_IS_EGG, NULL))
        RecordLetter(GET_UNOWN_LETTER(GetBoxMonData(box, MON_DATA_PERSONALITY, NULL)));
}

// special: OR in the forms of every Unown in the party and in all PC boxes (old saves, trades, hatched Unown).
void Tanoby_UpdateLetters(void)
{
    u8 i, box, pos;

    for (i = 0; i < PARTY_SIZE; i++)
        ScanBoxMon(&gPlayerParty[i].box);
    for (box = 0; box < TOTAL_BOXES_COUNT; box++)
        for (pos = 0; pos < IN_BOX_COUNT; pos++)
            ScanBoxMon(GetBoxedMonPtr(box, pos));
}

// specialvar: number of the 28 forms obtained so far.
u16 Tanoby_CountLetters(void)
{
    u32 field = GetLetterField();
    u16 n = 0;
    u8 i;

    for (i = 0; i < NUM_UNOWN_FORMS; i++)
        if (field & (1u << i))
            n++;
    return n;
}

// specialvar: TRUE if every letter of chamber gSpecialVar_0x8004 (0 = Monean .. 6 = Viapois) has been obtained.
u16 Tanoby_ChamberComplete(void)
{
    u32 mask;

    if (gSpecialVar_0x8004 >= NUM_TANOBY_CHAMBERS)
        return FALSE;
    mask = GetTanobyChamberLetterMask(gSpecialVar_0x8004);
    return (GetLetterField() & mask) == mask;
}
