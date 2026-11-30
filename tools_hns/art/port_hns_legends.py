#!/usr/bin/env python3
"""Port HnS overworld sheets for Suicune/Raikou/Entei/Celebi (32x32) and Ho-Oh/Lugia (64x64).
HnS sheets are six frames in idle/walk pairs (S, N, W) = this repo's sAnimTable_FollowerPokemon layout.
Keeps the OBJ_EVENT_GFX_* ids. Own palettes via the ace hook. Always writes JASC .pal. Idempotent.
Run from the worktree root with python3 -B."""
import re, shutil
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent.parent
HNS = ROOT.parent / "pokemonHnS/graphics/object_events/pics/pokemon"
PICS = ROOT / "graphics/object_events/pics/pokemon"
PALS = ROOT / "graphics/object_events/palettes"
# base, Camel symbol, tag suffix, frame px, tag value
L = [("suicune", "Suicune", "SUICUNE", 32, 0x1167),
     ("raikou", "Raikou", "RAIKOU", 32, 0x1168),
     ("entei", "Entei", "ENTEI", 32, 0x1169),
     ("celebi", "Celebi", "CELEBI", 32, 0x116A),
     ("ho_oh", "HoOh", "HO_OH", 64, 0x116B),
     ("lugia", "Lugia", "LUGIA", 64, 0x116C)]


def write_pal(png, pal_path):
    p = Image.open(png).getpalette() or []
    p += [0] * (48 - len(p))
    out = ["JASC-PAL", "0100", "16"] + [f"{p[i*3]} {p[i*3+1]} {p[i*3+2]}" for i in range(16)]
    pal_path.write_text("\n".join(out) + "\n")


def rw(path, fn):
    t = path.read_text(); n = fn(t)
    if n != t:
        path.write_text(n)


for b, s, g, px, tag in L:
    src = HNS / f"{b}.png"
    im = Image.open(src)
    assert im.size == (px * 6, px) and im.mode == "P", (b, im.size)
    shutil.copyfile(src, PICS / f"{b}.png")
    write_pal(src, PALS / f"{b}.pal")

# spritesheet rules
def rules(t):
    for b, s, g, px, tag in L:
        w = px // 8
        r = f"$(OBJEVENTGFXDIR)/pokemon/{b}.4bpp: %.4bpp: %.png\n\t$(GFX) $< $@ -mwidth {w} -mheight {w}\n"
        pat = re.compile(r"\$\(OBJEVENTGFXDIR\)/pokemon/%s\.4bpp: %%\.4bpp: %%\.png\n\t[^\n]*\n" % b)
        if pat.search(t):
            t = pat.sub(lambda m: r, t, 1)
        else:
            t = t.rstrip("\n") + "\n\n" + r
    return t
rw(ROOT / "spritesheet_rules.mk", rules)

# palette INCBINs
def inc(t):
    for b, s, g, px, tag in L:
        if f"gObjectEventPal_{s}[]" not in t:
            a = f'const u16 gObjectEventPic_{s}[] = INCBIN_U16("graphics/object_events/pics/pokemon/{b}.4bpp");\n'
            assert a in t, a
            t = t.replace(a, a + f'const u16 gObjectEventPal_{s}[] = INCBIN_U16("graphics/object_events/palettes/{b}.gbapal");\n', 1)
    return t
rw(ROOT / "src/data/object_events/object_event_graphics.h", inc)

# pic tables
def pt(t):
    for b, s, g, px, tag in L:
        n = px // 8
        pat = re.compile(r"static const struct SpriteFrameImage sPicTable_%s\[\] = \{.*?\n\};\n" % s, re.S)
        body = "".join(f"    overworld_frame(gObjectEventPic_{s}, {n}, {n}, {i}),\n" for i in range(6))
        new = f"static const struct SpriteFrameImage sPicTable_{s}[] = {{\n{body}}};\n"
        assert pat.search(t), s
        t = pat.sub(lambda m: new, t, 1)
    return t
rw(ROOT / "src/data/object_events/object_event_pic_tables.h", pt)

# graphics info
def gi(t):
    for b, s, g, px, tag in L:
        pat = re.compile(r"const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_%s = \{.*?\n\};\n" % s, re.S)
        new = f"""const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_{s} = {{
    .tileTag = TAG_NONE,
    .paletteTag = OBJ_EVENT_PAL_TAG_LEG_{g},
    .reflectionPaletteTag = OBJ_EVENT_PAL_TAG_NONE,
    .size = {px * px // 2},
    .width = {px},
    .height = {px},
    .paletteSlot = PALSLOT_NPC_1,
    .shadowSize = SHADOW_SIZE_{'L' if px == 64 else 'M'},
    .inanimate = FALSE,
    .disableReflectionPaletteLoad = FALSE,
    .tracks = TRACKS_FOOT,
    .oam = &gObjectEventBaseOam_{px}x{px},
    .subspriteTables = gObjectEventSpriteOamTables_{px}x{px},
    .anims = sAnimTable_FollowerPokemon,
    .images = sPicTable_{s},
    .affineAnims = gDummySpriteAffineAnimTable,
}};
"""
        assert pat.search(t), s
        t = pat.sub(lambda m: new, t, 1)
    return t
rw(ROOT / "src/data/object_events/object_event_graphics_info.h", gi)

# palette tags + table
def mv(t):
    if "OBJ_EVENT_PAL_TAG_LEG_SUICUNE" in t:
        return t
    tags = "".join(f"#define OBJ_EVENT_PAL_TAG_LEG_{g} 0x{tag:04X} // own palette, ace hook (HnS art port)\n"
                   for b, s, g, px, tag in L)
    a = "#define OBJ_EVENT_PAL_TAG_ACE_LAST OBJ_EVENT_PAL_TAG_KIMONO_GIRL\n"
    assert a in t
    t = t.replace(a, tags + "#define OBJ_EVENT_PAL_TAG_ACE_LAST OBJ_EVENT_PAL_TAG_LEG_LUGIA\n", 1)
    e = "    {gObjectEventPal_KimonoGirl, OBJ_EVENT_PAL_TAG_KIMONO_GIRL},\n"
    assert e in t
    return t.replace(e, e + "".join(f"    {{gObjectEventPal_{s}, OBJ_EVENT_PAL_TAG_LEG_{g}}},\n" for b, s, g, px, tag in L), 1)
rw(ROOT / "src/event_object_movement.c", mv)
print("ok")
