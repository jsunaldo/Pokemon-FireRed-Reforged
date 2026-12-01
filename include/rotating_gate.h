#ifndef GUARD_ROTATING_GATE_H
#define GUARD_ROTATING_GATE_H

// v3.0 Hoenn: Fortree Gym rotating gates (ported from Emerald Legacy)
void RotatingGatePuzzleCameraUpdate(s16 deltaX, s16 deltaY);
void RotatingGate_InitPuzzle(void);
void RotatingGate_InitPuzzleAndGraphics(void);
bool8 CheckForRotatingGatePuzzleCollision(u8 direction, s16 x, s16 y);

#endif // GUARD_ROTATING_GATE_H
