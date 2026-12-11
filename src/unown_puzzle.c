// Ruins of Alph slide puzzle (modeled on Pokemon Crystal's Unown puzzle).
// 6x6 board: the 4x4 centre is the picture, the 20 border cells hold the 16 loose pieces at the start.
// A picks a piece up / puts it down on an empty cell, B quits.  Solved when all 16 sit in the centre in order.
// Special DoUnownPuzzle: VAR_0x8004 = puzzle (0 Kabuto, 1 Omanyte, 2 Aerodactyl, 3 Ho-Oh); VAR_RESULT = TRUE if solved.
#include "global.h"
#include "gflib.h"
#include "event_data.h"
#include "field_specials.h"
#include "menu.h"
#include "new_menu_helpers.h"
#include "overworld.h"
#include "quest_log.h"
#include "random.h"
#include "script.h"
#include "scanline_effect.h"
#include "task.h"
#include "constants/songs.h"

#define PUZ_COUNT       4
#define CELLS           36
#define PIECES          16
#define PAL_TEXT        15
#define TAG_CURSOR      0x5A11
#define BOARD_X         8   // pixel origin of the board
#define BOARD_Y         8
#define CELL_PX         24

enum { BG_TEXT, BG_BOARD };
enum { WIN_TEXT, WIN_COUNT };
enum { ST_FADE_IN, ST_PLAY, ST_SOLVED_WAIT, ST_FADE_OUT, ST_EXIT };

struct UnownPuzzle
{
    u16 tilemap[0x400];
    u8 board[CELLS];   // 0 = empty, 1..16 = piece number (piece p belongs at picture cell p-1)
    u8 cursor;
    u8 held;
    u8 state;
    u8 puzzle;
    u8 spriteId;
    u8 solved;
    u16 timer;
};

static EWRAM_DATA struct UnownPuzzle *sPuz = NULL;
static EWRAM_DATA u8 sCursorTiles[512] = {0};

static const u8 sFrameGfx[] = INCBIN_U8("graphics/unown_puzzle/frame.4bpp");
static const u16 sPuzPal[] = INCBIN_U16("graphics/unown_puzzle/palette.gbapal");
static const u8 sKabutoGfx[] = INCBIN_U8("graphics/unown_puzzle/kabuto.4bpp");
static const u8 sOmanyteGfx[] = INCBIN_U8("graphics/unown_puzzle/omanyte.4bpp");
static const u8 sAerodactylGfx[] = INCBIN_U8("graphics/unown_puzzle/aerodactyl.4bpp");
static const u8 sHoOhGfx[] = INCBIN_U8("graphics/unown_puzzle/hooh.4bpp");
static const u8 *const sPicGfx[PUZ_COUNT] = { sKabutoGfx, sOmanyteGfx, sAerodactylGfx, sHoOhGfx };
static const u16 sTextPal[16] = { RGB(6, 4, 3), RGB(6, 4, 3), RGB(31, 30, 24), RGB(10, 6, 3) };
static const u8 sTextColors[3] = { 0, 2, 3 };

static const u8 sText_Help[] = _("A: Pick up\n   or place\n\nB: Quit");
static const u8 sText_Solved[] = _("It's done!\n\nPress A.");

static const struct BgTemplate sBgTemplates[] = {
    { .bg = BG_TEXT, .charBaseIndex = 0, .mapBaseIndex = 31, .screenSize = 0, .paletteMode = 0, .priority = 0, .baseTile = 1 },
    { .bg = BG_BOARD, .charBaseIndex = 1, .mapBaseIndex = 29, .screenSize = 0, .paletteMode = 0, .priority = 1, .baseTile = 0 },
};

static const struct WindowTemplate sWindowTemplates[WIN_COUNT + 1] = {
    [WIN_TEXT] = { .bg = BG_TEXT, .tilemapLeft = 20, .tilemapTop = 2, .width = 9, .height = 10, .paletteNum = PAL_TEXT, .baseBlock = 0x000 },
    [WIN_COUNT] = DUMMY_WIN_TEMPLATE
};

static const union AnimCmd sAnim_Cursor[] = { ANIMCMD_FRAME(0, 8), ANIMCMD_END };
static const union AnimCmd *const sAnims_Cursor[] = { sAnim_Cursor };
static const struct OamData sOam_Cursor = { .shape = ST_OAM_SQUARE, .size = 2, .priority = 0 };
static const struct SpriteSheet sCursorSheet = { sCursorTiles, sizeof(sCursorTiles), TAG_CURSOR };
static const struct SpriteTemplate sCursorTemplate = {
    .tileTag = TAG_CURSOR, .paletteTag = TAG_NONE, .oam = &sOam_Cursor, .anims = sAnims_Cursor,
    .images = NULL, .affineAnims = gDummySpriteAffineAnimTable, .callback = SpriteCallbackDummy,
};

static void CB2_UnownPuzzleInit(void);
static void CB2_UnownPuzzle(void);

static void VBlankCB_UnownPuzzle(void)
{
    LoadOam();
    ProcessSpriteCopyRequests();
    TransferPlttBuffer();
}

static u8 PicPixel(const u8 *pic, u32 x, u32 y)
{
    u32 tile = (y >> 3) * 12 + (x >> 3);
    u8 b = pic[tile * 32 + (y & 7) * 4 + ((x & 7) >> 1)];
    return (x & 1) ? (b >> 4) : (b & 0xF);
}

static bool8 IsCenterCell(u8 cell)
{
    u8 c = cell % 6, r = cell / 6;
    return c >= 1 && c <= 4 && r >= 1 && r <= 4;
}

static void DrawCell(u8 cell)
{
    u8 c = cell % 6, r = cell / 6, i, j;
    u8 piece = sPuz->board[cell];
    u8 x0 = 1 + 3 * c, y0 = 1 + 3 * r;

    for (j = 0; j < 3; j++)
    {
        for (i = 0; i < 3; i++)
        {
            u16 t;
            if (piece != 0)
                t = 4 + ((((piece - 1) >> 2) * 3 + j) * 12) + (((piece - 1) & 3) * 3 + i);
            else
                t = IsCenterCell(cell) ? 3 : 2;
            sPuz->tilemap[(y0 + j) * 32 + x0 + i] = t;
        }
    }
}

static void RedrawBoard(void)
{
    u8 cell;
    for (cell = 0; cell < CELLS; cell++)
        DrawCell(cell);
    CopyBgTilemapBufferToVram(BG_BOARD);
}

// Draw the 24x24 cursor frame (and the held piece inside it) into the 32x32 sprite tile buffer.
static void BuildCursorTiles(void)
{
    u8 pix[32][32];
    u32 x, y, i, t;
    const u8 *pic = sPicGfx[sPuz->puzzle];

    CpuFill32(0, pix, sizeof(pix));
    if (sPuz->held != 0)
    {
        u32 px = ((sPuz->held - 1) & 3) * 24, py = ((sPuz->held - 1) >> 2) * 24;
        for (y = 0; y < 24; y++)
            for (x = 0; x < 24; x++)
                pix[y][x] = PicPixel(pic, px + x, py + y);
    }
    for (i = 0; i < 24; i++)
    {
        for (t = 0; t < 2; t++)
        {
            u8 col = sPuz->held ? 9 : 8;
            pix[t][i] = col; pix[23 - t][i] = col; pix[i][t] = col; pix[i][23 - t] = col;
        }
        pix[2][i] = 3; pix[21][i] = 3; pix[i][2] = 3; pix[i][21] = 3;
    }
    for (t = 0; t < 16; t++)
    {
        u32 tx = t & 3, ty = t >> 2;
        for (y = 0; y < 8; y++)
            for (x = 0; x < 8; x += 2)
                sCursorTiles[t * 32 + y * 4 + (x >> 1)] = pix[ty * 8 + y][tx * 8 + x] | (pix[ty * 8 + y][tx * 8 + x + 1] << 4);
    }
    RequestSpriteCopy(sCursorTiles, (u8 *)OBJ_VRAM0 + GetSpriteTileStartByTag(TAG_CURSOR) * TILE_SIZE_4BPP, sizeof(sCursorTiles));
}

static void PlaceCursorSprite(void)
{
    struct Sprite *s = &gSprites[sPuz->spriteId];
    s->x = BOARD_X + CELL_PX * (sPuz->cursor % 6) + 16;
    s->y = BOARD_Y + CELL_PX * (sPuz->cursor / 6) + 16;
}

static bool8 IsSolvedBoard(void)
{
    u8 r, c;
    for (r = 0; r < 6; r++)
    {
        for (c = 0; c < 6; c++)
        {
            u8 want = 0;
            if (c >= 1 && c <= 4 && r >= 1 && r <= 4)
                want = (r - 1) * 4 + (c - 1) + 1;
            if (sPuz->board[r * 6 + c] != want)
                return FALSE;
        }
    }
    return TRUE;
}

static void ShuffleBoard(void)
{
    u8 ring[20];
    u8 n = 0, cell, i, j, tmp;

    for (cell = 0; cell < CELLS; cell++)
    {
        sPuz->board[cell] = 0;
        if (!IsCenterCell(cell))
            ring[n++] = cell;
    }
    for (i = n - 1; i > 0; i--)
    {
        j = Random() % (i + 1);
        tmp = ring[i]; ring[i] = ring[j]; ring[j] = tmp;
    }
    for (i = 0; i < PIECES; i++)
        sPuz->board[ring[i]] = i + 1;
}

static void PrintPanel(const u8 *str)
{
    FillWindowPixelBuffer(WIN_TEXT, PIXEL_FILL(0));
    AddTextPrinterParameterized3(WIN_TEXT, FONT_NORMAL, 0, 2, sTextColors, 0, str);
    PutWindowTilemap(WIN_TEXT);
    CopyWindowToVram(WIN_TEXT, COPYWIN_FULL);
}

void DoUnownPuzzle(void);
void DoUnownPuzzle(void)
{
    QuestLog_CutRecording();
    LockPlayerFieldControls();
    sPuz = AllocZeroed(sizeof(*sPuz));
    sPuz->puzzle = gSpecialVar_0x8004 % PUZ_COUNT;
    gSpecialVar_Result = FALSE;
    gMain.state = 0;
    SetMainCallback2(CB2_UnownPuzzleInit);
}

static void CB2_UnownPuzzleInit(void)
{
    switch (gMain.state)
    {
    case 0:
        SetVBlankCallback(NULL);
        ResetSpriteData();
        ResetPaletteFade();
        FreeAllSpritePalettes();
        ResetTasks();
        ScanlineEffect_Stop();
        DmaClearLarge16(3, (void *)VRAM, VRAM_SIZE, 0x1000);
        DmaClear32(3, (void *)OAM, OAM_SIZE);
        DmaClear16(3, (void *)PLTT, PLTT_SIZE);
        SetGpuReg(REG_OFFSET_DISPCNT, 0);
        ResetBgsAndClearDma3BusyFlags(0);
        InitBgsFromTemplates(0, sBgTemplates, ARRAY_COUNT(sBgTemplates));
        ChangeBgX(0, 0, BG_COORD_SET); ChangeBgY(0, 0, BG_COORD_SET);
        ChangeBgX(1, 0, BG_COORD_SET); ChangeBgY(1, 0, BG_COORD_SET);
        InitWindows(sWindowTemplates);
        DeactivateAllTextPrinters();
        SetGpuReg(REG_OFFSET_DISPCNT, DISPCNT_OBJ_1D_MAP | DISPCNT_OBJ_ON);
        gMain.state++;
        break;
    case 1:
    {
        u32 i;
        SetBgTilemapBuffer(BG_BOARD, sPuz->tilemap);
        CpuCopy16(sFrameGfx, (u8 *)BG_VRAM + 0x4000, sizeof(sFrameGfx));
        CpuCopy16(sPicGfx[sPuz->puzzle], (u8 *)BG_VRAM + 0x4000 + 4 * TILE_SIZE_4BPP, 144 * TILE_SIZE_4BPP);
        LoadPalette(sPuzPal, BG_PLTT_ID(0), PLTT_SIZE_4BPP);
        LoadPalette(sPuzPal, OBJ_PLTT_ID(0), PLTT_SIZE_4BPP);
        LoadPalette(sTextPal, BG_PLTT_ID(PAL_TEXT), PLTT_SIZE_4BPP);
        for (i = 0; i < 0x400; i++)
            sPuz->tilemap[i] = 1;
        FillBgTilemapBufferRect_Palette0(BG_TEXT, 0, 0, 0, 30, 20);
        ShuffleBoard();
        RedrawBoard();
        ShowBg(BG_TEXT);
        ShowBg(BG_BOARD);
        gMain.state++;
        break;
    }
    case 2:
        LoadSpriteSheet(&sCursorSheet);
        sPuz->spriteId = CreateSprite(&sCursorTemplate, 0, 0, 0);
        sPuz->cursor = 7;
        sPuz->held = 0;
        BuildCursorTiles();
        PlaceCursorSprite();
        PrintPanel(sText_Help);
        gMain.state++;
        break;
    case 3:
        BeginNormalPaletteFade(PALETTES_ALL, 0, 16, 0, RGB_BLACK);
        SetVBlankCallback(VBlankCB_UnownPuzzle);
        sPuz->state = ST_FADE_IN;
        SetMainCallback2(CB2_UnownPuzzle);
        break;
    }
}

static void MoveCursor(s8 dx, s8 dy)
{
    s8 c = sPuz->cursor % 6 + dx, r = sPuz->cursor / 6 + dy;
    if (c < 0 || c > 5 || r < 0 || r > 5)
        return;
    sPuz->cursor = r * 6 + c;
    PlaceCursorSprite();
    PlaySE(sPuz->held ? SE_CLICK : SE_SELECT);
}

static void HandlePlayInput(void)
{
    struct Sprite *s = &gSprites[sPuz->spriteId];

    if (JOY_NEW(B_BUTTON))
    {
        PlaySE(SE_SELECT);
        BeginNormalPaletteFade(PALETTES_ALL, 0, 0, 16, RGB_BLACK);
        sPuz->state = ST_FADE_OUT;
        return;
    }
    if (JOY_REPT(DPAD_UP)) MoveCursor(0, -1);
    else if (JOY_REPT(DPAD_DOWN)) MoveCursor(0, 1);
    else if (JOY_REPT(DPAD_LEFT)) MoveCursor(-1, 0);
    else if (JOY_REPT(DPAD_RIGHT)) MoveCursor(1, 0);

    if (JOY_NEW(A_BUTTON))
    {
        u8 *cell = &sPuz->board[sPuz->cursor];
        if (sPuz->held == 0)
        {
            if (*cell == 0)
            {
                PlaySE(SE_FAILURE);
            }
            else
            {
                PlaySE(SE_PIN);
                sPuz->held = *cell;
                *cell = 0;
                DrawCell(sPuz->cursor);
                CopyBgTilemapBufferToVram(BG_BOARD);
                BuildCursorTiles();
            }
        }
        else if (*cell != 0)
        {
            PlaySE(SE_FAILURE);
        }
        else
        {
            PlaySE(SE_SWITCH);
            *cell = sPuz->held;
            sPuz->held = 0;
            DrawCell(sPuz->cursor);
            CopyBgTilemapBufferToVram(BG_BOARD);
            BuildCursorTiles();
            if (IsSolvedBoard())
            {
                sPuz->solved = TRUE;
                s->invisible = TRUE;
                PlaySE(SE_SUCCESS);
                PrintPanel(sText_Solved);
                sPuz->timer = 0;
                sPuz->state = ST_SOLVED_WAIT;
                return;
            }
        }
    }
    // blink the cursor while it holds nothing
    if (sPuz->held)
    {
        s->invisible = FALSE;
    }
    else
    {
        sPuz->timer++;
        s->invisible = (sPuz->timer & 0x20) ? TRUE : FALSE;
    }
}

static void CB2_UnownPuzzle(void)
{
    switch (sPuz->state)
    {
    case ST_FADE_IN:
        if (!gPaletteFade.active)
            sPuz->state = ST_PLAY;
        break;
    case ST_PLAY:
        HandlePlayInput();
        break;
    case ST_SOLVED_WAIT:
        if (++sPuz->timer > 60 && JOY_NEW(A_BUTTON | B_BUTTON))
        {
            BeginNormalPaletteFade(PALETTES_ALL, 0, 0, 16, RGB_BLACK);
            sPuz->state = ST_FADE_OUT;
        }
        break;
    case ST_FADE_OUT:
        if (!gPaletteFade.active)
        {
            gSpecialVar_Result = sPuz->solved;
            FreeAllWindowBuffers();
            FREE_AND_SET_NULL(sPuz);
            ResetSpriteData();
            FreeAllSpritePalettes();
            SetMainCallback2(CB2_ReturnToFieldContinueScript);
            return;
        }
        break;
    }
    RunTasks();
    AnimateSprites();
    BuildOamBuffer();
    UpdatePaletteFade();
}
