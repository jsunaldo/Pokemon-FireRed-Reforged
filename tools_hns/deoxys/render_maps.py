#!/usr/bin/env python3
"""Render every FireRed Legacy map to a PNG for the Compendium's Locations tab.

Composites each map from its blockdata + primary/secondary tilesets exactly like
the GBA: metatile -> 8 tiles (4 bottom layer, 4 top layer), each tile carrying a
palette (0-6 primary, 7-15 secondary) and h/v flip. Then overlays the actual
in-game overworld sprites for trainers and items (real trainer sprites, the real
Poke Ball for visible items, a grayed Poke Ball for hidden items). Outputs
docs/maps/<map>.png.
"""
import json, re, struct, sys
from pathlib import Path
from PIL import Image, ImageDraw

FR = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parent / "renders"
NUM_TILES_PRIMARY = 640
NUM_METATILES_PRIMARY = 640
_cache = {}


# ---------------------------------------------------------------- tilesets ----
def mangle(name):
    s = re.sub(r"([A-Z]+)([A-Z][a-z])", r"\1_\2", name)   # SSAnne -> SS_Anne
    s = re.sub(r"([a-z0-9])([A-Z])", r"\1_\2", s)          # ViridianCity -> Viridian_City
    s = re.sub(r"([a-zA-Z])(\d)", r"\1_\2", s)             # Building2 -> Building_2
    return s.lower()


def tileset_dir(name, is_primary):
    return FR / "data/tilesets" / ("primary" if is_primary else "secondary") / mangle(name)


_REDIR = None
def redirects():
    """gTileset -> (tiles_source, palettes_source). Most tilesets own their
    graphics; some (e.g. SilphCo) share another tileset's tiles+palettes."""
    global _REDIR
    if _REDIR is None:
        _REDIR = {}
        h = (FR / "src/data/tilesets/headers.h").read_text()
        for m in re.finditer(r"const struct Tileset (gTileset_\w+) =\s*\{(.*?)\};", h, re.S):
            own = m.group(1).replace("gTileset_", "")
            t = re.search(r"\.tiles = gTilesetTiles_(\w+)", m.group(2))
            p = re.search(r"\.palettes = gTilesetPalettes_(\w+)", m.group(2))
            _REDIR[own] = (t.group(1) if t else own, p.group(1) if p else own)
    return _REDIR


def load_pal(path):
    lines = path.read_text().splitlines()[3:]
    pal = []
    for ln in lines[:16]:
        r, g, b = (int(x) for x in ln.split())
        pal.append((r, g, b))
    while len(pal) < 16:
        pal.append((0, 0, 0))
    return pal


def load_tileset(gname, is_primary):
    key = (gname, is_primary)
    if key in _cache:
        return _cache[key]
    own = gname.replace("gTileset_", "")
    tiles_src, pals_src = redirects().get(own, (own, own))
    img = Image.open(tileset_dir(tiles_src, is_primary) / "tiles.png").convert("P")
    px = img.load()
    W = img.width
    ntiles = (img.width // 8) * (img.height // 8)
    tiles = []                       # tiles[i] = 8x8 list of palette indices
    for t in range(ntiles):
        col, row = (t % (W // 8)) * 8, (t // (W // 8)) * 8
        tiles.append([[px[col + x, row + y] for x in range(8)] for y in range(8)])
    mown = own if (tileset_dir(own, is_primary) / "metatiles.bin").exists() else tiles_src
    meta = (tileset_dir(mown, is_primary) / "metatiles.bin").read_bytes()
    ap = tileset_dir(mown, is_primary) / "metatile_attributes.bin"
    ab = ap.read_bytes() if ap.exists() else b""
    attrs = struct.unpack(f"<{len(ab)//4}I", ab[:len(ab) // 4 * 4]) if ab else ()
    pals = {}
    for f in (tileset_dir(pals_src, is_primary) / "palettes").glob("*.pal"):
        pals[int(f.stem)] = load_pal(f)
    _cache[key] = (tiles, meta, pals, attrs)
    return _cache[key]


# tiles where wild Pokémon appear — used to tint the terrain-highlight overlays
GRASS_BEHAVIORS = {0x02, 0x03}
WATER_BEHAVIORS = set(range(0x10, 0x20)) | {0x22}


def terrain_overlays(mapname, W, H, blocks, pattrs, sattrs):
    """Emit <map>.grass.png / <map>.water.png tinting the tiles where land /
    water wild encounters occur, so the Compendium can highlight them on hover."""
    def behavior(mid):
        if mid < NUM_METATILES_PRIMARY:
            return (pattrs[mid] & 0x1FF) if mid < len(pattrs) else 0
        j = mid - NUM_METATILES_PRIMARY
        return (sattrs[j] & 0x1FF) if j < len(sattrs) else 0

    grass = Image.new("RGBA", (W * 16, H * 16), (0, 0, 0, 0))
    water = Image.new("RGBA", (W * 16, H * 16), (0, 0, 0, 0))
    gd, wd = ImageDraw.Draw(grass), ImageDraw.Draw(water)
    ng = nw = 0
    for by in range(H):
        for bx in range(W):
            b = behavior(blocks[by * W + bx] & 0x3FF)
            box = [bx * 16, by * 16, bx * 16 + 15, by * 16 + 15]
            if b in GRASS_BEHAVIORS:
                gd.rectangle(box, fill=(120, 232, 74, 150)); ng += 1
            elif b in WATER_BEHAVIORS:
                wd.rectangle(box, fill=(56, 150, 250, 150)); nw += 1
    if ng:
        grass.save(OUT / f"{mapname}.grass.png")
    if nw:
        water.save(OUT / f"{mapname}.water.png")


# ----------------------------------------------- overworld sprite overlays ----
_SPR = None
def sprite_index():
    """OBJ_EVENT_GFX_* -> (png Path, frame_width, frame_height)."""
    global _SPR
    if _SPR is not None:
        return _SPR
    base = FR / "src/data/object_events"
    pic_png = {}
    for m in re.finditer(r'gObjectEventPic_(\w+)\[\] = INCBIN_\w+\("([^"]+)\.4bpp"\)',
                         (base / "object_event_graphics.h").read_text()):
        pic_png[m.group(1)] = FR / (m.group(2) + ".png")
    table_pic = {}
    for m in re.finditer(r"sPicTable_(\w+)\[\] = \{(.*?)\};",
                         (base / "object_event_pic_tables.h").read_text(), re.S):
        f = re.search(r"gObjectEventPic_(\w+)", m.group(2))
        if f:
            table_pic[m.group(1)] = f.group(1)
    info = {}
    for m in re.finditer(r"gObjectEventGraphicsInfo_(\w+) = \{(.*?)\};",
                         (base / "object_event_graphics_info.h").read_text(), re.S):
        b = m.group(2)
        w = re.search(r"\.width = (\d+)", b)
        h = re.search(r"\.height = (\d+)", b)
        im = re.search(r"\.images = (\w+)", b)
        if w and h and im:
            info[m.group(1)] = (int(w.group(1)), int(h.group(1)), im.group(1).replace("sPicTable_", ""))
    _SPR = {}
    for m in re.finditer(r"\[OBJ_EVENT_GFX_(\w+)\]\s*=\s*&gObjectEventGraphicsInfo_(\w+)",
                         (base / "object_event_graphics_info_pointers.h").read_text()):
        d = info.get(m.group(2))
        if not d:
            continue
        w, h, table = d
        png = pic_png.get(table_pic.get(table, ""))
        if png:
            _SPR["OBJ_EVENT_GFX_" + m.group(1)] = (png, w, h)
    return _SPR


_sprcache = {}
def load_sprite(gid):
    """Frame 0 (facing down) of an overworld sprite as RGBA, index 0 transparent."""
    if gid in _sprcache:
        return _sprcache[gid]
    r = None
    ent = sprite_index().get(gid)
    if ent and ent[0].exists():
        png, w, h = ent
        im = Image.open(png).convert("P")
        w, h = min(w, im.width), min(h, im.height)
        frame = im.crop((0, 0, w, h))
        pal = im.getpalette() or []
        src = frame.load()
        rgba = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        dst = rgba.load()
        for yy in range(h):
            for xx in range(w):
                i = src[xx, yy]
                if i == 0:                      # index 0 = transparent
                    continue
                dst[xx, yy] = (pal[i * 3], pal[i * 3 + 1], pal[i * 3 + 2], 255)
        r = rgba
    _sprcache[gid] = r
    return r


def gray_sprite(s):
    """Desaturated, slightly translucent copy — used to mark hidden items."""
    w, h = s.size
    src = s.load()
    g = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    dst = g.load()
    for yy in range(h):
        for xx in range(w):
            rr, gg, bb, a = src[xx, yy]
            if a == 0:
                continue
            lum = int(0.3 * rr + 0.59 * gg + 0.11 * bb)
            dst[xx, yy] = (lum, lum, lum, 205)
    return g


def draw_marker(dr, x, y, kind):
    """Fallback flat markers when a real sprite can't be resolved."""
    cx, cy, r = x * 16 + 8, y * 16 + 8, 7
    if kind == "trainer":
        dr.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(214, 40, 40), outline=(90, 0, 0))
    elif kind == "item":
        dr.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(245, 245, 245), outline=(20, 20, 20))
        dr.pieslice([cx - r, cy - r, cx + r, cy + r], 180, 360, fill=(232, 52, 52), outline=(20, 20, 20))
        dr.line([cx - r, cy, cx + r, cy], fill=(20, 20, 20), width=2)
    elif kind == "hidden":
        dr.polygon([(cx, cy - r), (cx + r, cy), (cx, cy + r), (cx - r, cy)],
                   fill=(210, 210, 210), outline=(120, 120, 120))


def trainer_script_labels(mapname):
    """Script labels whose body triggers a battle — catches leaders/bosses that
    fight on interaction (trainer_type NONE) as well as ordinary sight trainers."""
    p = FR / f"data/maps/{mapname}/scripts.inc"
    if not p.exists():
        return set()
    out = set()
    for m in re.finditer(r"^(\w+)::\n(.*?)(?=^\w+::|\Z)", p.read_text(), re.S | re.M):
        if "trainerbattle" in m.group(2):
            out.add(m.group(1))
    return out


# Event-only NPCs: objects whose hide flag is set at new game
# (EventScript_ResetAllMapFlags) appear only for a cutscene or a later story
# state - e.g. Oak in the Indigo Plateau doorway during the credits. Leave them
# off the map, except ones that hand out items or Pokemon (Mr. Fuji etc.), which
# the Items popups point at.
_HIDDEN = None
def hidden_at_start():
    global _HIDDEN
    if _HIDDEN is None:
        s = (FR / "data/event_scripts.s").read_text()
        blk = re.search(r"^EventScript_ResetAllMapFlags::\n(.*?)^\s*end", s, re.S | re.M).group(1)
        _HIDDEN = set(re.findall(r"setflag (FLAG_\w+)", blk))
    return _HIDDEN


_LABELS = None
def gives_something(script):
    global _LABELS
    if _LABELS is None:
        _LABELS = {}
        for f in list(FR.glob("data/maps/*/scripts.inc")) + list(FR.glob("data/scripts/*.inc")):
            for m in re.finditer(r"^(\w+)::\n(.*?)(?=^\w+::|\Z)", f.read_text(), re.S | re.M):
                _LABELS[m.group(1)] = m.group(2)
    seen, todo = set(), [script]
    while todo:
        l = todo.pop()
        if l in seen or l not in _LABELS:
            continue
        seen.add(l)
        body = _LABELS[l]
        if re.search(r"\b(giveitem|giveitem_msg|additem|givemon|giveegg)\b", body):
            return True
        todo += [t for t in re.findall(r"\b[A-Za-z_]\w*\b", body)
                 if t in _LABELS and not t.startswith(("Common_", "EventScript_", "Std_"))]
    return False


def overlay_events(im, mapname, d):
    dr = ImageDraw.Draw(im)
    tb = trainer_script_labels(mapname)

    def place(sprite, x, y):                # feet on tile (x, y), centered horizontally
        w, h = sprite.size
        im.paste(sprite, (x * 16 + (16 - w) // 2, y * 16 + 16 - h), sprite)

    for o in d.get("object_events", []):
        x, y = o.get("x"), o.get("y")
        if x is None or y is None:
            continue
        gid = o.get("graphics_id", "")
        if (gid != "OBJ_EVENT_GFX_ITEM_BALL" and o.get("flag", "0") in hidden_at_start()
                and not gives_something(o.get("script", ""))):
            continue
        if gid == "OBJ_EVENT_GFX_ITEM_BALL":
            s = load_sprite(gid)
            place(s, x, y) if s else draw_marker(dr, x, y, "item")
        else:
            # draw every object on the map (NPCs, trainers, cut trees, boulders, ...)
            s = load_sprite(gid)
            if s:
                place(s, x, y)
            elif o.get("trainer_type", "TRAINER_TYPE_NONE") != "TRAINER_TYPE_NONE" or (o.get("script") or "") in tb:
                draw_marker(dr, x, y, "trainer")
    for b in d.get("bg_events", []):
        if b.get("type") == "hidden_item" and b.get("x") is not None:
            s = load_sprite("OBJ_EVENT_GFX_ITEM_BALL")
            place(gray_sprite(s), b["x"], b["y"]) if s else draw_marker(dr, b["x"], b["y"], "hidden")


# ------------------------------------------------------------------ render ----
def render(mapname, layouts):
    d = json.loads((FR / f"data/maps/{mapname}/map.json").read_text())
    lay = layouts[d["layout"]]
    W, H = lay["width"], lay["height"]
    blocks = struct.unpack(f"<{W*H}H", (FR / lay["blockdata_filepath"]).read_bytes()[:W * H * 2])
    ptiles, pmeta, ppals, pattrs = load_tileset(lay["primary_tileset"], True)
    stiles, smeta, spals, sattrs = load_tileset(lay["secondary_tileset"], False)

    def tileset_for(mid):
        if mid < NUM_METATILES_PRIMARY:
            return pmeta, mid, ptiles, ppals, spals
        return smeta, mid - NUM_METATILES_PRIMARY, ptiles, ppals, spals

    im = Image.new("RGB", (W * 16, H * 16), (30, 30, 40))
    out = im.load()
    for by in range(H):
        for bx in range(W):
            mid = blocks[by * W + bx] & 0x3FF
            meta, idx, ptl, pp, sp = tileset_for(mid)
            base = idx * 16
            if base + 16 > len(meta):
                continue
            entries = struct.unpack("<8H", meta[base:base + 16])
            for layer in range(2):           # 0 bottom, 1 top
                for sub in range(4):
                    e = entries[layer * 4 + sub]
                    tid, hf, vf, pal = e & 0x3FF, (e >> 10) & 1, (e >> 11) & 1, (e >> 12) & 0xF
                    tiles = ptl if tid < NUM_TILES_PRIMARY else stiles
                    ti = tid if tid < NUM_TILES_PRIMARY else tid - NUM_TILES_PRIMARY
                    if ti >= len(tiles):
                        continue
                    palette = (pp if pal < 7 else sp).get(pal)
                    if palette is None:
                        continue
                    tile = tiles[ti]
                    ox, oy = bx * 16 + (sub % 2) * 8, by * 16 + (sub // 2) * 8
                    for y in range(8):
                        sy = 7 - y if vf else y
                        for x in range(8):
                            v = tile[sy][7 - x if hf else x]
                            if layer == 1 and v == 0:
                                continue          # top layer index 0 = transparent
                            out[ox + x, oy + y] = palette[v]
    overlay_events(im, mapname, d)
    terrain_overlays(mapname, W, H, blocks, pattrs, sattrs)
    return im


def main():
    layouts = {l["id"]: l for l in json.loads((FR / "data/layouts/layouts.json").read_text())["layouts"] if l}
    names = sys.argv[1:] or sorted(p.parent.name for p in FR.glob("data/maps/*/map.json"))
    OUT.mkdir(parents=True, exist_ok=True)
    ok = 0
    for n in names:
        try:
            render(n, layouts).save(OUT / f"{n}.png")
            ok += 1
        except Exception as e:
            print(f"  skip {n}: {e}")
    print(f"rendered {ok}/{len(names)} maps -> {OUT}")


if __name__ == "__main__":
    main()
