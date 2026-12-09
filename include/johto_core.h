#ifndef GUARD_JOHTO_CORE_H
#define GUARD_JOHTO_CORE_H

// v3.0 Johto core: badge-count level scaling for the 8 Johto leaders and their gym trainers.
u8 GetJohtoBadgeCount(void);
bool8 IsJohtoCoreScaledTrainer(u16 trainerNum);
u8 JohtoCoreScaleLevel(u16 trainerNum, u8 lvl);

// v3.0 route trainers: Johto route/dungeon trainers scale by Johto badges, Kanto route trainers by Kanto badges.
bool8 IsJohtoRouteScaledTrainer(u16 trainerNum);
u8 JohtoRouteScaleLevel(u16 trainerNum, u8 lvl);
u8 GetKantoBadgeCount(void);
u8 KantoRouteScaleLevel(u16 trainerNum, u8 lvl);

// v3.0 E4 round 2 + rematches (src/johto_core.c)
u8 GetHoennBadgeCount(void);
u16 HoennBadgeCountSpecial(void);
u16 JohtoBadgeCountSpecial(void);
bool8 E4Round2FourBeaten(void);
bool8 IsE4Round2Trainer(u16 trainerNum);
bool8 IsCapScaledRematchTrainer(u16 trainerNum);
u8 E4Round2ScaleLevel(u16 trainerNum, u8 lvl);
// v3.0 Johto cast (Gold, Silver, Elm): rematch-style, the ace sits at GetLevelCap() (100 when uncapped).
bool8 IsJohtoCastTrainer(u16 trainerNum);

// v3.0 Hoenn trainers (leaders, gym trainers, League, route/dungeon): see src/johto_core.c
bool8 IsHoennScaledTrainer(u16 trainerNum);
bool8 IsHoennLeagueTrainer(u16 trainerNum);
bool8 HoennLeagueFourBeaten(void);
u8 HoennScaleLevel(u16 trainerNum, u8 lvl);
void ResetHoennLeagueProgress(void);

#endif // GUARD_JOHTO_CORE_H
