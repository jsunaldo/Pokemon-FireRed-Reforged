#!/usr/bin/env python3
"""Port real Heart & Soul (HnS) character art into FireRed Reforged v3.0.

Battle front pics (64x64): Will, Karen, Eusine, Kimono Girl + the 8 Johto leaders.
Overworld sheets (16x32 x 9 frames, standard order): Will, Karen, Eusine, Kimono Girl.
Mirrors tools_legacy/port_hoenn_leader_pics.py / port_hoenn_leader_ow.py. Idempotent.
Run from the worktree root with python3 -B. Always writes JASC .pal sources next to the art.
"""
import re, shutil
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent.parent
HNS = ROOT.parent / "pokemonHnS" / "graphics"

# (file base, camel symbol, PIC suffix, HnS png name)
PICS = [
    ("elite_four_will", "EliteFourWill", "ELITE_FOUR_WILL", "elite_four_will"),
    ("elite_four_karen", "EliteFourKaren", "ELITE_FOUR_KAREN", "elite_four_karen"),
    ("eusine", "Eusine", "EUSINE", "eusine"),
    ("kimono_girl", "KimonoGirl", "KIMONO_GIRL", "kimono_girl"),
    ("leader_falkner", "LeaderFalkner", "LEADER_FALKNER", "leader_falkner"),
    ("leader_bugsy", "LeaderBugsy", "LEADER_BUGSY", "leader_bugsy"),
    ("leader_whitney", "LeaderWhitney", "LEADER_WHITNEY", "leader_whitney"),
    ("leader_morty", "LeaderMorty", "LEADER_MORTY", "leader_morty"),
    ("leader_chuck", "LeaderChuck", "LEADER_CHUCK", "leader_chuck"),
    ("leader_jasmine", "LeaderJasmine", "LEADER_JASMINE", "leader_jasmine"),
    ("leader_pryce", "LeaderPryce", "LEADER_PRYCE", "leader_pryce"),
    ("leader_clair", "LeaderClair", "LEADER_CLAIR", "leader_clair"),
]
FIRST_PIC_ID = 152

# (file base, camel symbol, GFX suffix, HnS png rel to object_events/pics)
OWS = [
    ("e4_will", "E4Will", "E4_WILL", "people/elite_four/will.png"),
    ("e4_karen", "E4Karen", "E4_KAREN", "people/elite_four/karen.png"),
    ("eusine", "Eusine", "EUSINE", "people/special/eusine.png"),
    ("kimono_girl", "KimonoGirl", "KIMONO_GIRL", "people/special/kimono.png"),
]
PAL_TAG_BASE = 0x1163


def write_pal(png, pal_path):
    p = Image.open(png).getpalette() or []
    p += [0] * (48 - len(p))
    out = ["JASC-PAL", "0100", "16"] + [f"{p[i*3]} {p[i*3+1]} {p[i*3+2]}" for i in range(16)]
    pal_path.write_text("\n".join(out) + "\n")


def insert_before_close(text, decl, ins):
    s = text.index(decl)
    c = text.index("\n};", s)
    return text[:c] + "\n" + ins.rstrip("\n") + text[c:]


def rw(path, fn):
    t = path.read_text()
    n = fn(t)
    if n != t:
        path.write_text(n)


def pics():
    fp = ROOT / "graphics/trainers/front_pics"
    pd = ROOT / "graphics/trainers/palettes"
    for base, sym, pic, src in PICS:
        s = HNS / "trainers/front_pics" / f"{src}.png"
        shutil.copyfile(s, fp / f"{base}_front_pic.png")
        write_pal(s, pd / f"{base}.pal")
    # constants
    def c(t):
        if "TRAINER_PIC_ELITE_FOUR_WILL" in t:
            return t
        blk = "".join(f"#define TRAINER_PIC_{pic}{' ' * max(1, 34 - len(pic))}{FIRST_PIC_ID + i} // HnS art\n"
                      for i, (_, _, pic, _) in enumerate(PICS))
        a = "#define TRAINER_PIC_NAVEL_MAXIE_ARCHIE    151 // Reforged: Navel Rock summit (EL art, combined)\n"
        assert a in t
        return t.replace(a, a + blk, 1)
    rw(ROOT / "include/constants/trainers.h", c)
    # INCBINs
    def g(t):
        if "gTrainerFrontPic_EliteFourWill" in t:
            return t
        inc = "\n// HnS (Heart & Soul) front pics, credited in CREDITS_HNS.md\n" + "\n".join(
            f'const u32 gTrainerFrontPic_{sym}[] = INCBIN_U32("graphics/trainers/front_pics/{b}_front_pic.4bpp.lz");\n'
            f'const u32 gTrainerPalette_{sym}[] = INCBIN_U32("graphics/trainers/palettes/{b}.gbapal.lz");'
            for b, sym, _, _ in PICS) + "\n"
        a = 'const u32 gTrainerPalette_NavelMaxieArchie[] = INCBIN_U32("graphics/trainers/palettes/navel_maxie_archie.gbapal.lz");\n'
        assert a in t
        return t.replace(a, a + inc, 1)
    rw(ROOT / "src/data/graphics/trainers.h", g)
    # externs
    def h(t):
        if "gTrainerFrontPic_EliteFourWill" in t:
            return t
        a = "extern const u32 gTrainerFrontPic_NavelMaxieArchie[];\n"
        b = "extern const u32 gTrainerPalette_NavelMaxieArchie[];\n"
        t = t.replace(a, a + "".join(f"extern const u32 gTrainerFrontPic_{s}[];\n" for _, s, _, _ in PICS), 1)
        return t.replace(b, b + "".join(f"extern const u32 gTrainerPalette_{s}[];\n" for _, s, _, _ in PICS), 1)
    rw(ROOT / "include/graphics.h", h)
    # tables
    def t3(t):
        if "TRAINER_SPRITE(ELITE_FOUR_WILL" in t:
            return t
        t = insert_before_close(t, "gTrainerFrontPicCoords[]", "".join(
            f"    {{.size = 8, .y_offset = 1}}, // TRAINER_PIC_{p} (HnS)\n" for _, _, p, _ in PICS))
        t = insert_before_close(t, "gTrainerFrontPicTable[]", "".join(
            f"    TRAINER_SPRITE({p}, gTrainerFrontPic_{s}, 0x800),\n" for _, s, p, _ in PICS))
        t = insert_before_close(t, "gTrainerFrontPicPaletteTable[]", "".join(
            f"    TRAINER_PAL({p}, gTrainerPalette_{s}),\n" for _, s, p, _ in PICS))
        return t
    rw(ROOT / "src/data/trainer_graphics/front_pic_tables.h", t3)
    def an(t):
        if "sAnims_EliteFourWill" in t:
            return t
        decls = "".join(f"static const union AnimCmd *const sAnims_{s}[] =\n{{\n    sAnim_GeneralFrame0,\n}};\n\n"
                        for _, s, _, _ in PICS)
        t = t.replace("const union AnimCmd *const *const gTrainerFrontAnimsPtrTable[] =",
                      decls + "const union AnimCmd *const *const gTrainerFrontAnimsPtrTable[] =", 1)
        ptrs = "".join(f"    [TRAINER_PIC_{p}]{' ' * max(1, 30 - len(p))}= sAnims_{s},\n" for _, s, p, _ in PICS)
        return insert_before_close(t, "gTrainerFrontAnimsPtrTable[]", ptrs)
    rw(ROOT / "src/data/trainer_graphics/front_pic_anims.h", an)


STATIONARY = {"E4Will", "E4Karen"}  # HnS sheets hold only S/N/W; map into the 9-entry standard layout


def pic_table(sym):
    idx = [0, 1, 2, 0, 0, 1, 1, 2, 2] if sym in STATIONARY else list(range(9))
    body = "".join(f"    overworld_frame(gObjectEventPic_{sym}, 2, 4, {i}),\n" for i in idx)
    return f"static const struct SpriteFrameImage sPicTable_{sym}[] = {{\n{body}}};\n"


def ow():
    pics_d = ROOT / "graphics/object_events/pics/people"
    pals_d = ROOT / "graphics/object_events/palettes"
    for b, sym, gfx, rel in OWS:
        s = HNS / "object_events/pics" / rel
        assert Image.open(s).size == (144, 32), s
        shutil.copyfile(s, pics_d / f"{b}.png")
        write_pal(s, pals_d / f"{b}.pal")
    def rules(t):
        add = ""
        for b, *_ in OWS:
            r = f"$(OBJEVENTGFXDIR)/people/{b}.4bpp"
            if r not in t:
                add += f"{r}: %.4bpp: %.png\n\t$(GFX) $< $@ -mwidth 2 -mheight 4\n\n"
        return t + ("\n" + add if add else "")
    rw(ROOT / "spritesheet_rules.mk", rules)
    def inc(t):
        if "gObjectEventPic_E4Will" in t:
            return t
        return t.rstrip() + "\n" + "".join(
            f'const u16 gObjectEventPic_{s}[] = INCBIN_U16("graphics/object_events/pics/people/{b}.4bpp");\n'
            f'const u16 gObjectEventPal_{s}[] = INCBIN_U16("graphics/object_events/palettes/{b}.gbapal");\n'
            for b, s, *_ in OWS)
    rw(ROOT / "src/data/object_events/object_event_graphics.h", inc)
    rw(ROOT / "src/data/object_events/object_event_pic_tables.h",
       lambda t: t if "sPicTable_E4Will" in t else t.rstrip() + "\n\n" + "\n".join(pic_table(s) for _, s, *_ in OWS))
    def info(t):
        if "gObjectEventGraphicsInfo_E4Will" in t:
            return t
        return t.rstrip() + "\n\n" + "\n".join(f"""const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_{s} = {{
    .tileTag = TAG_NONE,
    .paletteTag = OBJ_EVENT_PAL_TAG_{g},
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
    .images = sPicTable_{s},
    .affineAnims = gDummySpriteAffineAnimTable,
}};
""" for _, s, g, _ in OWS)
    rw(ROOT / "src/data/object_events/object_event_graphics_info.h", info)
    def ptr(t):
        if "OBJ_EVENT_GFX_E4_WILL]" in t:
            return t
        d = "const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_Whirlpool;\n"
        e = "    [OBJ_EVENT_GFX_WHIRLPOOL] = &gObjectEventGraphicsInfo_Whirlpool,\n"
        assert d in t and e in t
        t = t.replace(d, d + "".join(f"const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_{s};\n" for _, s, *_ in OWS), 1)
        return t.replace(e, e + "".join(f"    [OBJ_EVENT_GFX_{g}] = &gObjectEventGraphicsInfo_{s},\n" for _, s, g, _ in OWS), 1)
    rw(ROOT / "src/data/object_events/object_event_graphics_info_pointers.h", ptr)
    def const(t):
        if "OBJ_EVENT_GFX_E4_WILL" in t:
            return t
        m = re.search(r"#define NUM_OBJ_EVENT_GFX\s+(\d+)", t)
        n = int(m.group(1))
        defs = "// v3.0 HnS art port (branch v3-johto-art)\n" + "".join(
            f"#define OBJ_EVENT_GFX_{g}{' ' * max(1, 34 - len(g))}{n + i}\n" for i, (_, _, g, _) in enumerate(OWS))
        return t.replace(m.group(0), defs + f"\n#define NUM_OBJ_EVENT_GFX     {n + len(OWS)}")
    rw(ROOT / "include/constants/event_objects.h", const)
    def mv(t):
        if "OBJ_EVENT_PAL_TAG_E4_WILL" in t:
            return t
        tags = "".join(f"#define OBJ_EVENT_PAL_TAG_{g} 0x{PAL_TAG_BASE + i:04X} // own palette, ace hook (HnS art port)\n"
                       for i, (_, _, g, _) in enumerate(OWS))
        last = f"OBJ_EVENT_PAL_TAG_{OWS[-1][2]}"
        a = "#define OBJ_EVENT_PAL_TAG_ACE_LAST OBJ_EVENT_PAL_TAG_WHIRLPOOL\n"
        assert a in t
        t = t.replace(a, tags + f"#define OBJ_EVENT_PAL_TAG_ACE_LAST {last}\n", 1)
        e = "    {gObjectEventPal_Whirlpool, OBJ_EVENT_PAL_TAG_WHIRLPOOL},\n"
        assert e in t
        return t.replace(e, e + "".join(f"    {{gObjectEventPal_{s}, OBJ_EVENT_PAL_TAG_{g}}},\n" for _, s, g, _ in OWS), 1)
    rw(ROOT / "src/event_object_movement.c", mv)


if __name__ == "__main__":
    pics()
    ow()
    print("ok")
