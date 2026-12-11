#!/usr/bin/env python3
"""Port the official Heart & Soul SAGE art into FireRed Reforged: TRAINER_CLASS_SAGE (109), TRAINER_PIC_SAGE (172, 64x64 HnS front pic),
OBJ_EVENT_GFX_SAGE (240, HnS overworld sheet 16x32 x 9), money row (Crystal base reward 8), class name "SAGE".  Idempotent; run from anywhere.
OBJ_EVENT_GFX ids 0-239 were all taken, so the 16 dynamic VAR ids move up by one (VARS 240 -> 241) and the never-used OBJ_EVENT_GFX_VAR_F is dropped.
Source: pokemonHnS/graphics/trainers/front_pics/sage.png, pokemonHnS/graphics/object_events/pics/people/sage.png (credited in CREDITS_HNS.md)."""
import re, shutil, sys
from pathlib import Path
from PIL import Image

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from port_hns_art import ROOT, HNS, write_pal, rw, insert_before_close, pic_table  # noqa: E402

PIC_ID, CLASS_ID, GFX_ID, PAL_TAG = 172, 109, 240, 0x11A1


def main():
    fp, pd = ROOT / "graphics/trainers/front_pics", ROOT / "graphics/trainers/palettes"
    s = HNS / "trainers/front_pics/sage.png"
    assert Image.open(s).size == (64, 64)
    shutil.copyfile(s, fp / "sage_front_pic.png")
    write_pal(s, pd / "sage.pal")
    o = HNS / "object_events/pics/people/sage.png"
    assert Image.open(o).size == (144, 32)
    shutil.copyfile(o, ROOT / "graphics/object_events/pics/people/sage.png")
    write_pal(o, ROOT / "graphics/object_events/palettes/sage.pal")

    def consts(t):
        if "TRAINER_PIC_SAGE" in t:
            return t
        a = "#define TRAINER_PIC_PROF_ELM                      171 // v3 Johto cast: Elm: recoloured/edited from the FR Oak pic\n"
        assert a in t
        t = t.replace(a, a + "#define TRAINER_PIC_SAGE                          %d // HnS art (Sprout Tower / Ecruteak Gym sages)\n" % PIC_ID, 1)
        b = "#define TRAINER_CLASS_OFFICER             108 // FRLG Legacy: secret OFFICER JENNY fight\n"
        assert b in t
        return t.replace(b, b + "#define TRAINER_CLASS_SAGE                %d // Reforged: Crystal/HnS SAGE (Sprout Tower, Ecruteak Gym)\n" % CLASS_ID, 1)
    rw(ROOT / "include/constants/trainers.h", consts)
    rw(ROOT / "src/data/text/trainer_class_names.h",
       lambda t: t if "TRAINER_CLASS_SAGE" in t else insert_before_close(t, "gTrainerClassNames[][13]", '    [TRAINER_CLASS_SAGE]                = _("SAGE"),') + "")
    def money(t):
        if "TRAINER_CLASS_SAGE" in t:
            return t
        a = "    {TRAINER_CLASS_OFFICER, 20}, // FRLG Legacy: secret post-game OFFICER JENNY\n"
        assert a in t
        return t.replace(a, a + "    {TRAINER_CLASS_SAGE, 8},     // Crystal base reward 8 (same as PSYCHIC in Crystal)\n", 1)
    rw(ROOT / "src/battle_main.c", money)
    rw(ROOT / "src/data/graphics/trainers.h", lambda t: t if "gTrainerFrontPic_Sage" in t else t.replace(
        'const u32 gTrainerPalette_ProfElm[] = INCBIN_U32("graphics/trainers/palettes/prof_elm.gbapal.lz");\n',
        'const u32 gTrainerPalette_ProfElm[] = INCBIN_U32("graphics/trainers/palettes/prof_elm.gbapal.lz");\n'
        'const u32 gTrainerFrontPic_Sage[] = INCBIN_U32("graphics/trainers/front_pics/sage_front_pic.4bpp.lz"); // HnS art\n'
        'const u32 gTrainerPalette_Sage[] = INCBIN_U32("graphics/trainers/palettes/sage.gbapal.lz");\n', 1))
    def ext(t):
        if "gTrainerFrontPic_Sage" in t:
            return t
        t = t.replace("extern const u32 gTrainerFrontPic_ProfElm[];\n", "extern const u32 gTrainerFrontPic_ProfElm[];\nextern const u32 gTrainerFrontPic_Sage[];\n", 1)
        return t.replace("extern const u32 gTrainerPalette_ProfElm[];\n", "extern const u32 gTrainerPalette_ProfElm[];\nextern const u32 gTrainerPalette_Sage[];\n", 1)
    rw(ROOT / "include/graphics.h", ext)
    def t3(t):
        if "TRAINER_SPRITE(SAGE" in t:
            return t
        t = insert_before_close(t, "gTrainerFrontPicCoords[]", "    {.size = 8, .y_offset = 1}, // TRAINER_PIC_SAGE (HnS)\n")
        t = insert_before_close(t, "gTrainerFrontPicTable[]", "    TRAINER_SPRITE(SAGE, gTrainerFrontPic_Sage, 0x800),\n")
        return insert_before_close(t, "gTrainerFrontPicPaletteTable[]", "    TRAINER_PAL(SAGE, gTrainerPalette_Sage),\n")
    rw(ROOT / "src/data/trainer_graphics/front_pic_tables.h", t3)
    def an(t):
        if "sAnims_Sage" in t:
            return t
        t = t.replace("const union AnimCmd *const *const gTrainerFrontAnimsPtrTable[] =",
                      "static const union AnimCmd *const sAnims_Sage[] =\n{\n    sAnim_GeneralFrame0,\n};\n\nconst union AnimCmd *const *const gTrainerFrontAnimsPtrTable[] =", 1)
        return insert_before_close(t, "gTrainerFrontAnimsPtrTable[]", "    [TRAINER_PIC_SAGE]                          = sAnims_Sage,\n")
    rw(ROOT / "src/data/trainer_graphics/front_pic_anims.h", an)

    # ---- overworld
    def rules(t):
        r = "$(OBJEVENTGFXDIR)/people/sage.4bpp"
        return t if r in t else t.rstrip() + "\n\n%s: %%.4bpp: %%.png\n\t$(GFX) $< $@ -mwidth 2 -mheight 4\n" % r
    rw(ROOT / "spritesheet_rules.mk", rules)
    rw(ROOT / "src/data/object_events/object_event_graphics.h", lambda t: t if "gObjectEventPic_Sage" in t else t.rstrip() + "\n" +
       'const u16 gObjectEventPic_Sage[] = INCBIN_U16("graphics/object_events/pics/people/sage.4bpp");\n'
       'const u16 gObjectEventPal_Sage[] = INCBIN_U16("graphics/object_events/palettes/sage.gbapal");\n')
    rw(ROOT / "src/data/object_events/object_event_pic_tables.h", lambda t: t if "sPicTable_Sage" in t else t.rstrip() + "\n\n" + pic_table("Sage"))
    rw(ROOT / "src/data/object_events/object_event_graphics_info.h", lambda t: t if "gObjectEventGraphicsInfo_Sage" in t else t.rstrip() + """

const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_Sage = {
    .tileTag = TAG_NONE,
    .paletteTag = OBJ_EVENT_PAL_TAG_SAGE,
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
    .images = sPicTable_Sage,
    .affineAnims = gDummySpriteAffineAnimTable,
};
""")
    def ptr(t):
        if "OBJ_EVENT_GFX_SAGE]" in t:
            return t
        d = "const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_Whirlpool;\n"
        e = "    [OBJ_EVENT_GFX_WHIRLPOOL] = &gObjectEventGraphicsInfo_Whirlpool,\n"
        assert d in t and e in t
        t = t.replace(d, d + "const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_Sage;\n", 1)
        return t.replace(e, e + "    [OBJ_EVENT_GFX_SAGE] = &gObjectEventGraphicsInfo_Sage,\n", 1)
    rw(ROOT / "src/data/object_events/object_event_graphics_info_pointers.h", ptr)
    def const(t):
        if "OBJ_EVENT_GFX_SAGE" in t:
            return t
        a = "#define NUM_OBJ_EVENT_GFX     240\n"
        assert a in t
        t = t.replace(a, "// v3 trainer-class sweep: HnS SAGE sprite. Ids 0-239 were full, so the dynamic VAR ids start one higher (VAR_F, never used, is gone).\n"
                         "#define OBJ_EVENT_GFX_SAGE                          240\n\n#define NUM_OBJ_EVENT_GFX     241\n", 1)
        t = t.replace("#define OBJ_EVENT_GFX_VARS   240\n#define OBJ_EVENT_GFX_VAR_0  (OBJ_EVENT_GFX_VARS + 0x0) // 240",
                      "#define OBJ_EVENT_GFX_VARS   241\n#define OBJ_EVENT_GFX_VAR_0  (OBJ_EVENT_GFX_VARS + 0x0) // 241", 1)
        return re.sub(r"#define OBJ_EVENT_GFX_VAR_F  \(OBJ_EVENT_GFX_VARS \+ 0xF\) // 255\n", "// OBJ_EVENT_GFX_VAR_F removed (would be 256); VAR_OBJ_GFX_ID_F is unused\n", t)
    rw(ROOT / "include/constants/event_objects.h", const)
    def mv(t):
        if "OBJ_EVENT_PAL_TAG_SAGE" in t:
            return t
        a = "#define OBJ_EVENT_PAL_TAG_ACE_LAST OBJ_EVENT_PAL_TAG_NP2_BRINEY_BOAT\n"
        assert a in t, "ACE_LAST moved; update port_sage.py"
        t = t.replace(a, "#define OBJ_EVENT_PAL_TAG_ACE_LAST OBJ_EVENT_PAL_TAG_SAGE\n", 1)
        c = "// REMINDER for future ports: any new own-palette tag must be added ABOVE this line"
        assert c in t
        t = t.replace(c, "#define OBJ_EVENT_PAL_TAG_SAGE 0x%04X // own palette, ace hook (HnS art port)\n" % PAL_TAG + c, 1)
        e = "    {gObjectEventPal_Np2BrineyBoat, OBJ_EVENT_PAL_TAG_NP2_BRINEY_BOAT},\n"
        assert e in t
        return t.replace(e, e + "    {gObjectEventPal_Sage, OBJ_EVENT_PAL_TAG_SAGE},\n", 1)
    rw(ROOT / "src/event_object_movement.c", mv)
    rw(ROOT / "src/dynamic_placeholder_text_util.c", lambda t: t if "OBJ_EVENT_GFX_SAGE" in t else t.replace(
        "    [OBJ_EVENT_GFX_DEOXYS_N / 2]",
        "    [OBJ_EVENT_GFX_SAGE / 2]                    = COLORS(NPC_TEXT_COLOR_MALE, NPC_TEXT_COLOR_NEUTRAL), // OBJ_EVENT_GFX_SAGE (HnS art)\n    [OBJ_EVENT_GFX_DEOXYS_N / 2]", 1))
    print("ok")


if __name__ == "__main__":
    main()
