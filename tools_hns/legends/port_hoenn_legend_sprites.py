#!/usr/bin/env python3
"""Hoenn legendary overworld sprites from HnS (same method as tools_hns/art/port_hns_legends.py).
Kyogre / Groudon / Rayquaza: 64x64 (6 frames, 384x64).  Regirock / Regice / Registeel / Latias / Latios: 32x32 (192x32).
Keeps the existing OBJ_EVENT_GFX_* ids and the existing own-palette tags 0x1141-0x1148 (already inside the ace hook range).
Anim table sAnimTable_LegendPokemon (4-step walk cycles).  Always writes JASC .pal.  Idempotent.  Run from the worktree root."""
import re, shutil
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent.parent
HNS = ROOT.parent / "pokemonHnS/graphics/object_events/pics/pokemon"
PICS = ROOT / "graphics/object_events/pics/pokemon"
PALS = ROOT / "graphics/object_events/palettes"
L = [("kyogre", "Kyogre", "KYOGRE", 64), ("groudon", "Groudon", "GROUDON", 64), ("rayquaza", "Rayquaza", "RAYQUAZA", 64),
     ("regirock", "Regirock", "REGIROCK", 32), ("regice", "Regice", "REGICE", 32), ("registeel", "Registeel", "REGISTEEL", 32),
     ("latias", "Latias", "LATIAS", 32), ("latios", "Latios", "LATIOS", 32)]


def write_pal(png, pal_path):
    p = Image.open(png).getpalette() or []
    p += [0] * (48 - len(p))
    pal_path.write_text("\n".join(["JASC-PAL", "0100", "16"] + [f"{p[i*3]} {p[i*3+1]} {p[i*3+2]}" for i in range(16)]) + "\n")


def rw(path, fn):
    t = path.read_text(); n = fn(t)
    if n != t:
        path.write_text(n)


for b, s, g, px in L:
    src = HNS / f"{b}.png"
    im = Image.open(src)
    assert im.size == (px * 6, px) and im.mode == "P", (b, im.size)
    shutil.copyfile(src, PICS / f"{b}.png")
    write_pal(src, PALS / f"{b}.pal")


def rules(t):
    for b, s, g, px in L:
        w = px // 8
        r = f"$(OBJEVENTGFXDIR)/pokemon/{b}.4bpp: %.4bpp: %.png\n\t$(GFX) $< $@ -mwidth {w} -mheight {w}\n"
        pat = re.compile(r"\$\(OBJEVENTGFXDIR\)/pokemon/%s\.4bpp: %%\.4bpp: %%\.png\n\t[^\n]*\n" % b)
        t = pat.sub(lambda m: r, t, 1) if pat.search(t) else t.rstrip("\n") + "\n\n" + r
    return t
rw(ROOT / "spritesheet_rules.mk", rules)


def pt(t):
    for b, s, g, px in L:
        n = px // 8
        pat = re.compile(r"static const struct SpriteFrameImage sPicTable_%s\[\] = \{.*?\n\};\n" % s, re.S)
        body = "".join(f"    overworld_frame(gObjectEventPic_{s}, {n}, {n}, {i}),\n" for i in range(6))
        assert pat.search(t), s
        t = pat.sub(lambda m: f"static const struct SpriteFrameImage sPicTable_{s}[] = {{\n{body}}};\n", t, 1)
    return t
rw(ROOT / "src/data/object_events/object_event_pic_tables.h", pt)


def gi(t):
    for b, s, g, px in L:
        pat = re.compile(r"const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_%s = \{.*?\n\};\n" % s, re.S)
        new = f"""const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_{s} = {{
    .tileTag = TAG_NONE,
    .paletteTag = OBJ_EVENT_PAL_TAG_{g},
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
    .anims = sAnimTable_LegendPokemon,
    .images = sPicTable_{s},
    .affineAnims = gDummySpriteAffineAnimTable,
}};
"""
        assert pat.search(t), s
        t = pat.sub(lambda m: new, t, 1)
    return t
rw(ROOT / "src/data/object_events/object_event_graphics_info.h", gi)

# Rayquaza's palette entry pointed at the follower palette; use the ported sheet's own palette
rw(ROOT / "src/event_object_movement.c", lambda t: t.replace("{sFollowerPal_Rayquaza, OBJ_EVENT_PAL_TAG_RAYQUAZA}", "{gObjectEventPal_Rayquaza, OBJ_EVENT_PAL_TAG_RAYQUAZA}"))
print("ok")
