#include "global.h"
#include "berry_pouch.h"
#include "field_fadetransition.h"
#include "item.h"
#include "item_menu.h"
#include "overworld.h"
#include "script.h"
#include "task.h"
#include "constants/items.h"
#include "event_data.h"
#include "load_save.h"
#include "menu.h"
#include "palette.h"
#include "quest_log.h"
#include "script_menu.h"
#include "string_util.h"
#include "strings.h"
#include "text.h"
#include "text_window.h"

#define MAX_BERRY_POWDER 99999

static EWRAM_DATA u8 sBerryPowderVendorWindowId = 0;

u32 DecryptBerryPowder(u32 *powder)
{
    return *powder ^ gSaveBlock2Ptr->encryptionKey;
}

void SetBerryPowder(u32 *powder, u32 amount)
{
    *powder = amount ^ gSaveBlock2Ptr->encryptionKey;
}

void ApplyNewEncryptionKeyToBerryPowder(u32 encryptionKey)
{
    ApplyNewEncryptionKeyToWord(&gSaveBlock2Ptr->berryCrush.berryPowderAmount, encryptionKey);
}

static bool8 HasEnoughBerryPowder(u32 cost)
{
    if (DecryptBerryPowder(&gSaveBlock2Ptr->berryCrush.berryPowderAmount) < cost)
        return FALSE;
    else
        return TRUE;
}

bool8 Script_HasEnoughBerryPowder(void)
{
    if (DecryptBerryPowder(&gSaveBlock2Ptr->berryCrush.berryPowderAmount) < gSpecialVar_0x8004)
        return FALSE;
    else
        return TRUE;
}

bool8 GiveBerryPowder(u32 amountToAdd)
{
    u32 *powder = &gSaveBlock2Ptr->berryCrush.berryPowderAmount;
    u32 amount = DecryptBerryPowder(powder) + amountToAdd;
    if (amount > MAX_BERRY_POWDER)
    {
        SetBerryPowder(powder, MAX_BERRY_POWDER);
        return FALSE;
    }
    else
    {
        SetBerryPowder(powder, amount);
        return TRUE;
    }
}

static bool8 TakeBerryPowder(u32 cost)
{
    u32 *powder = &gSaveBlock2Ptr->berryCrush.berryPowderAmount;
    if (!HasEnoughBerryPowder(cost))
        return FALSE;
    else
    {
        u32 amount = DecryptBerryPowder(powder);
        SetBerryPowder(powder, amount - cost);
        return TRUE;
    }
}

bool8 Script_TakeBerryPowder(void)
{
    u32 *powder = &gSaveBlock2Ptr->berryCrush.berryPowderAmount;
    if (!HasEnoughBerryPowder(gSpecialVar_0x8004))
        return FALSE;
    else
    {
        u32 amount = DecryptBerryPowder(powder);
        SetBerryPowder(powder, amount - gSpecialVar_0x8004);
        return TRUE;
    }
}

u32 GetBerryPowder(void)
{
    return DecryptBerryPowder(&gSaveBlock2Ptr->berryCrush.berryPowderAmount);
}

static void PrintBerryPowderAmount(u8 windowId, u32 amount, u8 x, u8 y, u8 speed)
{
    ConvertIntToDecimalStringN(gStringVar1, amount, STR_CONV_MODE_RIGHT_ALIGN, 5);
    AddTextPrinterParameterized(windowId, FONT_SMALL, gStringVar1, x, y, speed, NULL);
}

static void DrawPlayerPowderAmount(u8 windowId, u16 baseBlock, u8 palette, u32 amount)
{
    DrawStdFrameWithCustomTileAndPalette(windowId, FALSE, baseBlock, palette);
    AddTextPrinterParameterized(windowId, FONT_SMALL, gOtherText_Powder, 0, 0, -1, NULL);
    PrintBerryPowderAmount(windowId, amount, 39, 12, 0);
}

void PrintPlayerBerryPowderAmount(void)
{
    PrintBerryPowderAmount(sBerryPowderVendorWindowId, GetBerryPowder(), 39, 12, 0);
}

void DisplayBerryPowderVendorMenu(void)
{
    struct WindowTemplate template;

    if (QL_AvoidDisplay(QL_DestroyAbortedDisplay) == TRUE)
        return;

    template = SetWindowTemplateFields(0, 1, 1, 8, 3, 15, 32);
    sBerryPowderVendorWindowId = AddWindow(&template);
    FillWindowPixelBuffer(sBerryPowderVendorWindowId, 0);
    PutWindowTilemap(sBerryPowderVendorWindowId);
    LoadStdWindowGfx(sBerryPowderVendorWindowId, 0x21D, BG_PLTT_ID(13));
    DrawPlayerPowderAmount(sBerryPowderVendorWindowId, 0x21D, 13, GetBerryPowder());
}

void RemoveBerryPowderVendorMenu(void)
{
    ClearWindowTilemap(sBerryPowderVendorWindowId);
    ClearStdWindowAndFrameToTransparent(sBerryPowderVendorWindowId, 1);
    RemoveWindow(sBerryPowderVendorWindowId);
}

// ---- Solo BERRY POWDER man (Cerulean City): he crushes berries for you ----

// Powder yielded by one berry. Tiers keep a 1000-powder vitamin at about 5 common berries.
static u16 GetCrushPowderPerBerry(u16 itemId)
{
    switch (itemId)
    {
    case ITEM_SITRUS_BERRY:
    case ITEM_LUM_BERRY:
        return 400;
    case ITEM_FIGY_BERRY:
    case ITEM_WIKI_BERRY:
    case ITEM_MAGO_BERRY:
    case ITEM_AGUAV_BERRY:
    case ITEM_IAPAPA_BERRY:
    case ITEM_RAZZ_BERRY:
    case ITEM_BLUK_BERRY:
    case ITEM_NANAB_BERRY:
    case ITEM_WEPEAR_BERRY:
    case ITEM_PINAP_BERRY:
    case ITEM_POMEG_BERRY:
    case ITEM_KELPSY_BERRY:
    case ITEM_QUALOT_BERRY:
    case ITEM_HONDEW_BERRY:
    case ITEM_GREPA_BERRY:
    case ITEM_TAMATO_BERRY:
    case ITEM_CORNN_BERRY:
    case ITEM_MAGOST_BERRY:
    case ITEM_RABUTA_BERRY:
    case ITEM_NOMEL_BERRY:
    case ITEM_SPELON_BERRY:
    case ITEM_PAMTRE_BERRY:
    case ITEM_WATMEL_BERRY:
    case ITEM_DURIN_BERRY:
    case ITEM_BELUE_BERRY:
        return 250;
    case ITEM_LIECHI_BERRY:
    case ITEM_GANLON_BERRY:
    case ITEM_SALAC_BERRY:
    case ITEM_PETAYA_BERRY:
    case ITEM_APICOT_BERRY:
    case ITEM_LANSAT_BERRY:
    case ITEM_STARF_BERRY:
    case ITEM_ENIGMA_BERRY:
        return 500;
    default:
        return 200; // Cheri..Persim, Leppa, Oran, and anything else
    }
}

static void Task_ChooseBerryToCrush(u8 taskId)
{
    if (!gPaletteFade.active)
    {
        gPaletteFade.bufferTransferDisabled = TRUE;
        gBerryPouchSoloCrush = TRUE;
        gFieldCallback = FieldCB_ContinueScriptHandleMusic;
        InitBerryPouch(BERRYPOUCH_FROMBERRYCRUSH, CB2_ReturnToField, FALSE);
        DestroyTask(taskId);
    }
}

// Opens the berry pouch to pick a berry. Afterwards gSpecialVar_ItemId = berry (0 = cancelled)
// and gSpecialVar_0x8005 = quantity chosen. Script must `waitstate` after this.
void ChooseBerryToCrush(void)
{
    LockPlayerFieldControls();
    CreateTask(Task_ChooseBerryToCrush, 10);
    BeginNormalPaletteFade(PALETTES_ALL, 0, 0, 0x10, RGB_BLACK);
}

// VAR_RESULT = berry picked (0 if cancelled)
u16 GetCrushBerryChoice(void)
{
    gBerryPouchSoloCrush = FALSE;
    return gSpecialVar_ItemId;
}

// Crushes gSpecialVar_ItemId x gSpecialVar_0x8005. Returns the number actually crushed
// (0 = jar is full, nothing taken). Buffers: STR_VAR_1 berry name, STR_VAR_2 count,
// STR_VAR_3 powder gained. VAR_0x8006 = 1 if fewer than asked were crushed (jar nearly full).
u16 CrushBerriesForPowder(void)
{
    u16 item = gSpecialVar_ItemId;
    u32 per = GetCrushPowderPerBerry(item);
    u32 want = gSpecialVar_0x8005;
    u32 have = BagGetQuantityByItemId(item);
    u32 room = MAX_BERRY_POWDER - GetBerryPowder();
    u32 n = want;

    gSpecialVar_0x8006 = 0;
    if (n > have)
        n = have;
    if (n * per > room)
        n = room / per;
    if (n < want && n != 0)
        gSpecialVar_0x8006 = 1;
    if (n == 0)
        return 0;
    if (!RemoveBagItem(item, n))
        return 0;
    GiveBerryPowder(n * per);
    CopyItemName(item, gStringVar1);
    ConvertIntToDecimalStringN(gStringVar2, n, STR_CONV_MODE_LEFT_ALIGN, 4);
    ConvertIntToDecimalStringN(gStringVar3, n * per, STR_CONV_MODE_LEFT_ALIGN, 6);
    return n;
}

// STR_VAR_1 = current jar total
void BufferJarPowder(void)
{
    ConvertIntToDecimalStringN(gStringVar1, GetBerryPowder(), STR_CONV_MODE_LEFT_ALIGN, 5);
}
