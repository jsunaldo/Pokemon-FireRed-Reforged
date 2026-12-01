#!/usr/bin/env python3
"""Port Juan (front pic 164 + OW) and Tate (OW) from Emerald Legacy art. Run once from the worktree root (idempotent)."""
import os, re, shutil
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

# ---------------------------------------------------------------- trainer front pic: LEADER_JUAN = 164
shutil.copyfile(EM / "trainers/front_pics/leader_juan.png", ROOT / "graphics/trainers/front_pics/leader_juan_front_pic.png")
write_pal(EM / "trainers/front_pics/leader_juan.png", ROOT / "graphics/trainers/palettes/leader_juan.pal")
edit("include/constants/trainers.h", "TRAINER_PIC_LEADER_JUAN", lambda t: t.replace("#define TRAINER_PIC_LEADER_CLAIR                      163 // HnS art\n", "#define TRAINER_PIC_LEADER_CLAIR                      163 // HnS art\n#define TRAINER_PIC_LEADER_JUAN                       164 // Emerald Legacy art (v3 Hoenn)\n"))
edit("include/graphics.h", "gTrainerFrontPic_LeaderJuan", lambda t: t.replace("extern const u32 gTrainerFrontPic_LeaderClair[];\n", "extern const u32 gTrainerFrontPic_LeaderClair[];\nextern const u32 gTrainerFrontPic_LeaderJuan[];\n").replace("extern const u32 gTrainerPalette_LeaderClair[];\n", "extern const u32 gTrainerPalette_LeaderClair[];\nextern const u32 gTrainerPalette_LeaderJuan[];\n"))
edit("src/data/graphics/trainers.h", "LeaderJuan", lambda t: t.replace('const u32 gTrainerPalette_LeaderClair[] = INCBIN_U32("graphics/trainers/palettes/leader_clair.gbapal.lz");\n', 'const u32 gTrainerPalette_LeaderClair[] = INCBIN_U32("graphics/trainers/palettes/leader_clair.gbapal.lz");\nconst u32 gTrainerFrontPic_LeaderJuan[] = INCBIN_U32("graphics/trainers/front_pics/leader_juan_front_pic.4bpp.lz");\nconst u32 gTrainerPalette_LeaderJuan[] = INCBIN_U32("graphics/trainers/palettes/leader_juan.gbapal.lz");\n'))
def ft(t):
    t = t.replace("    {.size = 8, .y_offset = 1}, // TRAINER_PIC_LEADER_CLAIR (HnS)\n", "    {.size = 8, .y_offset = 1}, // TRAINER_PIC_LEADER_CLAIR (HnS)\n    {.size = 8, .y_offset = 1}, // TRAINER_PIC_LEADER_JUAN\n")
    t = t.replace("    TRAINER_SPRITE(LEADER_CLAIR, gTrainerFrontPic_LeaderClair, 0x800),\n", "    TRAINER_SPRITE(LEADER_CLAIR, gTrainerFrontPic_LeaderClair, 0x800),\n    TRAINER_SPRITE(LEADER_JUAN, gTrainerFrontPic_LeaderJuan, 0x800),\n")
    return t.replace("    TRAINER_PAL(LEADER_CLAIR, gTrainerPalette_LeaderClair),\n", "    TRAINER_PAL(LEADER_CLAIR, gTrainerPalette_LeaderClair),\n    TRAINER_PAL(LEADER_JUAN, gTrainerPalette_LeaderJuan),\n")
edit("src/data/trainer_graphics/front_pic_tables.h", "LEADER_JUAN", ft)
def fa(t):
    t = t.replace("const union AnimCmd *const *const gTrainerFrontAnimsPtrTable[] =", "static const union AnimCmd *const sAnims_LeaderJuan[] =\n{\n    sAnim_GeneralFrame0,\n};\n\nconst union AnimCmd *const *const gTrainerFrontAnimsPtrTable[] =", 1)
    return t.replace("    [TRAINER_PIC_LEADER_CLAIR]                  = sAnims_LeaderClair,\n", "    [TRAINER_PIC_LEADER_CLAIR]                  = sAnims_LeaderClair,\n    [TRAINER_PIC_LEADER_JUAN]                   = sAnims_LeaderJuan,\n")
edit("src/data/trainer_graphics/front_pic_anims.h", "sAnims_LeaderJuan", fa)

# ---------------------------------------------------------------- overworld sprites
OW = [("HoennJuan", "HOENN_JUAN", "juan", 207, 0x116D, 9), ("HoennTate", "HOENN_TATE", "tate", 208, 0x116E, 3)]
def pic_table(sym, frames):
    idx = list(range(9)) if frames >= 9 else [0, 1, 2, 0, 0, 1, 1, 2, 2]
    return "\nstatic const struct SpriteFrameImage sPicTable_%s[] = {\n%s};\n" % (sym, "".join("    overworld_frame(gObjectEventPic_%s, 2, 4, %d),\n" % (sym, i) for i in idx))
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
for sym, gfx, base, num, tag, frames in OW:
    src = EM / "object_events/pics/people/gym_leaders" / (base + ".png")
    shutil.copyfile(src, ROOT / ("graphics/object_events/pics/people/hoenn_%s.png" % base))
    write_pal(src, ROOT / ("graphics/object_events/palettes/hoenn_%s.pal" % base))
    edit("include/constants/event_objects.h", "OBJ_EVENT_GFX_" + gfx, lambda t: t.replace("#define NUM_OBJ_EVENT_GFX     207", "#define OBJ_EVENT_GFX_%-30s %d\n#define NUM_OBJ_EVENT_GFX     207" % (gfx, num)))
    edit("src/event_object_movement.c", "OBJ_EVENT_PAL_TAG_" + gfx, lambda t: t.replace("#define OBJ_EVENT_PAL_TAG_NONE", "#define OBJ_EVENT_PAL_TAG_%s 0x%X // own palette, loaded via the ace hook\n#define OBJ_EVENT_PAL_TAG_NONE" % (gfx, tag), 1)
              .replace("    {gObjectEventPal_KimonoGirl, OBJ_EVENT_PAL_TAG_KIMONO_GIRL},\n", "    {gObjectEventPal_KimonoGirl, OBJ_EVENT_PAL_TAG_KIMONO_GIRL},\n    {gObjectEventPal_%s, OBJ_EVENT_PAL_TAG_%s},\n" % (sym, gfx)))
    edit("src/data/object_events/object_event_graphics.h", "gObjectEventPic_" + sym, lambda t: t.rstrip("\n") + '\nconst u16 gObjectEventPic_%s[] = INCBIN_U16("graphics/object_events/pics/people/hoenn_%s.4bpp");\nconst u16 gObjectEventPal_%s[] = INCBIN_U16("graphics/object_events/palettes/hoenn_%s.gbapal");\n' % (sym, base, sym, base))
    edit("src/data/object_events/object_event_pic_tables.h", "sPicTable_" + sym, lambda t: t.rstrip("\n") + "\n" + pic_table(sym, frames))
    edit("src/data/object_events/object_event_graphics_info.h", "GraphicsInfo_" + sym, lambda t: t.rstrip("\n") + "\n" + info(sym, gfx))
    edit("src/data/object_events/object_event_graphics_info_pointers.h", "GraphicsInfo_" + sym, lambda t: t.replace("const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_KimonoGirl;\n", "const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_KimonoGirl;\nconst struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_%s;\n" % sym).replace("    [OBJ_EVENT_GFX_KIMONO_GIRL] = &gObjectEventGraphicsInfo_KimonoGirl,\n", "    [OBJ_EVENT_GFX_KIMONO_GIRL] = &gObjectEventGraphicsInfo_KimonoGirl,\n    [OBJ_EVENT_GFX_%s] = &gObjectEventGraphicsInfo_%s,\n" % (gfx, sym)))
edit("include/constants/event_objects.h", "NUM_OBJ_EVENT_GFX     209", lambda t: t.replace("#define NUM_OBJ_EVENT_GFX     207", "#define NUM_OBJ_EVENT_GFX     209"))
print("ok")
