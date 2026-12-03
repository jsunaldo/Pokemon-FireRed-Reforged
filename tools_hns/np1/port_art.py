#!/usr/bin/env python3
"""Nostalgia pack A (np1): port Emerald Legacy overworld art (real EL art only). Run once from the worktree root (idempotent).
New ids 236-238; RECLAIMED ids 21, 67, 104, 148, 149 (zero references outside their own definition + the pointer table;
proof in np1_review.md). Reclaimed ids keep their number; only the constant name + pointer entry change (the old data stays
as dead, unreferenced const data)."""
import shutil, re
from pathlib import Path
from PIL import Image
ROOT = Path(__file__).resolve().parents[2]
EM = ROOT.parent / "Pokemon_Emerald_Legacy" / "graphics" / "object_events" / "pics"

def write_pal(png, dst):
    p = Image.open(png).getpalette() or []
    p += [0] * (48 - len(p))
    dst.write_text("\n".join(["JASC-PAL", "0100", "16"] + ["%d %d %d" % tuple(p[i*3:i*3+3]) for i in range(16)]) + "\n")

def edit(path, marker, fn):
    p = ROOT / path
    t = p.read_text()
    if marker in t:
        return
    n = fn(t)
    assert n != t, (path, marker)
    p.write_text(n)

# (Sym, GFX_CONST, file base, source in EL pics, id, palette tag, reclaimed-old-const or None, kind)
# Palette tags are SHARED: EL's Aqua grunt M/F + Matt palettes are byte-identical, so are Magma grunt M/F + Tabitha + Courtney.
# (Three separate ace palettes in one map ran the free sprite palette slots out in Slateport Harbor: the sprites drew garbled.)
# Entry: (Sym, GFX_CONST, file base, EL source, id, palette tag NAME, palette tag value or None if already defined, reclaimed-old-const, kind)
AQUA, MAGMA, BAG = ("NP1_AQUA", 0x1191), ("NP1_MAGMA", 0x1192), ("NP1_BIRCH_BAG", 0x1190)
OW = [
    ("Np1BirchBag",     "NP1_BIRCH_BAG",     "np1_birch_bag",     "misc/birchs_bag.png",              236, BAG, None, "bag"),
    ("Np1AquaGruntM",   "NP1_AQUA_GRUNT_M",  "np1_aqua_grunt_m",  "people/team_aqua/aqua_member_m.png",  237, AQUA, None, "npc"),
    ("Np1MagmaGruntM",  "NP1_MAGMA_GRUNT_M", "np1_magma_grunt_m", "people/team_magma/magma_member_m.png", 238, MAGMA, None, "npc"),
    ("Np1AquaGruntF",   "NP1_AQUA_GRUNT_F",  "np1_aqua_grunt_f",  "people/team_aqua/aqua_member_f.png",  67,  AQUA, "UNUSED_MALE_RECEPTIONIST", "npc"),
    ("Np1MagmaGruntF",  "NP1_MAGMA_GRUNT_F", "np1_magma_grunt_f", "people/team_magma/magma_member_f.png", 104, MAGMA, "TRAINER_TIPS", "npc"),
    ("Np1Matt",         "NP1_MATT",          "np1_matt",          "people/team_aqua/matt.png",           148, AQUA, "DEOXYS_D", "npc"),
    ("Np1Tabitha",      "NP1_TABITHA",       "np1_tabitha",       "people/team_magma/tabitha.png",       149, MAGMA, "DEOXYS_A", "npc"),
    ("Np1Courtney",     "NP1_COURTNEY",      "np1_courtney",      "people/team_magma/courtney.png",      21,  MAGMA, "SITTING_BOY", "npc"),
]
ACE_LAST_TAG = "OBJ_EVENT_PAL_TAG_NP1_MAGMA"
OWNER = {"NP1_BIRCH_BAG": "Np1BirchBag", "NP1_AQUA": "Np1AquaGruntM", "NP1_MAGMA": "Np1MagmaGruntM"}   # which sprite's palette file backs each tag

def pic_table(sym, kind):
    if kind == "bag":
        return "\nstatic const struct SpriteFrameImage sPicTable_%s[] = {\n    obj_frame_tiles(gObjectEventPic_%s),\n};\n" % (sym, sym)
    return "\nstatic const struct SpriteFrameImage sPicTable_%s[] = {\n%s};\n" % (sym, "".join("    overworld_frame(gObjectEventPic_%s, 2, 4, %d),\n" % (sym, i) for i in range(9)))

def info(sym, tag, kind):
    if kind == "bag":
        return """const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_%s = {
    .tileTag = TAG_NONE,
    .paletteTag = OBJ_EVENT_PAL_TAG_%s,
    .reflectionPaletteTag = OBJ_EVENT_PAL_TAG_NONE,
    .size = 128,
    .width = 16,
    .height = 16,
    .paletteSlot = PALSLOT_NPC_1,
    .shadowSize = SHADOW_SIZE_S,
    .inanimate = TRUE,
    .disableReflectionPaletteLoad = FALSE,
    .tracks = TRACKS_NONE,
    .oam = &gObjectEventBaseOam_16x16,
    .subspriteTables = gObjectEventSpriteOamTables_16x16,
    .anims = sAnimTable_Inanimate,
    .images = sPicTable_%s,
    .affineAnims = gDummySpriteAffineAnimTable,
};
""" % (sym, tag, sym)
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

POINTERS = "src/data/object_events/object_event_graphics_info_pointers.h"
for sym, gfx, base, src, num, (tagname, tag), old, kind in OW:
    dstdir = "graphics/object_events/pics/people/" if kind == "npc" else "graphics/object_events/pics/misc/"
    shutil.copyfile(EM / src, ROOT / (dstdir + base + ".png"))
    if OWNER[tagname] == sym:
        write_pal(EM / src, ROOT / ("graphics/object_events/palettes/%s.pal" % base))
    # --- constant
    if old:
        edit("include/constants/event_objects.h", "OBJ_EVENT_GFX_" + gfx,
             lambda t: re.sub(r"#define OBJ_EVENT_GFX_%s(\s+)%d\b" % (old, num), "#define OBJ_EVENT_GFX_%s\\g<1>%d // RECLAIMED (was %s, unused): np1 nostalgia pack" % (gfx, num, old), t, count=1))
        # keep the old name resolvable for the dead data table in dynamic_placeholder_text_util.c (comments only) -> nothing to do
    else:
        edit("include/constants/event_objects.h", "OBJ_EVENT_GFX_" + gfx,
             lambda t: t.replace("#define NUM_OBJ_EVENT_GFX     236", "#define OBJ_EVENT_GFX_%-30s %d // np1 nostalgia pack\n#define NUM_OBJ_EVENT_GFX     236" % (gfx, num)))
    # --- palette tag
    if OWNER[tagname] == sym:
        edit("src/event_object_movement.c", "OBJ_EVENT_PAL_TAG_" + tagname + " ",
             lambda t: t.replace("// REMINDER for future ports:", "#define OBJ_EVENT_PAL_TAG_%s 0x%X // own palette, ace hook (np1 nostalgia pack)\n// REMINDER for future ports:" % (tagname, tag), 1)
                       .replace("    {gObjectEventPal_HrpVigoroth, OBJ_EVENT_PAL_TAG_HRP_VIGOROTH_AWAY},\n", "    {gObjectEventPal_HrpVigoroth, OBJ_EVENT_PAL_TAG_HRP_VIGOROTH_AWAY},\n    {gObjectEventPal_%s, OBJ_EVENT_PAL_TAG_%s},\n" % (sym, tagname), 1))
    edit("src/data/object_events/object_event_graphics.h", "gObjectEventPic_" + sym + "[]",
         lambda t: t.rstrip("\n") + '\nconst u16 gObjectEventPic_%s[] = INCBIN_U16("%s%s.4bpp");\n' % (sym, dstdir, base) + ('const u16 gObjectEventPal_%s[] = INCBIN_U16("graphics/object_events/palettes/%s.gbapal");\n' % (sym, base) if OWNER[tagname] == sym else ""))
    edit("src/data/object_events/object_event_pic_tables.h", "sPicTable_" + sym, lambda t: t.rstrip("\n") + "\n" + pic_table(sym, kind))
    edit("src/data/object_events/object_event_graphics_info.h", "GraphicsInfo_" + sym, lambda t: t.rstrip("\n") + "\n" + info(sym, tagname, kind))
    # --- pointer table
    def ptr(t, sym=sym, gfx=gfx, old=old, num=num):
        t = t.replace("extern const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_HrpVigorothAway;\n", "extern const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_HrpVigorothAway;\nextern const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_%s;\n" % sym, 1)
        if old:
            t, n = re.subn(r"    \[OBJ_EVENT_GFX_%s\]\s*= &gObjectEventGraphicsInfo_\w+,\n" % old, "    [OBJ_EVENT_GFX_%s] = &gObjectEventGraphicsInfo_%s,\n" % (gfx, sym), t)
            assert n == 1, old
        else:
            t = t.replace("    [OBJ_EVENT_GFX_HRP_VIGOROTH_AWAY] = &gObjectEventGraphicsInfo_HrpVigorothAway,\n", "    [OBJ_EVENT_GFX_HRP_VIGOROTH_AWAY] = &gObjectEventGraphicsInfo_HrpVigorothAway,\n    [OBJ_EVENT_GFX_%s] = &gObjectEventGraphicsInfo_%s,\n" % (gfx, sym), 1)
        return t
    edit(POINTERS, "[OBJ_EVENT_GFX_%s] = &gObjectEventGraphicsInfo_%s" % (gfx, sym), ptr)

edit("include/constants/event_objects.h", "NUM_OBJ_EVENT_GFX     239", lambda t: t.replace("#define NUM_OBJ_EVENT_GFX     236", "#define NUM_OBJ_EVENT_GFX     239"))
edit("src/event_object_movement.c", "ACE_LAST " + ACE_LAST_TAG, lambda t: t.replace("#define OBJ_EVENT_PAL_TAG_ACE_LAST OBJ_EVENT_PAL_TAG_HRP_VIGOROTH_AWAY", "#define OBJ_EVENT_PAL_TAG_ACE_LAST " + ACE_LAST_TAG))
print("ok")
