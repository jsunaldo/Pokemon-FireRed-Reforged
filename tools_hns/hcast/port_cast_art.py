#!/usr/bin/env python3
"""Port the Hoenn cast art from Emerald Legacy (real EL/Emerald art only). Run once from the worktree root (idempotent).
Front pics: Brendan (165), May (166). Overworld: Prof. Birch (209), Wally (210), Brendan (211), May (212).
Steven, Maxie and Archie reuse art that is already in the tree."""
import shutil
from pathlib import Path
from PIL import Image
ROOT = Path(__file__).resolve().parents[2]
EM = ROOT.parent / "Pokemon_Emerald_Legacy" / "graphics"

def write_pal(png, dst):
    p = Image.open(png).getpalette() or []
    p += [0] * (48 - len(p))
    dst.write_text("\n".join(["JASC-PAL", "0100", "16"] + ["%d %d %d" % tuple(p[i*3:i*3+3]) for i in range(16)]) + "\n")

def edit(path, marker, fn):
    p = ROOT / path
    t = p.read_text()
    if marker in t:
        return
    p.write_text(fn(t))

# ---------------------------------------------------------------- trainer front pics
PICS = [("RsBrendanEm", "BRENDAN_EM", "brendan_em", "brendan", 165), ("MayEm", "MAY_EM", "may_em", "may", 166)]
PICS = [("BrendanEm", "BRENDAN_EM", "brendan_em", "brendan", 165), ("MayEm", "MAY_EM", "may_em", "may", 166)]
for sym, name, base, src, num in PICS:
    shutil.copyfile(EM / ("trainers/front_pics/%s.png" % src), ROOT / ("graphics/trainers/front_pics/%s_front_pic.png" % base))
    write_pal(EM / ("trainers/front_pics/%s.png" % src), ROOT / ("graphics/trainers/palettes/%s.pal" % base))
    edit("include/constants/trainers.h", "TRAINER_PIC_" + name, lambda t: t.replace("#define TRAINER_PIC_LEADER_JUAN                       164 // Emerald Legacy art (v3 Hoenn)\n", "#define TRAINER_PIC_LEADER_JUAN                       164 // Emerald Legacy art (v3 Hoenn)\n#define TRAINER_PIC_%-40s %d // Emerald Legacy art (v3 Hoenn cast)\n" % (name, num)))
    edit("include/graphics.h", "gTrainerFrontPic_" + sym, lambda t: t.replace("extern const u32 gTrainerFrontPic_LeaderJuan[];\n", "extern const u32 gTrainerFrontPic_LeaderJuan[];\nextern const u32 gTrainerFrontPic_%s[];\n" % sym).replace("extern const u32 gTrainerPalette_LeaderJuan[];\n", "extern const u32 gTrainerPalette_LeaderJuan[];\nextern const u32 gTrainerPalette_%s[];\n" % sym))
    edit("src/data/graphics/trainers.h", "gTrainerFrontPic_" + sym, lambda t: t.rstrip("\n") + '\nconst u32 gTrainerFrontPic_%s[] = INCBIN_U32("graphics/trainers/front_pics/%s_front_pic.4bpp.lz");\nconst u32 gTrainerPalette_%s[] = INCBIN_U32("graphics/trainers/palettes/%s.gbapal.lz");\n' % (sym, base, sym, base))
    edit("src/data/trainer_graphics/front_pic_tables.h", "TRAINER_SPRITE(%s," % name,
         lambda t: t.replace("    {.size = 8, .y_offset = 1}, // TRAINER_PIC_LEADER_JUAN\n", "    {.size = 8, .y_offset = 1}, // TRAINER_PIC_LEADER_JUAN\n    {.size = 8, .y_offset = 1}, // TRAINER_PIC_%s\n" % name)
                   .replace("    TRAINER_SPRITE(LEADER_JUAN, gTrainerFrontPic_LeaderJuan, 0x800),\n", "    TRAINER_SPRITE(LEADER_JUAN, gTrainerFrontPic_LeaderJuan, 0x800),\n    TRAINER_SPRITE(%s, gTrainerFrontPic_%s, 0x800),\n" % (name, sym))
                   .replace("    TRAINER_PAL(LEADER_JUAN, gTrainerPalette_LeaderJuan),\n", "    TRAINER_PAL(LEADER_JUAN, gTrainerPalette_LeaderJuan),\n    TRAINER_PAL(%s, gTrainerPalette_%s),\n" % (name, sym)))
    edit("src/data/trainer_graphics/front_pic_anims.h", "sAnims_" + sym + "[]",
         lambda t: t.replace("const union AnimCmd *const *const gTrainerFrontAnimsPtrTable[] =", "static const union AnimCmd *const sAnims_%s[] =\n{\n    sAnim_GeneralFrame0,\n};\n\nconst union AnimCmd *const *const gTrainerFrontAnimsPtrTable[] =" % sym, 1)
                   .replace("    [TRAINER_PIC_LEADER_JUAN]                   = sAnims_LeaderJuan,\n", "    [TRAINER_PIC_LEADER_JUAN]                   = sAnims_LeaderJuan,\n    [TRAINER_PIC_%s] = sAnims_%s,\n" % (name, sym)))

# ---------------------------------------------------------------- overworld sprites (all 9-frame 16x32 sheets)
OW = [("HcastBirch", "HCAST_BIRCH", "hcast_birch", "object_events/pics/people/prof_birch.png", 209, 0x116F),
      ("HcastWally", "HCAST_WALLY", "hcast_wally", "object_events/pics/people/wally.png", 210, 0x1170),
      ("HcastBrendan", "HCAST_BRENDAN", "hcast_brendan", "object_events/pics/people/brendan/walking.png", 211, 0x1171),
      ("HcastMay", "HCAST_MAY", "hcast_may", "object_events/pics/people/may/walking.png", 212, 0x1172)]
def pic_table(sym):
    return "\nstatic const struct SpriteFrameImage sPicTable_%s[] = {\n%s};\n" % (sym, "".join("    overworld_frame(gObjectEventPic_%s, 2, 4, %d),\n" % (sym, i) for i in range(9)))
def info(sym, tag):
    return """const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_%s = {
    .tileTag = TAG_NONE,
    .paletteTag = OBJ_EVENT_PAL_TAG_%s,
    .reflectionPaletteTag = OBJ_EVENT_PAL_TAG_NONE,
    .size = 256,
    .width = 16,
    .height = 32,
    .paletteSlot = PALSLOT_NPC_1,
    .shadowSize = SHADOW_SIZE_M,
    .inanimate = FALSE,
    .disableReflectionPaletteLoad = FALSE,
    .tracks = TRACKS_FOOT,
    .oam = &gObjectEventBaseOam_16x32,
    .subspriteTables = gObjectEventSpriteOamTables_16x32,
    .anims = sAnimTable_Standard,
    .images = sPicTable_%s,
    .affineAnims = gDummySpriteAffineAnimTable,
};
""" % (sym, tag, sym)
for sym, gfx, base, src, num, tag in OW:
    shutil.copyfile(EM / src, ROOT / ("graphics/object_events/pics/people/%s.png" % base))
    write_pal(EM / src, ROOT / ("graphics/object_events/palettes/%s.pal" % base))
    edit("include/constants/event_objects.h", "OBJ_EVENT_GFX_" + gfx, lambda t: t.replace("#define NUM_OBJ_EVENT_GFX     209", "#define OBJ_EVENT_GFX_%-30s %d\n#define NUM_OBJ_EVENT_GFX     209" % (gfx, num)))
    edit("src/event_object_movement.c", "OBJ_EVENT_PAL_TAG_" + gfx, lambda t: t.replace("#define OBJ_EVENT_PAL_TAG_NONE", "#define OBJ_EVENT_PAL_TAG_%s 0x%X // own palette, loaded via the ace hook\n#define OBJ_EVENT_PAL_TAG_NONE" % (gfx, tag), 1)
              .replace("    {gObjectEventPal_KimonoGirl, OBJ_EVENT_PAL_TAG_KIMONO_GIRL},\n", "    {gObjectEventPal_KimonoGirl, OBJ_EVENT_PAL_TAG_KIMONO_GIRL},\n    {gObjectEventPal_%s, OBJ_EVENT_PAL_TAG_%s},\n" % (sym, gfx)))
    edit("src/data/object_events/object_event_graphics.h", "gObjectEventPic_" + sym, lambda t: t.rstrip("\n") + '\nconst u16 gObjectEventPic_%s[] = INCBIN_U16("graphics/object_events/pics/people/%s.4bpp");\nconst u16 gObjectEventPal_%s[] = INCBIN_U16("graphics/object_events/palettes/%s.gbapal");\n' % (sym, base, sym, base))
    edit("src/data/object_events/object_event_pic_tables.h", "sPicTable_" + sym, lambda t: t.rstrip("\n") + "\n" + pic_table(sym))
    edit("src/data/object_events/object_event_graphics_info.h", "GraphicsInfo_" + sym, lambda t: t.rstrip("\n") + "\n" + info(sym, gfx))
    edit("src/data/object_events/object_event_graphics_info_pointers.h", "GraphicsInfo_" + sym, lambda t: t.replace("const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_KimonoGirl;\n", "const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_KimonoGirl;\nconst struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_%s;\n" % sym).replace("    [OBJ_EVENT_GFX_KIMONO_GIRL] = &gObjectEventGraphicsInfo_KimonoGirl,\n", "    [OBJ_EVENT_GFX_KIMONO_GIRL] = &gObjectEventGraphicsInfo_KimonoGirl,\n    [OBJ_EVENT_GFX_%s] = &gObjectEventGraphicsInfo_%s,\n" % (gfx, sym)))
edit("include/constants/event_objects.h", "NUM_OBJ_EVENT_GFX     213", lambda t: t.replace("#define NUM_OBJ_EVENT_GFX     209", "#define NUM_OBJ_EVENT_GFX     213"))
print("ok")
