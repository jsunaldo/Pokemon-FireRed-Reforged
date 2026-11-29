#ifndef GUARD_JOHTO_CORE_H
#define GUARD_JOHTO_CORE_H

// v3.0 Johto core: badge-count level scaling for the 8 Johto leaders and their gym trainers.
u8 GetJohtoBadgeCount(void);
bool8 IsJohtoCoreScaledTrainer(u16 trainerNum);
u8 JohtoCoreScaleLevel(u16 trainerNum, u8 lvl);

#endif // GUARD_JOHTO_CORE_H
