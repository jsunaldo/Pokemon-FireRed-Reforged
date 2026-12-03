#!/usr/bin/env python3
"""hr1: static Pokemon / doll / Vigoroth object graphics for the restored Hoenn NPCs. Run once from the worktree root.
Species NPCs reuse the following-Pokemon sheets (pokemon_follow/*.png, sFollowerFrames_*, sFollowerPal_*) with a compile-time
palette tag each; the Vigoroth movers and the Poke Dolls are Emerald Legacy art (graphics/object_events/pics/{pokemon,dolls})."""
import os, re, shutil
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
EL = "/Users/jsun/Library/CloudStorage/Dropbox/Claude/FireRed Legacy/Pokemon_Emerald_Legacy"
def rd(p): return open(os.path.join(ROOT, p), encoding="utf-8").read()
def wr(p, s): open(os.path.join(ROOT, p), "w", encoding="utf-8").write(s)

SPECIES = ["ZIGZAGOON", "SKITTY", "AZUMARILL", "AZURILL", "WINGULL", "KECLEON", "POOCHYENA"]
DOLLS = ["SKITTY", "SWABLU", "PICHU", "TREECKO", "TORCHIC", "MUDKIP", "PIKACHU"]
# (const suffix, camel, kind)
ITEMS = [(s, s.capitalize(), "mon") for s in SPECIES] + [(d + "_DOLL", d.capitalize() + "Doll", "doll") for d in DOLLS] \
    + [("VIGOROTH_BOX", "VigorothBox", "vig"), ("VIGOROTH_AWAY", "VigorothAway", "vig")]
FIRST_GFX = 219
FIRST_TAG = 0x1177

# --- art
for d in DOLLS:
    src = "%s/graphics/object_events/pics/dolls/%s_doll.png" % (EL, d.lower())
    dst = "graphics/object_events/pics/misc/hrp_%s_doll.png" % d.lower()
    shutil.copy(src, os.path.join(ROOT, dst))
    im = Image.open(src); pal = im.getpalette()[:48]
    wr("graphics/object_events/palettes/hrp_%s_doll.pal" % d.lower(),
       "JASC-PAL\r\n0100\r\n16\r\n" + "".join("%d %d %d\r\n" % tuple(pal[i*3:i*3+3]) for i in range(16)))
shutil.copy("%s/graphics/object_events/pics/pokemon/vigoroth.png" % EL, os.path.join(ROOT, "graphics/object_events/pics/misc/hrp_vigoroth.png"))
shutil.copy("%s/graphics/object_events/palettes/vigoroth.pal" % EL, os.path.join(ROOT, "graphics/object_events/palettes/hrp_vigoroth.pal"))

# --- constants
c = rd("include/constants/event_objects.h")
defs = "".join("#define OBJ_EVENT_GFX_HRP_%-24s %d\n" % (s, FIRST_GFX + i) for i, (s, _, _) in enumerate(ITEMS))
c = c.replace("#define OBJ_EVENT_GFX_TRICK_HOUSE_STATUE                218\n",
              "#define OBJ_EVENT_GFX_TRICK_HOUSE_STATUE                218\n\n// v3.0 Hoenn restore (hr1): static Pokemon NPCs (following-Pokemon art), Vigoroth movers and Poke Dolls (Emerald Legacy art)\n" + defs)
c = c.replace("#define NUM_OBJ_EVENT_GFX     219", "#define NUM_OBJ_EVENT_GFX     %d" % (FIRST_GFX + len(ITEMS)))
wr("include/constants/event_objects.h", c)

# --- pointers
p = rd("src/data/object_events/object_event_graphics_info_pointers.h")
fw = "".join("extern const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_Hrp%s;\n" % cm for _, cm, _ in ITEMS)
tb = "".join("    [OBJ_EVENT_GFX_HRP_%s] = &gObjectEventGraphicsInfo_Hrp%s,\n" % (s, cm) for s, cm, _ in ITEMS)
p = p.replace("const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_TrickHouseStatue;\n",
              "const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_TrickHouseStatue;\n" + fw, 1)
p = p.replace("    [OBJ_EVENT_GFX_TRICK_HOUSE_STATUE] = &gObjectEventGraphicsInfo_TrickHouseStatue,\n",
              "    [OBJ_EVENT_GFX_TRICK_HOUSE_STATUE] = &gObjectEventGraphicsInfo_TrickHouseStatue,\n" + tb, 1)
wr("src/data/object_events/object_event_graphics_info_pointers.h", p)

# --- pics + pals (INCBIN)
g = rd("src/data/object_events/object_event_graphics.h")
add = "\n// v3.0 Hoenn restore (hr1)\n"
for d in DOLLS:
    add += 'const u32 gObjectEventPic_Hrp%sDoll[] = INCBIN_U32("graphics/object_events/pics/misc/hrp_%s_doll.4bpp");\n' % (d.capitalize(), d.lower())
    add += 'const u16 gObjectEventPal_Hrp%sDoll[] = INCBIN_U16("graphics/object_events/palettes/hrp_%s_doll.gbapal");\n' % (d.capitalize(), d.lower())
add += 'const u32 gObjectEventPic_HrpVigoroth[] = INCBIN_U32("graphics/object_events/pics/misc/hrp_vigoroth.4bpp");\n'
add += 'const u16 gObjectEventPal_HrpVigoroth[] = INCBIN_U16("graphics/object_events/palettes/hrp_vigoroth.gbapal");\n'
wr("src/data/object_events/object_event_graphics.h", g.rstrip("\n") + "\n" + add)

# --- pic tables
t = rd("src/data/object_events/object_event_pic_tables.h")
add = "\n// v3.0 Hoenn restore (hr1)\n"
for d in DOLLS:
    add += "static const struct SpriteFrameImage sPicTable_Hrp%sDoll[] = {\n    obj_frame_tiles(gObjectEventPic_Hrp%sDoll),\n};\n\n" % (d.capitalize(), d.capitalize())
def vig(name, frames):
    return "static const struct SpriteFrameImage sPicTable_Hrp%s[] = {\n%s};\n\n" % (name, "".join("    overworld_frame(gObjectEventPic_HrpVigoroth, 4, 4, %d),\n" % f for f in frames))
add += vig("VigorothBox", [0, 0, 0, 1, 2, 1, 2, 1, 2]) + vig("VigorothAway", [3, 3, 3, 4, 4, 4, 4, 4, 4])
wr("src/data/object_events/object_event_pic_tables.h", t.rstrip("\n") + "\n" + add)

# --- graphics info (after follower_pokemon.h, so sFollowerFrames_* are visible)
tags = {}
for i, (s, cm, k) in enumerate(ITEMS):
    tags[s] = FIRST_TAG + i
gi = rd("src/data/object_events/object_event_graphics_info.h")
add = "\n// v3.0 Hoenn restore (hr1)\n"
for s, cm, k in ITEMS:
    tag = "OBJ_EVENT_PAL_TAG_HRP_" + s
    if k == "mon":
        body = ("    .size = 512,\n    .width = 32,\n    .height = 32,\n    .paletteSlot = PALSLOT_NPC_1,\n    .shadowSize = SHADOW_SIZE_M,\n    .inanimate = FALSE,\n"
                "    .disableReflectionPaletteLoad = FALSE,\n    .tracks = TRACKS_FOOT,\n    .oam = &gObjectEventBaseOam_32x32,\n"
                "    .subspriteTables = gObjectEventSpriteOamTables_32x32,\n    .anims = sAnimTable_FollowerPokemon,\n    .images = sFollowerFrames_%s,\n" % cm)
    elif k == "doll":
        body = ("    .size = 128,\n    .width = 16,\n    .height = 16,\n    .paletteSlot = PALSLOT_NPC_1,\n    .shadowSize = SHADOW_SIZE_S,\n    .inanimate = TRUE,\n"
                "    .disableReflectionPaletteLoad = FALSE,\n    .tracks = TRACKS_NONE,\n    .oam = &gObjectEventBaseOam_16x16,\n"
                "    .subspriteTables = gObjectEventSpriteOamTables_16x16,\n    .anims = sAnimTable_Inanimate,\n    .images = sPicTable_Hrp%s,\n" % cm)
    else:
        body = ("    .size = 512,\n    .width = 32,\n    .height = 32,\n    .paletteSlot = PALSLOT_NPC_1,\n    .shadowSize = SHADOW_SIZE_M,\n    .inanimate = FALSE,\n"
                "    .disableReflectionPaletteLoad = FALSE,\n    .tracks = TRACKS_FOOT,\n    .oam = &gObjectEventBaseOam_32x32,\n"
                "    .subspriteTables = gObjectEventSpriteOamTables_32x32,\n    .anims = sAnimTable_Standard,\n    .images = sPicTable_Hrp%s,\n" % cm)
    add += "const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_Hrp%s = {\n    .tileTag = TAG_NONE,\n    .paletteTag = %s,\n    .reflectionPaletteTag = OBJ_EVENT_PAL_TAG_NONE,\n%s    .affineAnims = gDummySpriteAffineAnimTable,\n};\n" % (cm, tag, body)
wr("src/data/object_events/object_event_graphics_info.h", gi.rstrip("\n") + "\n" + add)

# --- movement.c: tags, ACE_LAST, palette table
m = rd("src/event_object_movement.c")
tagdefs = "".join("#define OBJ_EVENT_PAL_TAG_HRP_%s 0x%04X // own palette, ace hook (hr1 Hoenn restore)\n" % (s, tags[s]) for s, _, _ in ITEMS)
anchor = "#define OBJ_EVENT_PAL_TAG_CAST_GOLD 0x1176 // own palette, ace hook (Johto cast, Ethan FR/LG-style art)\n"
assert anchor in m
m = m.replace(anchor, anchor + tagdefs)
m = m.replace("#define OBJ_EVENT_PAL_TAG_ACE_LAST OBJ_EVENT_PAL_TAG_CAST_GOLD", "#define OBJ_EVENT_PAL_TAG_ACE_LAST OBJ_EVENT_PAL_TAG_HRP_%s" % ITEMS[-1][0])
rows = ""
for s, cm, k in ITEMS:
    pal = {"mon": "sFollowerPal_%s" % cm, "doll": "gObjectEventPal_Hrp%s" % cm.replace("Doll", "") + "Doll", "vig": "gObjectEventPal_HrpVigoroth"}[k]
    rows += "    {%s, OBJ_EVENT_PAL_TAG_HRP_%s},\n" % (pal, s)
anchor2 = "    {gObjectEventPal_CastGold, OBJ_EVENT_PAL_TAG_CAST_GOLD},\n"
assert anchor2 in m
m = m.replace(anchor2, anchor2 + rows)
wr("src/event_object_movement.c", m)

# --- make rule for the Vigoroth sheet (32x32 frames)
r = rd("spritesheet_rules.mk")
r = r.rstrip("\n") + "\n\n$(OBJEVENTGFXDIR)/misc/hrp_vigoroth.4bpp: %.4bpp: %.png\n\t$(GFX) $< $@ -mwidth 4 -mheight 4\n"
wr("spritesheet_rules.mk", r)
print("ok", FIRST_GFX, FIRST_GFX + len(ITEMS) - 1, hex(FIRST_TAG), hex(FIRST_TAG + len(ITEMS) - 1))
