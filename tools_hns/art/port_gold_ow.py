#!/usr/bin/env python3
"""v3.0 Gold overworld sprite: Standard walking frames of "Ethan (FR/LG-Style)" by FourLeafSunny (The Spriters Resource asset 487434).
Run from the worktree root with python3 -B. Idempotent. Extracts the 3 columns (S, N, W) x 4 rows (idle, walk1, idle, walk2) of the
Standard panel and packs FireRed's 9-frame layout (S idle, N idle, W idle, S walk1/2, N walk1/2, W walk1/2); east is the engine's flip."""
import os, sys
from pathlib import Path
from PIL import Image
sys.path.insert(0, str(Path(__file__).resolve().parent))
from port_hns_art import write_pal, rw, pic_table, ROOT

SRC = Path(os.environ.get("ETHAN_SHEET", "/private/tmp/claude-501/-Users-jsun-Library-CloudStorage-Dropbox-Claude/"
           "8057a47b-98a9-4ded-a7e7-bc7717d74870/scratchpad/dl_ethan/Ethan_FRLG_FourLeafSunny.png"))
XS = [5, 23, 41]          # S, N, W columns of the Standard panel
YS = [29, 62, 95, 128]    # rows: idle, walk1, idle, walk2 (16x32 cells)
BG = (123, 200, 161)
B, SYM, GFX, TAG = "cast_gold", "CastGold", "CAST_GOLD", 0x1176


def sheet():
    im = Image.open(SRC).convert("RGB")
    cell = lambda c, r: im.crop((XS[c], YS[r], XS[c] + 16, YS[r] + 32))
    frames = [cell(0, 0), cell(1, 0), cell(2, 0), cell(0, 1), cell(0, 3), cell(1, 1), cell(1, 3), cell(2, 1), cell(2, 3)]
    cols = sorted({p for f in frames for p in f.getdata()} - {BG})
    assert len(cols) <= 15, len(cols)
    pal = [BG] + cols
    out = Image.new("P", (144, 32), 0)
    flat = [v for c in pal for v in c]
    out.putpalette(flat + [0] * (768 - len(flat)))
    m = {c: i for i, c in enumerate(pal)}
    for n, f in enumerate(frames):
        for y in range(32):
            for x in range(16):
                out.putpixel((n * 16 + x, y), m[f.getpixel((x, y))])
    return out


def main():
    out = sheet()
    pics_d = ROOT / "graphics/object_events/pics/people"
    out.save(pics_d / f"{B}.png")
    write_pal(pics_d / f"{B}.png", ROOT / f"graphics/object_events/palettes/{B}.pal")

    def rules(t):
        r = f"$(OBJEVENTGFXDIR)/people/{B}.4bpp"
        return t if r in t else t.rstrip("\n") + f"\n\n{r}: %.4bpp: %.png\n\t$(GFX) $< $@ -mwidth 2 -mheight 4\n"
    rw(ROOT / "spritesheet_rules.mk", rules)
    rw(ROOT / "src/data/object_events/object_event_graphics.h", lambda t: t if f"gObjectEventPic_{SYM}" in t else t.rstrip() + "\n" +
       f'const u16 gObjectEventPic_{SYM}[] = INCBIN_U16("graphics/object_events/pics/people/{B}.4bpp");\n'
       f'const u16 gObjectEventPal_{SYM}[] = INCBIN_U16("graphics/object_events/palettes/{B}.gbapal");\n')
    rw(ROOT / "src/data/object_events/object_event_pic_tables.h",
       lambda t: t if f"sPicTable_{SYM}" in t else t.rstrip() + "\n\n" + pic_table(SYM))
    rw(ROOT / "src/data/object_events/object_event_graphics_info.h", lambda t: t if f"gObjectEventGraphicsInfo_{SYM}" in t else
       t.rstrip() + f"""

const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_{SYM} = {{
    .tileTag = TAG_NONE,
    .paletteTag = OBJ_EVENT_PAL_TAG_{GFX},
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
    .images = sPicTable_{SYM},
    .affineAnims = gDummySpriteAffineAnimTable,
}};
""")

    def ptr(t):
        if f"OBJ_EVENT_GFX_{GFX}]" in t:
            return t
        d = "const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_CastSilver;\n"
        e = "    [OBJ_EVENT_GFX_CAST_SILVER] = &gObjectEventGraphicsInfo_CastSilver,\n"
        assert d in t and e in t
        t = t.replace(d, d + f"const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_{SYM};\n", 1)
        return t.replace(e, e + f"    [OBJ_EVENT_GFX_{GFX}] = &gObjectEventGraphicsInfo_{SYM},\n", 1)
    rw(ROOT / "src/data/object_events/object_event_graphics_info_pointers.h", ptr)

    def const(t):
        if f"OBJ_EVENT_GFX_{GFX}" in t:
            return t
        a = "#define OBJ_EVENT_GFX_CAST_SILVER                       216\n"
        assert a in t and "#define NUM_OBJ_EVENT_GFX     217" in t
        t = t.replace(a, a + f"#define OBJ_EVENT_GFX_{GFX}                         217 // Ethan (FR/LG-Style) by FourLeafSunny\n", 1)
        return t.replace("#define NUM_OBJ_EVENT_GFX     217", "#define NUM_OBJ_EVENT_GFX     218")
    rw(ROOT / "include/constants/event_objects.h", const)

    def mv(t):
        if f"OBJ_EVENT_PAL_TAG_{GFX}" in t:
            return t
        a = "#define OBJ_EVENT_PAL_TAG_CAST_SILVER 0x1175 // own palette, ace hook (Johto cast, HnS art)\n"
        assert a in t
        t = t.replace(a, a + f"#define OBJ_EVENT_PAL_TAG_{GFX} 0x{TAG:04X} // own palette, ace hook (Johto cast, Ethan FR/LG-style art)\n", 1)
        t = t.replace("#define OBJ_EVENT_PAL_TAG_ACE_LAST OBJ_EVENT_PAL_TAG_CAST_SILVER", f"#define OBJ_EVENT_PAL_TAG_ACE_LAST OBJ_EVENT_PAL_TAG_{GFX}", 1)
        e = "    {gObjectEventPal_CastSilver, OBJ_EVENT_PAL_TAG_CAST_SILVER},\n"
        assert e in t
        return t.replace(e, e + f"    {{gObjectEventPal_{SYM}, OBJ_EVENT_PAL_TAG_{GFX}}},\n", 1)
    rw(ROOT / "src/event_object_movement.c", mv)

    rw(ROOT / "data/maps/AzaleaTown/map.json", lambda t: t.replace(
        '"local_id": "LOCALID_CAST_GOLD",\n      "graphics_id": "OBJ_EVENT_GFX_YOUNGSTER"',
        f'"local_id": "LOCALID_CAST_GOLD",\n      "graphics_id": "OBJ_EVENT_GFX_{GFX}"', 1))


main()
