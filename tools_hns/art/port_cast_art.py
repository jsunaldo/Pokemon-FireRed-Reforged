#!/usr/bin/env python3
"""v3.0 Johto cast art: Elm + Silver overworld sheets (Heart & Soul) and OPTIONAL GBC battle pics
(Crystal Legacy chris.png / rival2.png) for Gold + Silver. Mirrors port_hns_art.py. Idempotent.
Run from the worktree root with python3 -B. Gold has no HnS overworld sprite, so he keeps the Youngster stand-in.
The GBC battle pics are registered (TRAINER_PIC_GOLD_GBC/SILVER_GBC) but trainers keep their stand-ins until chosen.
"""
import os, re, shutil
from pathlib import Path
from PIL import Image
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from port_hns_art import write_pal, insert_before_close, rw, pic_table, HNS, ROOT

CRYSTAL = Path(os.path.expanduser("~/Pokemon Legacy Sources/Pokemon_Crystal_Legacy/gfx"))

# (file base, sym, GFX suffix, HnS png rel, tag)
OWS = [
    ("cast_elm", "CastElm", "CAST_ELM", "people/special/elm.png", 0x1174),
    ("cast_silver", "CastSilver", "CAST_SILVER", "people/special/silver.png", 0x1175),
]
# (file base, sym, PIC suffix, id, source png, palette or None = use source's own)
PICS = [
    ("gold_gbc", "GoldGbc", "GOLD_GBC", 167, "player/chris.png",
     [(0, 0, 0), (248, 248, 248), (236, 188, 120), (200, 56, 40), (40, 24, 40)]),
    ("silver_gbc", "SilverGbc", "SILVER_GBC", 168, "trainers/rival2.png", None),
]


def build_pic(src, pal):
    """56x56 GBC sprite -> 64x64 4bpp-paletted PNG, centred, no scaling. bg flood-filled to index 0."""
    im = Image.open(src)
    rgb = im.convert("RGB")
    w, h = rgb.size
    px = rgb.load()
    white = (255, 255, 255)
    bg = set()
    stack = [(x, y) for x in range(w) for y in (0, h - 1)] + [(x, y) for y in range(h) for x in (0, w - 1)]
    while stack:
        x, y = stack.pop()
        if (x, y) in bg or not (0 <= x < w and 0 <= y < h) or px[x, y] != white:
            continue
        bg.add((x, y))
        stack += [(x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)]
    own = pal is None
    if own:  # source palette: darkest->lightest as given; map white interior to near-white
        colors = [white, (248, 248, 248)] + [c for c in dict.fromkeys(px[x, y] for y in range(h) for x in range(w)) if c != white]
        colors[0] = (160, 200, 160)  # transparent index (never drawn)
        pal = colors
    else:
        pal = list(pal)
        # grayscale source: map by luminance to the 4 shades (white -> near-white interior)
        lum = sorted({px[x, y][0] for y in range(h) for x in range(w)}, reverse=True)
        shades = {v: pal[1 + i] for i, v in enumerate(lum[:4])}
    out = Image.new("P", (64, 64), 0)
    flat = []
    for c in pal:
        flat += list(c)
    flat += [0] * (768 - len(flat))
    out.putpalette(flat)
    ox, oy = (64 - w) // 2, (64 - h) // 2
    idx = {c: i for i, c in enumerate(pal)}
    for y in range(h):
        for x in range(w):
            if (x, y) in bg:
                continue
            c = px[x, y]
            if c == white:
                v = 1
            elif own:
                v = idx[c]
            else:
                v = idx[shades[c[0]]]
            out.putpixel((x + ox, y + oy), v)
    return out


def pics():
    fp = ROOT / "graphics/trainers/front_pics"
    pd = ROOT / "graphics/trainers/palettes"
    for base, sym, pic, pid, src, pal in PICS:
        out = build_pic(CRYSTAL / src, pal)
        out.save(fp / f"{base}_front_pic.png")
        write_pal(fp / f"{base}_front_pic.png", pd / f"{base}.pal")
    def c(t):
        if "TRAINER_PIC_GOLD_GBC" in t:
            return t
        a = "#define TRAINER_PIC_BRENDAN_EM                               165 // Emerald Legacy art (v3 Hoenn cast)\n"
        assert a in t
        blk = "".join(f"#define TRAINER_PIC_{p}                      {i} // Crystal Legacy GBC art (OPTION, unused until chosen)\n"
                      for _, _, p, i, _, _ in PICS)
        return t.replace(a, a + blk, 1)
    rw(ROOT / "include/constants/trainers.h", c)
    def g(t):
        if "gTrainerFrontPic_GoldGbc" in t:
            return t
        inc = "\n// Crystal Legacy GBC front pics (option), centred in 64x64\n" + "\n".join(
            f'const u32 gTrainerFrontPic_{s}[] = INCBIN_U32("graphics/trainers/front_pics/{b}_front_pic.4bpp.lz");\n'
            f'const u32 gTrainerPalette_{s}[] = INCBIN_U32("graphics/trainers/palettes/{b}.gbapal.lz");'
            for b, s, *_ in PICS) + "\n"
        a = 'const u32 gTrainerPalette_BrendanEm[] = INCBIN_U32("graphics/trainers/palettes/brendan_em.gbapal.lz");\n'
        assert a in t
        return t.replace(a, a + inc, 1)
    rw(ROOT / "src/data/graphics/trainers.h", g)
    def h(t):
        if "gTrainerFrontPic_GoldGbc" in t:
            return t
        a = "extern const u32 gTrainerFrontPic_BrendanEm[];\n"
        b = "extern const u32 gTrainerPalette_BrendanEm[];\n"
        assert a in t and b in t
        t = t.replace(a, a + "".join(f"extern const u32 gTrainerFrontPic_{s}[];\n" for _, s, *_ in PICS), 1)
        return t.replace(b, b + "".join(f"extern const u32 gTrainerPalette_{s}[];\n" for _, s, *_ in PICS), 1)
    rw(ROOT / "include/graphics.h", h)
    def t3(t):
        if "TRAINER_SPRITE(GOLD_GBC" in t:
            return t
        t = insert_before_close(t, "gTrainerFrontPicCoords[]", "".join(
            f"    {{.size = 8, .y_offset = 1}}, // TRAINER_PIC_{p} (GBC)\n" for _, _, p, *_ in PICS))
        t = insert_before_close(t, "gTrainerFrontPicTable[]", "".join(
            f"    TRAINER_SPRITE({p}, gTrainerFrontPic_{s}, 0x800),\n" for _, s, p, *_ in PICS))
        return insert_before_close(t, "gTrainerFrontPicPaletteTable[]", "".join(
            f"    TRAINER_PAL({p}, gTrainerPalette_{s}),\n" for _, s, p, *_ in PICS))
    rw(ROOT / "src/data/trainer_graphics/front_pic_tables.h", t3)
    def an(t):
        if "sAnims_GoldGbc" in t:
            return t
        decls = "".join(f"static const union AnimCmd *const sAnims_{s}[] =\n{{\n    sAnim_GeneralFrame0,\n}};\n\n"
                        for _, s, *_ in PICS)
        t = t.replace("const union AnimCmd *const *const gTrainerFrontAnimsPtrTable[] =",
                      decls + "const union AnimCmd *const *const gTrainerFrontAnimsPtrTable[] =", 1)
        return insert_before_close(t, "gTrainerFrontAnimsPtrTable[]", "".join(
            f"    [TRAINER_PIC_{p}] = sAnims_{s},\n" for _, s, p, *_ in PICS))
    rw(ROOT / "src/data/trainer_graphics/front_pic_anims.h", an)


def ow():
    pics_d = ROOT / "graphics/object_events/pics/people"
    pals_d = ROOT / "graphics/object_events/palettes"
    for b, sym, gfx, rel, tag in OWS:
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
    rw(ROOT / "src/data/object_events/object_event_graphics.h", lambda t: t if "gObjectEventPic_CastElm" in t else t.rstrip() + "\n" + "".join(
        f'const u16 gObjectEventPic_{s}[] = INCBIN_U16("graphics/object_events/pics/people/{b}.4bpp");\n'
        f'const u16 gObjectEventPal_{s}[] = INCBIN_U16("graphics/object_events/palettes/{b}.gbapal");\n'
        for b, s, *_ in OWS))
    rw(ROOT / "src/data/object_events/object_event_pic_tables.h",
       lambda t: t if "sPicTable_CastElm" in t else t.rstrip() + "\n\n" + "\n".join(pic_table(s) for _, s, *_ in OWS))
    def info(t):
        if "gObjectEventGraphicsInfo_CastElm" in t:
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
""" for _, s, g, *_ in OWS)
    rw(ROOT / "src/data/object_events/object_event_graphics_info.h", info)
    def ptr(t):
        if "OBJ_EVENT_GFX_CAST_ELM]" in t:
            return t
        d = "const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_SpaceRocketNose;\n"
        e = "    [OBJ_EVENT_GFX_SPACE_ROCKET_NOSE] = &gObjectEventGraphicsInfo_SpaceRocketNose,\n"
        assert d in t and e in t
        t = t.replace(d, d + "".join(f"const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_{s};\n" for _, s, *_ in OWS), 1)
        return t.replace(e, e + "".join(f"    [OBJ_EVENT_GFX_{g}] = &gObjectEventGraphicsInfo_{s},\n" for _, s, g, *_ in OWS), 1)
    rw(ROOT / "src/data/object_events/object_event_graphics_info_pointers.h", ptr)
    def const(t):
        if "OBJ_EVENT_GFX_CAST_ELM" in t:
            return t
        m = re.search(r"#define NUM_OBJ_EVENT_GFX\s+(\d+)", t)
        n = int(m.group(1))
        defs = "// v3.0 Johto cast art (branch v3-cast-art): Heart & Soul Elm + Silver\n" + "".join(
            f"#define OBJ_EVENT_GFX_{g}{' ' * max(1, 34 - len(g))}{n + i}\n" for i, (_, _, g, *_) in enumerate(OWS))
        return t.replace(m.group(0), defs + f"\n#define NUM_OBJ_EVENT_GFX     {n + len(OWS)}")
    rw(ROOT / "include/constants/event_objects.h", const)
    def mv(t):
        if "OBJ_EVENT_PAL_TAG_CAST_ELM" in t:
            return t
        tags = "".join(f"#define OBJ_EVENT_PAL_TAG_{g} 0x{tag:04X} // own palette, ace hook (Johto cast, HnS art)\n"
                       for _, _, g, _, tag in OWS)
        a = "// Every own-palette tag above sits in [GENGAR, ACE_LAST]; keep ACE_LAST = the highest one.\n#define OBJ_EVENT_PAL_TAG_ACE_LAST OBJ_EVENT_PAL_TAG_SPACE_ROCKET\n"
        assert a in t
        new = (tags + "// REMINDER for future ports: any new own-palette tag must be added ABOVE this line and ACE_LAST moved to the highest tag,\n"
               "// or the object never gets its palette through the ace hook (see the two ACE_LAST range checks below).\n"
               "// Every own-palette tag above sits in [GENGAR, ACE_LAST]; keep ACE_LAST = the highest one.\n"
               f"#define OBJ_EVENT_PAL_TAG_ACE_LAST OBJ_EVENT_PAL_TAG_{OWS[-1][2]}\n")
        t = t.replace(a, new, 1)
        e = "    {gObjectEventPal_SpaceRocket, OBJ_EVENT_PAL_TAG_SPACE_ROCKET},\n"
        assert e in t
        return t.replace(e, e + "".join(f"    {{gObjectEventPal_{s}, OBJ_EVENT_PAL_TAG_{g}}},\n" for _, s, g, *_ in OWS), 1)
    rw(ROOT / "src/event_object_movement.c", mv)


# ---- v3.0 round 2: official HGSS Gold/Silver battle sprites + a derivative Elm front pic (edited from the FR Oak pic) ----
# Credit: official HeartGold/SoulSilver sprites (Game Freak / Nintendo), via Bulbagarden Archives.
HGSS_DIR = Path(os.environ.get("HGSS_DIR", "/private/tmp/claude-501/-Users-jsun-Library-CloudStorage-Dropbox-Claude/"
                                "8057a47b-98a9-4ded-a7e7-bc7717d74870/scratchpad/dl_hgss"))
PICS2 = [  # (file base, sym, PIC suffix, id, note)
    ("gold_hgss", "GoldHgss", "GOLD_HGSS", 169, "official HGSS Ethan sprite"),
    ("silver_hgss", "SilverHgss", "SILVER_HGSS", 170, "official HGSS Silver sprite"),
    ("prof_elm", "ProfElm", "PROF_ELM", 171, "Elm: recoloured/edited from the FR Oak pic"),
]


def hgss_pic(name):
    """80x80 HGSS sprite (frame 1) -> trim -> 64x64 P, idx0 transparent, <=15 colours. Unscaled when it fits, else NEAREST
    (compared against BOX/area: area blends colours and needs a 15-colour re-quantise, which speckles; nearest is cleaner)."""
    im = Image.open(HGSS_DIR / f"Spr_HGSS_{name}.png")
    im.seek(0)
    r = im.convert("RGBA")
    r = r.crop(r.getchannel("A").point(lambda v: 255 if v else 0).getbbox())
    w, h = r.size
    if w > 64 or h > 64:
        s = 64 / max(w, h)
        r = r.resize((max(1, round(w * s)), max(1, round(h * s))), Image.NEAREST)
        w, h = r.size
    cols = sorted({r.getpixel((x, y))[:3] for y in range(h) for x in range(w) if r.getpixel((x, y))[3]})
    assert len(cols) <= 15, (name, len(cols))
    out = Image.new("P", (64, 64), 0)
    flat = [115, 197, 164]
    for c in cols:
        flat += list(c)
    out.putpalette(flat + [0] * (768 - len(flat)))
    m = {c: i + 1 for i, c in enumerate(cols)}
    ox, oy = (64 - w) // 2, 64 - h  # centred, feet on the bottom edge
    for y in range(h):
        for x in range(w):
            px = r.getpixel((x, y))
            if px[3]:
                out.putpixel((x + ox, y + oy), m[px[:3]])
    return out


def elm_pic():
    """Derivative edit of graphics/trainers/front_pics/professor_oak_front_pic.png (same 64x64 pose): brown hair (HnS Elm browns),
    round glasses, light-blue shirt, dark trousers. Oak indices: hair=12/13/10/8 (head) , trousers=8/10/13 (body), shirt=6/7."""
    o = Image.open(ROOT / "graphics/trainers/front_pics/professor_oak_front_pic.png").copy()
    px = o.load()
    for y in range(64):
        for x in range(64):
            i = px[x, y]
            if i == 11:
                px[x, y] = 5          # merge the small grey into the coat-shadow grey, frees slot 11
            elif y < 17 and i in (8, 10):
                px[x, y] = 4          # head: dark hair/brows -> dark brown (slot 4)
            elif y < 17 and i == 13:
                px[x, y] = 11         # head: mid hair -> new mid brown (slot 11)
    # glasses (slot 8 = dark navy): lower rims + sides around both eyes, bridge between; brows form the top
    for x in list(range(31, 35)) + list(range(37, 41)):
        px[x, 13] = 8
    for y in (11, 12):
        for x in (31, 34, 37, 40):
            px[x, y] = 8
    px[35, 11] = 8
    px[36, 11] = 8
    pal = o.getpalette()
    def setc(i, c):
        pal[i * 3:i * 3 + 3] = list(c)
    setc(12, (172, 133, 82))   # hair light  (HnS Elm brown)
    setc(11, (132, 98, 64))    # hair mid
    setc(4, (86, 58, 46))      # hair dark / brows / shoes
    setc(6, (196, 218, 242))   # shirt light blue
    setc(7, (140, 172, 214))   # shirt shade
    setc(8, (40, 44, 66))      # glasses + trousers dark
    setc(10, (62, 70, 100))    # trousers
    setc(13, (84, 96, 132))    # trousers light
    o.putpalette(pal)
    return o


def pics2():
    fp = ROOT / "graphics/trainers/front_pics"
    pd = ROOT / "graphics/trainers/palettes"
    imgs = {"gold_hgss": hgss_pic("Ethan"), "silver_hgss": hgss_pic("Silver"), "prof_elm": elm_pic()}
    for base, *_ in PICS2:
        imgs[base].save(fp / f"{base}_front_pic.png")
        write_pal(fp / f"{base}_front_pic.png", pd / f"{base}.pal")
    def c(t):
        if "TRAINER_PIC_GOLD_HGSS" in t:
            return t
        a = "#define TRAINER_PIC_SILVER_GBC                      168 // Crystal Legacy GBC art (OPTION, unused until chosen)\n"
        assert a in t
        return t.replace(a, a + "".join(f"#define TRAINER_PIC_{p}                      {i} // v3 Johto cast: {n}\n" for _, _, p, i, n in PICS2), 1)
    rw(ROOT / "include/constants/trainers.h", c)
    def g(t):
        if "gTrainerFrontPic_GoldHgss" in t:
            return t
        a = 'const u32 gTrainerPalette_SilverGbc[] = INCBIN_U32("graphics/trainers/palettes/silver_gbc.gbapal.lz");\n'
        assert a in t
        inc = "\n// v3 Johto cast round 2: official HGSS Gold/Silver + derivative Elm\n" + "\n".join(
            f'const u32 gTrainerFrontPic_{s}[] = INCBIN_U32("graphics/trainers/front_pics/{b}_front_pic.4bpp.lz");\n'
            f'const u32 gTrainerPalette_{s}[] = INCBIN_U32("graphics/trainers/palettes/{b}.gbapal.lz");'
            for b, s, *_ in PICS2) + "\n"
        return t.replace(a, a + inc, 1)
    rw(ROOT / "src/data/graphics/trainers.h", g)
    def h(t):
        if "gTrainerFrontPic_GoldHgss" in t:
            return t
        a = "extern const u32 gTrainerFrontPic_SilverGbc[];\n"
        b = "extern const u32 gTrainerPalette_SilverGbc[];\n"
        assert a in t and b in t
        t = t.replace(a, a + "".join(f"extern const u32 gTrainerFrontPic_{s}[];\n" for _, s, *_ in PICS2), 1)
        return t.replace(b, b + "".join(f"extern const u32 gTrainerPalette_{s}[];\n" for _, s, *_ in PICS2), 1)
    rw(ROOT / "include/graphics.h", h)
    def t3(t):
        if "TRAINER_SPRITE(GOLD_HGSS" in t:
            return t
        t = insert_before_close(t, "gTrainerFrontPicCoords[]", "".join(
            f"    {{.size = 8, .y_offset = 1}}, // TRAINER_PIC_{p}\n" for _, _, p, *_ in PICS2))
        t = insert_before_close(t, "gTrainerFrontPicTable[]", "".join(
            f"    TRAINER_SPRITE({p}, gTrainerFrontPic_{s}, 0x800),\n" for _, s, p, *_ in PICS2))
        return insert_before_close(t, "gTrainerFrontPicPaletteTable[]", "".join(
            f"    TRAINER_PAL({p}, gTrainerPalette_{s}),\n" for _, s, p, *_ in PICS2))
    rw(ROOT / "src/data/trainer_graphics/front_pic_tables.h", t3)
    def an(t):
        if "sAnims_GoldHgss" in t:
            return t
        decls = "".join(f"static const union AnimCmd *const sAnims_{s}[] =\n{{\n    sAnim_GeneralFrame0,\n}};\n\n"
                        for _, s, *_ in PICS2)
        t = t.replace("const union AnimCmd *const *const gTrainerFrontAnimsPtrTable[] =",
                      decls + "const union AnimCmd *const *const gTrainerFrontAnimsPtrTable[] =", 1)
        return insert_before_close(t, "gTrainerFrontAnimsPtrTable[]", "".join(
            f"    [TRAINER_PIC_{p}] = sAnims_{s},\n" for _, s, p, *_ in PICS2))
    rw(ROOT / "src/data/trainer_graphics/front_pic_anims.h", an)


if __name__ == "__main__":
    pics()
    pics2()
    ow()
    print("ok")
