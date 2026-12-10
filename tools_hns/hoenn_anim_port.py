#!/usr/bin/env python3
"""Port Emerald Legacy's tileset animations to the converted (pruned, +128 shifted) Hoenn tilesets.  v3.0 Hoenn anims job.

Reads  Pokemon_Emerald_Legacy/data/tilesets/*/anim/*   (frame PNGs)   +  the converted tilesets (tools_hns/hoenn_anim_map.py
       recovers which Emerald tile every converted tile came from).
Writes data/tilesets/hoenn_anim/**            frame PNGs (built to .4bpp by the normal %.4bpp: %.png rule)
       src/data/tilesets/hoenn_anims.h        run tables + channel tables + per-tileset callbacks (included by tileset_anims.c)
       tools_hns/hoenn_anim_callbacks.json    {fr tileset dir: callback symbol}  (read by the header generators)
       docs/hoenn_maps/tileset_anims_report.json

Why runs: Emerald DMAs a contiguous block of N tiles into the secondary tileset.  The converter pruned the secondaries, so
the converted tiles are not contiguous any more.  Each Emerald destination range is therefore split into runs of
consecutive surviving tiles: run = (first tile inside the Emerald frame, destination tile in the converted tileset, count).
The frame graphics stay the original Emerald frames (no copies), each run is one DMA from frame + src*32 bytes.  Tiles
the pruner dropped are simply not written.  Tile numbers are in absolute VRAM tiles (secondary = 640 + converted index).

Emerald timing is kept: a channel fires when (timer % period) == phase and shows frame seq[(timer / period + seqOff) % len].
"""
import json, re, shutil, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import hoenn_anim_map as M
from PIL import Image

FR, EM = M.FR, M.EM
EMSRC = (EM / "src/tileset_anims.c").read_text()
ANIM_DST = FR / "data/tilesets/hoenn_anim"
NUM_PRIMARY_EM = 512


HNS = M.T.ROOT / "pokemonHnS"


def chan(anim, dest, n, period, phase, seq=None, off=0, srcoff=0, root=None):
    return dict(anim=anim, dest=dest, n=n, period=period, phase=phase, seq=seq, off=off, srcoff=srcoff, root=root or EM)


S = lambda d: NUM_PRIMARY_EM + d          # secondary-relative -> absolute Emerald tile number

# Emerald TilesetAnim_* callbacks, transcribed (see src/tileset_anims.c of Emerald Legacy).  max: None = primary's max (256)
SPEC = {
    "general": dict(cb="HoennGeneral", primary=True, max=256, chans=[
        chan("primary/general/anim/flower", 508, 4, 16, 0, [0, 1, 0, 2]),
        chan("primary/general/anim/water", 432, 30, 16, 1),
        chan("primary/general/anim/sand_water_edge", 464, 10, 16, 2, [0, 1, 2, 3, 4, 5, 6, 0]),
        chan("primary/general/anim/waterfall", 496, 6, 16, 3),
        chan("primary/general/anim/land_water_edge", 480, 10, 16, 4),
    ]),
    "building": dict(cb="HoennBuilding", primary=True, max=256, chans=[
        chan("primary/building/anim/tv_turned_on", 496, 4, 8, 0),
    ]),
    "rustboro": dict(cb="HoennRustboro", chans=
        [chan("secondary/rustboro/anim/windy_water", S(128 + 4 * m), 4, 8, m, off=(8 - m) % 8) for m in range(8)] +
        [chan("secondary/rustboro/anim/fountain", S(448), 4, 8, 0)]),
    "dewford": dict(cb="HoennDewford", chans=[chan("secondary/dewford/anim/flag", S(170), 6, 8, 0)]),
    "slateport": dict(cb="HoennSlateport", chans=[chan("secondary/slateport/anim/balloons", S(224), 4, 16, 0)]),
    "mauville": dict(cb="HoennMauville", sync=True, chans=
        [chan("secondary/mauville/anim/flower_1", S(96 + 4 * m), 4, 8, m, seq="mauville") for m in range(8)] +
        [chan("secondary/mauville/anim/flower_2", S(128 + 4 * m), 4, 8, m, seq="mauville") for m in range(8)]),
    "lavaridge": dict(cb="HoennLavaridge", chans=[
        chan("secondary/lavaridge/anim/steam", S(288), 4, 16, 0, off=0),
        chan("secondary/lavaridge/anim/steam", S(292), 4, 16, 0, off=2),
        chan("secondary/cave/anim/lava", S(160), 4, 16, 1, [0, 1, 2, 3])]),
    "ever_grande": dict(cb="HoennEverGrande", chans=
        [chan("secondary/ever_grande/anim/flowers", S(224 + 4 * m), 4, 8, m, off=(8 - m) % 8) for m in range(8)]),
    "pacifidlog": dict(cb="HoennPacifidlog", sync=True, chans=[
        chan("secondary/pacifidlog/anim/log_bridges", S(464), 30, 16, 0, [0, 1, 2, 1]),
        chan("secondary/pacifidlog/anim/water_currents", S(496), 8, 16, 1)]),
    "sootopolis": dict(cb="HoennSootopolis", chans=[chan("secondary/sootopolis/anim/stormy_water", S(240), 96, 16, 0)]),
    "cave": dict(cb="HoennCave", chans=[chan("secondary/cave/anim/lava", S(416), 4, 16, 1, [0, 1, 2, 3])]),
    "bike_shop": dict(cb="HoennBikeShop", chans=[chan("secondary/bike_shop/anim/blinking_lights", S(496), 9, 4, 0)]),
    "mauville_gym": dict(cb="HoennMauvilleGym", chans=[chan("secondary/mauville_gym/anim/electric_gates", S(144), 16, 2, 0)]),
    "sootopolis_gym": dict(cb="HoennSootopolisGym", max=240, chans=[
        chan("secondary/sootopolis_gym/anim/side_waterfall", S(496), 12, 8, 0),
        chan("secondary/sootopolis_gym/anim/front_waterfall", S(464), 20, 8, 0)]),
    "elite_four": dict(cb="HoennEliteFour", max=128, chans=[
        chan("secondary/elite_four/anim/floor_light", S(480), 4, 64, 1),
        chan("secondary/elite_four/anim/wall_lights", S(504), 1, 8, 1)]),
}


def mauville_seq(m):
    """QueueAnimTiles_Mauville_Flowers(timer/8, m) as a table over timer/8 = 0..31 (u16 wrap kept)."""
    A = [0, 0, 1, 2, 3, 3, 3, 3, 3, 3, 2, 1]
    B = [0, 0, 4, 4]
    out = []
    for step in range(32):
        td = (step - m) & 0xFFFF
        out.append(A[td % 12] if td < 12 else B[td % 4])
    return out


def anim_frames(anim, root=EM):
    """list of frame source paths (each a list of PNGs concatenated, in order)."""
    d = root / "data/tilesets" / anim
    if "stormy_water" in anim:
        return [[d / ("%d_kyogre.png" % i), d / ("%d_groudon.png" % i)] for i in range(8)]
    fr = sorted((p for p in d.glob("*.png") if p.stem.isdigit()), key=lambda p: int(p.stem))
    return [[p] for p in fr]


def frame_tiles(parts):
    n = 0
    for p in parts:
        w, h = Image.open(p).size
        n += w * h // 64
    return n


def ident(anim, em_dir):
    return re.sub(r"[^0-9A-Za-z]+", "_", anim.replace("/anim/", "_")).strip("_")


def chan_seq(ch, nframes):
    if ch["seq"] == "mauville":
        m = ch["phase"]
        return mauville_seq(m)
    return ch["seq"] if ch["seq"] is not None else list(range(nframes))


def runs_for(ch, tmap):
    """tmap None = primary (identity).  Returns [(src_tile, dst_abs_tile, count)] and the Emerald tiles that were pruned."""
    dest, n = ch["dest"], ch["n"]
    if tmap is None:
        return [(ch.get("srcoff", 0), dest, n)], []
    assert dest >= NUM_PRIMARY_EM
    e0 = dest - NUM_PRIMARY_EM
    runs, missing = [], []
    prev = None
    for k in range(n):
        c = tmap["cmap"].get(e0 + k)
        if c is None:
            missing.append(e0 + k)
            prev = None
            continue
        if runs and prev == (k - 1, c - 1):
            s, d, cnt = runs[-1]
            runs[-1] = (s, d, cnt + 1)
        else:
            runs.append((k, 640 + c, 1))
        prev = (k, c)
    return runs, missing


# ---------------------------------------------------------------------------------------------- Johto (Heart & Soul)
# HnS keeps FireRed's geometry (640-tile primary, secondary at 640, nothing pruned), so destinations are used as they are.
# Transcribed from pokemonHnS/src/tileset_anims.c: TilesetAnim_JohtoGeneral (its sand/water frames drive tiles 416-433, the
# waterfall is a slice of the water frames), NationalPark, ecruteak_theater, AzaleaTown_Gym, Lavaridge (= Blackthorn gym lava),
# BikeShop, SootopolisGym.  max: counter wrap, None = primary's.
def _h(anim, *a, **k):
    return chan(anim, *a, root=HNS, **k)


# Ecruteak Gym glow (v3 anims job).  HnS gives this tileset no animation at all (callback NULL): the dark gym is a still picture.  The
# lit floor islands sit in a soft glow = the fill tile 0x338 (secondary tile 184), a solid block of colour index 1 in palette 8.
# Flicker = that one tile re-drawn in 4 frames that mix palette index 1 (the glow's own colour) with index 2 (the next grey in the
# same palette) at 0 / 25 / 50 / 75 percent (2x2 dither); no new colours and no new art, every pixel is an existing index.
GYM_GLOW_SRC = FR / "tools_hns/anim_src"
GYM_GLOW_TILE = 184                     # secondary-relative tile (VRAM tile 640 + 184 = 824)
GYM_GLOW_SEQ = [0, 1, 0, 2, 3, 2, 1, 0, 1, 3, 2, 1]      # irregular, so it reads as a flame and not a metronome


def make_gym_glow():
    d = GYM_GLOW_SRC / "data/tilesets/secondary/ecruteak_city_gym/anim/glow"
    d.mkdir(parents=True, exist_ok=True)
    tiles = Image.open(HNS / "data/tilesets/secondary/ecruteak_city_gym/tiles.png")
    row, col = divmod(GYM_GLOW_TILE, tiles.width // 8)
    base = tiles.crop((col * 8, row * 8, col * 8 + 8, row * 8 + 8))
    assert set(base.getdata()) == {1}, "glow tile is no longer a solid index-1 block"
    mix = [lambda x, y: False,                        # 0%   all index 1
           lambda x, y: x % 2 == 0 and y % 2 == 0,    # 25%  one pixel in each 2x2
           lambda x, y: (x + y) % 2 == 0,             # 50%  checkerboard
           lambda x, y: not (x % 2 and y % 2)]        # 75%
    for f in range(4):
        im = Image.new("P", (8, 8), 1)
        im.putpalette(tiles.getpalette())
        px = im.load()
        for y in range(8):
            for x in range(8):
                px[x, y] = 2 if mix[f](x, y) else 1
        im.save(d / ("%d.png" % f))


def johto_spec(d):
    return dict(primary=True, max=256, chans=[
        _h("primary/%s/anim/sandwatersedge" % d, 416, 18, 8, 0),
        _h("primary/%s/anim/flower" % d, 508, 4, 16, 2),
        _h("primary/%s/anim/water_current_landwatersedge" % d, 450, 12, 16, 3, srcoff=34),
    ])


# HnS gTileset_Building_TrainerHill / gTileset_Building_Frontier share Emerald's Building callback (the TV screen at tile 496, 2 frames,
# every 8 ticks); Trainer Hill is a Johto map group here, so these two ported primaries need it too.  Frames are byte-identical in all
# three HnS building_* folders, so the one primary/building folder feeds both.
JOHTO_PRIMARY_BUILDING = ["building_Trainerhill", "building_frontier"]
JOHTO_PRIMARY = ["johto_general", "johto_north_east", "johto_north_west", "johto_south", "kanto_general"]
JOHTO_SECONDARY = {
    "national_park": dict(max=960, chans=[
        _h("secondary/national_park/anim/large_fountain", 640 + 88, 8, 10, 0),
        _h("secondary/national_park/anim/small_fountain", 640 + 104, 8, 12, 1),
        _h("secondary/national_park/anim/red_flower", 640 + 96, 4, 16, 2, [0, 1, 2, 1]),
        _h("secondary/national_park/anim/yellow_flower", 640 + 100, 4, 16, 12, [2, 1, 0, 1])]),
    "ecruteak_theater": dict(max=960, chans=[_h("secondary/ecruteak_theater/anim/flower", 640 + 104, 4, 10, 0)]),
    "azalea_town_gym": dict(max=960, chans=[_h("secondary/azalea_town_gym/anim/yellow_flower", 640 + 99, 4, 10, 0, [0, 1, 2, 1])]),
    "blackthorn_gym": dict(max=160, chans=[_h("secondary/cave/anim/lava", 961, 4, 16, 1, [0, 1, 2, 3])]),
    # bike_shop / sootopolis_gym dropped: HnS aims them at Emerald-relative tiles (1104-1147) past the 1024-tile VRAM; our HnsBikeShop /
    # HnsSootopolisGym (the Mahogany gym) secondaries do not contain those frames at all, so there is nothing to animate (check_anims rule R)
    "ecruteak_city_gym": dict(max=960, chans=[chan("secondary/ecruteak_city_gym/anim/glow", 640 + GYM_GLOW_TILE, 1, 8, 0, GYM_GLOW_SEQ, root=GYM_GLOW_SRC)]),
}


def camel(d):
    return "".join(w.capitalize() for w in d.split("_"))


def johto_entries():
    out = []
    for d in JOHTO_PRIMARY:
        out.append(("primary", d, "hns_" + d, johto_spec(d)))
    for d in JOHTO_PRIMARY_BUILDING:
        out.append(("primary", d, "hns_" + d, dict(primary=True, max=256, chans=[_h("primary/building/anim/tv_turned_on", 496, 4, 8, 0)])))
    for d, sp in JOHTO_SECONDARY.items():
        out.append(("secondary", d, "hns_" + d, dict(sp, primary=False)))
    return out


def hoenn_entries(maps):
    out = []
    for fr_dir, info in sorted(maps.items(), key=lambda kv: (kv[1]["kind"] != "primary", kv[0])):
        spec = SPEC.get(info["em_dir"])
        if spec is None or (spec.get("primary", False) != (info["kind"] == "primary")):
            continue
        out.append((info["kind"], fr_dir, info, spec))
    return out


def file_hash(p):
    import hashlib
    return hashlib.sha1(p.read_bytes()).hexdigest()


def generate(entries, region, tilemaps, header_path, anim_dst, cb_json, hdr_files, report_path):
    """entries: [(kind, dir, info-or-fr_dir, spec)].  region: 'Hoenn' / 'Hns' (symbol prefix)."""
    report, callbacks, tables = {}, {}, []
    used = {}                                   # frame-set key -> (ident, [frame source parts])
    for kind, d, info, spec in entries:
        tmap = tilemaps.get(d) if kind == "secondary" else None
        rep = {"channels": [], "pruned": []}
        chans = []
        for ch in spec["chans"]:
            frames = anim_frames(ch["anim"], ch["root"])
            nt = frame_tiles(frames[0])
            assert all(frame_tiles(f) == nt for f in frames), ch["anim"]
            assert nt >= ch["srcoff"] + ch["n"], (ch["anim"], nt, ch["n"])
            seq = chan_seq(ch, len(frames))
            assert max(seq) < len(frames), (ch["anim"], seq)
            runs, missing = runs_for(ch, tmap)
            if missing:
                rep["pruned"].append({"anim": ch["anim"], "dest": ch["dest"], "tiles": missing})
            if not runs:
                continue
            key = tuple(tuple(file_hash(p) for p in parts) for parts in frames)
            if key not in used:
                used[key] = (ident(ch["anim"], "") if ch["root"] == EM else "hns_" + ident(ch["anim"], ""), frames, ch["root"], ch["anim"])
            chans.append((ch, seq, runs, used[key][0]))
            rep["channels"].append({"anim": ch["anim"], "runs": runs, "tiles": sum(r[2] for r in runs)})
        report[d] = rep
        if not chans:
            continue
        pfx = camel(d)
        cbname = "InitTilesetAnim_%s%s" % (region, pfx)
        callbacks[d] = cbname
        mx = spec.get("max") or 256
        worst = 0
        for t in range(mx):
            worst = max(worst, sum(len(r) for c, s_, r, i in chans if t % c["period"] == c["phase"]))
        rep["max_dma_entries_in_one_tick"] = worst
        tables.append((kind, d, pfx, spec, chans, cbname))
    cl = []
    cl.append("// GENERATED by tools_hns/hoenn_anim_port.py - do not edit.")
    cl.append("// %s tileset animations; DMA ranges are split into runs of surviving tiles (see the generator)." % region)
    cl.append("")
    for key, (idn, frames, root, anim) in sorted(used.items(), key=lambda kv: kv[1][0]):
        dstdir = anim_dst / anim.replace("/anim/", "/")
        dstdir.mkdir(parents=True, exist_ok=True)
        names = []
        for i, parts in enumerate(frames):
            incs = []
            for p in parts:
                dn = dstdir / p.name
                shutil.copyfile(p, dn)
                incs.append('"%s"' % (dn.relative_to(FR).as_posix()[:-4] + ".4bpp"))
            cl.append("static const u16 s%sAnim_%s_%d[] = INCBIN_U16(%s);" % (region, idn, i, ", ".join(incs)))
            names.append("s%sAnim_%s_%d" % (region, idn, i))
        cl.append("static const u16 *const s%sAnimFrames_%s[] = { %s };" % (region, idn, ", ".join(names)))
        cl.append("")
    for kind, d, pfx, spec, chans, cbname in tables:
        entries_c = []
        for ci, (ch, seq, runs, idn) in enumerate(chans):
            cl.append("static const struct HoennAnimRun s%sAnimRuns_%s_%d[] = { %s };" % (region, pfx, ci, ", ".join("{%d, %d, %d}" % r for r in runs)))
            cl.append("static const u8 s%sAnimSeq_%s_%d[] = { %s };" % (region, pfx, ci, ", ".join(str(x) for x in seq)))
            entries_c.append("    { %d, %d, %d, %d, %d, s%sAnimFrames_%s, s%sAnimSeq_%s_%d, s%sAnimRuns_%s_%d }," %
                             (ch["period"], ch["phase"], len(seq), ch["off"], len(runs), region, idn, region, pfx, ci, region, pfx, ci))
        cl.append("static const struct HoennAnimChannel s%sAnimChannels_%s[] =\n{\n%s\n};" % (region, pfx, "\n".join(entries_c)))
        cl.append("")
        fn = "TilesetAnim_%s%s" % (region, pfx)
        cl.append("static void %s(u16 timer)\n{\n    HoennAnimRunChannels(s%sAnimChannels_%s, ARRAY_COUNT(s%sAnimChannels_%s), timer);\n}\n" % (fn, region, pfx, region, pfx))
        if kind == "primary":
            cl.append("void %s(void)\n{\n    sPrimaryTilesetAnimCounter = 0;\n    sPrimaryTilesetAnimCounterMax = %d;\n    sPrimaryTilesetAnimCallback = %s;\n}\n" % (cbname, spec["max"], fn))
        else:
            cnt = "sPrimaryTilesetAnimCounter" if spec.get("sync") else "0"
            mx = str(spec["max"]) if spec.get("max") else "sPrimaryTilesetAnimCounterMax"
            cl.append("void %s(void)\n{\n    sSecondaryTilesetAnimCounter = %s;\n    sSecondaryTilesetAnimCounterMax = %s;\n    sSecondaryTilesetAnimCallback = %s;\n}\n" % (cbname, cnt, mx, fn))
    header_path.write_text("\n".join(cl))
    cb_json.write_text(json.dumps(callbacks, indent=1, sort_keys=True))
    report_path.write_text(json.dumps(report, indent=1, sort_keys=True, default=str))
    return callbacks, report


ENGINE = r"""// GENERATED by tools_hns/hoenn_anim_port.py - shared engine for the Hoenn and Heart & Soul tileset animations (do not edit).
// A channel fires when (timer % period) == phase and shows frame seq[(timer / period + seqOff) % seqLen]; runs are the
// DMA blocks: src = first tile inside the frame, dst = absolute VRAM tile, n = tile count.
struct HoennAnimRun { u16 src; u16 dst; u16 n; };
struct HoennAnimChannel
{
    u8 period, phase, seqLen, seqOff, numRuns;
    const u16 *const *frames;
    const u8 *seq;
    const struct HoennAnimRun *runs;
};

static void HoennAnimQueueRuns(const u16 *frame, const struct HoennAnimRun *runs, u8 numRuns)
{
    u8 i;

    for (i = 0; i < numRuns; i++)
        AppendTilesetAnimToBuffer(frame + runs[i].src * (TILE_SIZE_4BPP / 2), (u16 *)(BG_VRAM + TILE_OFFSET_4BPP(runs[i].dst)), runs[i].n * TILE_SIZE_4BPP);
}

static void HoennAnimRunChannels(const struct HoennAnimChannel *ch, u8 numChannels, u16 timer)
{
    u8 i;

    for (i = 0; i < numChannels; i++, ch++)
    {
        if (timer % ch->period == ch->phase)
        {
            u16 step = (timer / ch->period + ch->seqOff) % ch->seqLen;

            HoennAnimQueueRuns(ch->frames[ch->seq[step]], ch->runs, ch->numRuns);
        }
    }
}
"""


def patch_headers(fsym, callbacks, files):
    for fn in files:
        hp = FR / "src/data/tilesets" / fn
        t = hp.read_text()
        for d, (kind, sym) in fsym.items():
            cb = callbacks.get(d, "NULL")
            t, n = re.subn(r"(const struct Tileset %s =\s*\{[^}]*?\.callback = )\w+(,)" % sym, r"\g<1>%s\g<2>" % cb, t)
        hp.write_text(t)


def hns_symbols():
    out = {}
    t = (FR / "src/data/tilesets/hns_graphics.h").read_text()
    for m in re.finditer(r'gTilesetTiles_Hns(\w+)\[\] = INCBIN_U32\("data/tilesets/(\w+)/hns_(\w+)/tiles', t):
        out[m.group(3)] = (m.group(2), "gTileset_Hns" + m.group(1))
    return out


def main():
    make_gym_glow()
    if "--hns-only" in sys.argv:
        # Hoenn tables untouched (hoenn_anim_map.build() asserts the Hoenn tilesets still match their original pruning, which
        # has drifted for int_trick_house_puzzle_building since this generator was last run): reuse the committed callback list.
        cb_h = json.loads((FR / "tools_hns/hoenn_anim_callbacks.json").read_text())
        rep_h = None
    else:
        maps = M.build()
        entries = hoenn_entries(maps)
        entries = [(k, d, i, sp) for k, d, i, sp in entries]
        cb_h, rep_h = generate(entries, "Hoenn", maps, FR / "src/data/tilesets/hoenn_anims.h", ANIM_DST,
                               FR / "tools_hns/hoenn_anim_callbacks.json", None, FR / "docs/hoenn_maps/tileset_anims_report.json")
        patch_headers(M.fr_symbols(), cb_h, ("hoenn_headers.h", "hoenn_int_headers.h"))
    # Johto
    hns = hns_symbols()
    jent = []
    for kind, d, frd, spec in johto_entries():
        assert d in hns, d
        jent.append((kind, d, None, spec))
    cb_j, rep_j = generate(jent, "Hns", {}, FR / "src/data/tilesets/hns_anims.h", FR / "data/tilesets/hns_anim",
                           FR / "tools_hns/hns_anim_callbacks.json", None, FR / "docs/hoenn_maps/hns_tileset_anims_report.json")
    patch_headers(hns, cb_j, ("hns_headers.h",))
    # shared engine (included once, before both data files)
    (FR / "src/data/tilesets/tileset_anim_engine.h").write_text(ENGINE)
    decl = sorted(set(cb_h.values()) | set(cb_j.values()))
    p = FR / "include/tileset_anims.h"
    t = p.read_text()
    a = t.index("// Hoenn (Emerald Legacy)") if "// Hoenn (Emerald Legacy)" in t else t.index("#endif")
    t = t[:a] + "// Hoenn (Emerald Legacy) and Heart & Soul tileset animations - GENERATED list, see tools_hns/hoenn_anim_port.py\n" + \
        "\n".join("void %s(void);" % c for c in decl) + "\n\n#endif // GUARD_TILESET_ANIMS_H\n"
    p.write_text(t)
    for name, rep in (("Hoenn", rep_h), ("Hns", rep_j)):
        if rep is None:
            continue
        print(name, {k: (v.get("max_dma_entries_in_one_tick"), sum(c["tiles"] for c in v["channels"]), len(v["pruned"])) for k, v in rep.items()})


if __name__ == "__main__":
    main()
