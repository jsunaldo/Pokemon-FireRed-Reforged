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


def chan(anim, dest, n, period, phase, seq=None, off=0, nframes=None):
    return dict(anim=anim, dest=dest, n=n, period=period, phase=phase, seq=seq, off=off)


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


def anim_frames(anim):
    """list of frame source paths (each a list of PNGs concatenated, in order)."""
    d = EM / "data/tilesets" / anim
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
        return [(0, dest, n)], []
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


def main():
    maps = M.build()
    report = {}
    callbacks = {}
    used_anims = {}                      # anim path -> ident
    out_tables = []                      # C text per tileset
    for fr_dir, info in sorted(maps.items(), key=lambda kv: (kv[1]["kind"] != "primary", kv[0])):
        spec = SPEC.get(info["em_dir"])
        if spec is None or (spec.get("primary", False) != (info["kind"] == "primary")):
            continue
        tmap = None if info["kind"] == "primary" else info
        chans = []
        rep = {"em_dir": info["em_dir"], "channels": [], "unresolved": []}
        for ch in spec["chans"]:
            frames = anim_frames(ch["anim"])
            nt = frame_tiles(frames[0])
            assert all(frame_tiles(f) == nt for f in frames), ch["anim"]
            assert nt >= ch["n"], (ch["anim"], nt, ch["n"])
            seq = chan_seq(ch, len(frames))
            assert max(seq) < len(frames), (ch["anim"], seq)
            res = runs_for(ch, tmap)
            runs = res[0]
            if tmap is not None and res[1]:
                rep["unresolved"].append({"anim": ch["anim"], "dest": ch["dest"], "pruned_tiles": res[1]})
            if not runs:
                continue
            used_anims[ch["anim"]] = frames
            chans.append((ch, seq, runs))
            rep["channels"].append({"anim": ch["anim"], "runs": runs, "tiles": sum(r[2] for r in runs)})
        if not chans:
            report[fr_dir] = rep
            continue
        cbname = "InitTilesetAnim_" + ("Hoenn" + "".join(w.capitalize() for w in fr_dir.split("_")) if not info["kind"] == "primary" else "Hoenn" + {"general": "General", "int_building": "IntBuilding"}[fr_dir])
        callbacks[fr_dir] = cbname
        out_tables.append((fr_dir, info, spec, chans, cbname))
        # DMA entries per tick (EWRAM buffer holds 20 per frame: primary + secondary together)
        worst = 0
        for t in range(spec.get("max") or 256):
            worst = max(worst, sum(len(r) for c, s, r in chans if t % c["period"] == c["phase"]))
        rep["max_dma_entries_in_one_tick"] = worst
        report[fr_dir] = rep

    # ---- frame PNGs + C
    cl = []
    cl.append("// GENERATED by tools_hns/hoenn_anim_port.py - do not edit.  Ported from Emerald Legacy src/tileset_anims.c.")
    cl.append("// Runs: Emerald DMA ranges split into runs of surviving tiles of the pruned Hoenn tilesets (see the generator).")
    cl.append("struct HoennAnimRun { u16 src; u16 dst; u16 n; };   // src: first tile inside the frame, dst: absolute VRAM tile, n: tile count")
    cl.append("struct HoennAnimChannel")
    cl.append("{")
    cl.append("    u8 period, phase, seqLen, seqOff, numRuns;")
    cl.append("    const u16 *const *frames;")
    cl.append("    const u8 *seq;")
    cl.append("    const struct HoennAnimRun *runs;")
    cl.append("};")
    cl.append("")
    # frames
    for anim in sorted(used_anims):
        frames = used_anims[anim]
        idn = ident(anim, "")
        dstdir = ANIM_DST / anim.replace("/anim/", "/")
        dstdir.mkdir(parents=True, exist_ok=True)
        names = []
        for i, parts in enumerate(frames):
            incs = []
            for p in parts:
                dn = dstdir / p.name
                shutil.copyfile(p, dn)
                incs.append('"%s"' % (dn.relative_to(FR).as_posix()[:-4] + ".4bpp"))
            cl.append("static const u16 sHoennAnim_%s_%d[] = INCBIN_U16(%s);" % (idn, i, ", ".join(incs)))
            names.append("sHoennAnim_%s_%d" % (idn, i))
        cl.append("static const u16 *const sHoennAnimFrames_%s[] = { %s };" % (idn, ", ".join(names)))
        cl.append("")
    for fr_dir, info, spec, chans, cbname in out_tables:
        pfx = "".join(w.capitalize() for w in fr_dir.split("_"))
        entries = []
        for ci, (ch, seq, runs) in enumerate(chans):
            idn = ident(ch["anim"], "")
            cl.append("static const struct HoennAnimRun sHoennAnimRuns_%s_%d[] = { %s };" % (pfx, ci, ", ".join("{%d, %d, %d}" % r for r in runs)))
            cl.append("static const u8 sHoennAnimSeq_%s_%d[] = { %s };" % (pfx, ci, ", ".join(str(x) for x in seq)))
            entries.append("    { %d, %d, %d, %d, %d, sHoennAnimFrames_%s, sHoennAnimSeq_%s_%d, sHoennAnimRuns_%s_%d }," %
                           (ch["period"], ch["phase"], len(seq), ch["off"], len(runs), idn, pfx, ci, pfx, ci))
        cl.append("static const struct HoennAnimChannel sHoennAnimChannels_%s[] =\n{\n%s\n};" % (pfx, "\n".join(entries)))
        cl.append("")
        fn = "TilesetAnim_Hoenn" + pfx
        cl.append("static void %s(u16 timer)\n{\n    HoennAnimRunChannels(sHoennAnimChannels_%s, ARRAY_COUNT(sHoennAnimChannels_%s), timer);\n}\n" % (fn, pfx, pfx))
        if info["kind"] == "primary":
            cl.append("void %s(void)\n{\n    sPrimaryTilesetAnimCounter = 0;\n    sPrimaryTilesetAnimCounterMax = %d;\n    sPrimaryTilesetAnimCallback = %s;\n}\n" % (cbname, spec["max"], fn))
        else:
            cnt = "sPrimaryTilesetAnimCounter" if spec.get("sync") else "0"
            mx = str(spec["max"]) if spec.get("max") else "sPrimaryTilesetAnimCounterMax"
            cl.append("void %s(void)\n{\n    sSecondaryTilesetAnimCounter = %s;\n    sSecondaryTilesetAnimCounterMax = %s;\n    sSecondaryTilesetAnimCallback = %s;\n}\n" % (cbname, cnt, mx, fn))
    nhdr = cl.index("") + 1                 # struct definitions end at the first blank line
    hdr = "\n".join(cl[:nhdr]) + "\n"
    body = "\n".join(cl[nhdr:])
    engine = '''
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

'''
    (FR / "src/data/tilesets/hoenn_anims.h").write_text(hdr + engine + body)
    (FR / "tools_hns/hoenn_anim_callbacks.json").write_text(json.dumps(callbacks, indent=1, sort_keys=True))
    (FR / "docs/hoenn_maps/tileset_anims_report.json").write_text(json.dumps(report, indent=1, sort_keys=True, default=str))
    # wire the callbacks into the generated tileset headers (the generators emit the same thing on a re-run)
    fsym = M.fr_symbols()
    for fn in ("hoenn_headers.h", "hoenn_int_headers.h"):
        hp = FR / "src/data/tilesets" / fn
        t = hp.read_text()
        for d, (kind, sym) in fsym.items():
            cb = callbacks.get(d, "NULL")
            t = re.sub(r"(const struct Tileset %s =\s*\{[^}]*?\.callback = )\w+(,)" % sym, r"\g<1>%s\g<2>" % cb, t)
        hp.write_text(t)
    # declarations
    decl = "\n".join("void %s(void);" % c for c in sorted(set(callbacks.values())))
    print(decl)
    print(json.dumps({k: (v.get("max_dma_entries_in_one_tick"), [(c["anim"].split("/")[-1], c["tiles"]) for c in v["channels"]], len(v["unresolved"])) for k, v in report.items()}, indent=0))


if __name__ == "__main__":
    main()
