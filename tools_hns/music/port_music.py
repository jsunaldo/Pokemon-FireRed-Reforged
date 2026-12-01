#!/usr/bin/env python3
"""Port Heart & Soul (Johto) and Emerald Legacy (Hoenn) map music into FireRed Reforged v3.

Re-runnable and idempotent: it first strips everything it appended (marker lines) then re-appends.
Usage: port_music.py [--dry]
Python 3.9 only.
"""
import hashlib, json, os, re, shutil, subprocess, sys
from pathlib import Path

FR = Path(__file__).resolve().parent.parent.parent
ROOT = FR.parent
HNS = ROOT / "pokemonHnS"
EL = ROOT / "Pokemon_Emerald_Legacy"
DRY = "--dry" in sys.argv
AIF2PCM = FR / "tools/aif2pcm/aif2pcm"
MARK = "@ ---- ported music (tools_hns/music/port_music.py) ----"

# ---------------------------------------------------------------- source descriptions
SOURCES = {
    "hns": dict(root=HNS, prefix="", const_prefix="", mk=HNS / "songs.mk"),
    "el": dict(root=EL, prefix="hoenn_", const_prefix="HOENN_", mk=EL / "songs.mk"),
}

def rd(p):
    return Path(p).read_text()

def norm_line(l):
    l = l.split("@")[0]
    l = re.sub(r"\s+", " ", l.strip())
    l = re.sub(r"\s*,\s*", ", ", l)
    return l

# ---------------------------------------------------------------- FR existing assets
def split_voicegroups(text):
    out, cur, name = {}, None, None
    for l in text.splitlines():
        m = re.match(r"^(voicegroup\d+)::", l)
        if m:
            name = m.group(1); out[name] = []
            continue
        if name is not None:
            out[name].append(l)
    return out

def norm_vg(lines):
    res = []
    for l in lines:
        n = norm_line(l)
        if n and n != ".align 2":
            res.append(n)
    return "\n".join(res)

def split_keysplit(text):
    out = {}
    name = None
    for l in text.splitlines():
        m = re.match(r"^\.set (KeySplitTable\w+), \. - (\d+)", l)
        if m:
            name = m.group(1); out[name] = [m.group(2)]
            continue
        m = re.match(r"^\s*\.byte (\d+)", l)
        if m and name:
            out[name].append(m.group(1))
    return {k: tuple(v) for k, v in out.items()}

def src_keysplit_blocks(text):
    """returns {name: (offset, bytes...)} plus raw text of each block"""
    return split_keysplit(text)

# FR state
fr_vg_text = rd(FR / "sound/voice_groups.inc")
# strip previously ported tail
if MARK in fr_vg_text:
    fr_vg_text = fr_vg_text.split(MARK)[0]
fr_vg = {norm_vg(v): k for k, v in split_voicegroups(fr_vg_text).items()}
fr_vg_ids = {int(k[10:]) for k in split_voicegroups(fr_vg_text)}

ks_text = rd(FR / "sound/keysplit_tables.inc")
if MARK in ks_text:
    ks_text = ks_text.split(MARK)[0]
fr_ks = {v: k for k, v in split_keysplit(ks_text).items()}

pw_text = rd(FR / "sound/programmable_wave_data.inc")
if MARK in pw_text:
    pw_text = pw_text.split(MARK)[0]
ds_text = rd(FR / "sound/direct_sound_data.inc")
if MARK in ds_text:
    ds_text = ds_text.split(MARK)[0]

fr_ds = {}  # symbol suffix -> bin file stem
for m in re.finditer(r"DirectSoundWaveData_(\w+)::[^\n]*\n\s*\.incbin \"sound/direct_sound_samples/([^\"]+)\.bin\"", ds_text):
    fr_ds[m.group(1)] = m.group(2)
fr_pw_hash = {}
for m in re.finditer(r"ProgrammableWaveData_(\w+)::[^\n]*\n\s*\.incbin \"([^\"]+)\"", pw_text):
    fr_pw_hash[hashlib.sha1((FR / m.group(2)).read_bytes()).hexdigest()] = "ProgrammableWaveData_" + m.group(1)

# ---------------------------------------------------------------- generated state
new_vg = {}        # normalized text -> name
new_vg_out = []    # (name, raw lines)
next_vg = [300]
new_ks = {}        # tuple -> name
new_ks_out = []    # (name, text)
new_ds = {}        # suffix -> (sha, srcpath)
new_ds_out = []
new_pw = {}        # sha -> name
new_pw_out = []
new_samples = []   # (src path, dest path)
notes = {"reused_vg": 0, "new_vg": 0, "reused_ds": 0, "new_ds": 0, "reused_pw": 0, "new_pw": 0, "reused_ks": 0, "new_ks": 0}
vg_memo = {}

def src_parse(srcname):
    s = SOURCES[srcname]
    r = s["root"]
    d = {}
    d["ks"] = split_keysplit(rd(r / "sound/keysplit_tables.inc"))
    ds = {}
    for m in re.finditer(r"DirectSoundWaveData_(\w+)::[^\n]*\n\s*\.incbin \"sound/direct_sound_samples/([^\"]+)\.bin\"", rd(r / "sound/direct_sound_data.inc")):
        ds[m.group(1)] = m.group(2)
    d["ds"] = ds
    pw = {}
    for m in re.finditer(r"ProgrammableWaveData_(\w+)::[^\n]*\n\s*\.incbin \"([^\"]+)\"", rd(r / "sound/programmable_wave_data.inc")):
        pw[m.group(1)] = m.group(2)
    d["pw"] = pw
    return d

SRCINFO = {k: src_parse(k) for k in SOURCES}

def sha(p):
    return hashlib.sha1(Path(p).read_bytes()).hexdigest()

def map_ds(srcname, suffix):
    info = SRCINFO[srcname]
    stem = info["ds"][suffix]
    srcpath = SOURCES[srcname]["root"] / "sound/direct_sound_samples" / (stem + ".aif")
    if suffix in fr_ds:
        notes["reused_ds"] += 1
        return "DirectSoundWaveData_" + suffix
    h = sha(srcpath)
    if suffix in new_ds:
        if new_ds[suffix][0] == h:
            return "DirectSoundWaveData_" + suffix
        suffix2 = suffix + "_" + srcname
        if suffix2 in new_ds:
            return "DirectSoundWaveData_" + suffix2
        suffix, stem = suffix2, stem + "_" + srcname
    new_ds[suffix] = (h, srcpath)
    notes["new_ds"] += 1
    new_samples.append((srcpath, FR / "sound/direct_sound_samples" / (stem + ".aif")))
    new_ds_out.append("\t.align 2\nDirectSoundWaveData_%s::\n\t.incbin \"sound/direct_sound_samples/%s.bin\"\n" % (suffix, stem))
    return "DirectSoundWaveData_" + suffix

def map_pw(srcname, suffix):
    info = SRCINFO[srcname]
    path = SOURCES[srcname]["root"] / info["pw"][suffix]
    h = sha(path)
    if h in fr_pw_hash:
        notes["reused_pw"] += 1
        return fr_pw_hash[h]
    if h in new_pw:
        return new_pw[h]
    idx = len(new_pw) + 1
    name = "ProgrammableWaveData_P%02d" % idx
    new_pw[h] = name
    notes["new_pw"] += 1
    dest = "sound/programmable_wave_samples/p%02d.pcm" % idx
    new_samples.append((path, FR / dest))
    new_pw_out.append("%s::\n\t.incbin \"%s\"\n" % (name, dest))
    return name

def map_ks(srcname, suffix):
    info = SRCINFO[srcname]
    name = "KeySplitTable" + suffix
    sig = info["ks"][name]
    if sig in fr_ks:
        notes["reused_ks"] += 1
        return fr_ks[sig]
    if sig in new_ks:
        return new_ks[sig]
    nname = "KeySplitTableP%d" % (len(new_ks) + 1)
    new_ks[sig] = nname
    notes["new_ks"] += 1
    # copy the block text
    text = rd(SOURCES[srcname]["root"] / "sound/keysplit_tables.inc")
    lines = text.splitlines()
    out = []
    i = 0
    while i < len(lines):
        if re.match(r"^\.set %s, \." % name, lines[i]):
            out.append(re.sub(name, nname, lines[i]))
            i += 1
            while i < len(lines) and re.match(r"^\s*\.byte", lines[i]):
                out.append(lines[i]); i += 1
            break
        i += 1
    new_ks_out.append("\n".join(out) + "\n")
    return nname

def resolve_vg(srcname, n):
    key = (srcname, n)
    if key in vg_memo:
        return vg_memo[key]
    path = SOURCES[srcname]["root"] / ("sound/voicegroups/voicegroup%03d.inc" % n)
    raw = rd(path).splitlines()
    body = []
    for l in raw:
        if re.match(r"^voicegroup\d+::", l) or l.strip() == ".align 2":
            continue
        l2 = re.sub(r"\bvoicegroup(\d+)\b", lambda m: resolve_vg(srcname, int(m.group(1))), l)
        l2 = re.sub(r"\bKeySplitTable(\w+?)\b", lambda m: map_ks(srcname, m.group(1)), l2)
        l2 = re.sub(r"\bDirectSoundWaveData_(\w+)", lambda m: map_ds(srcname, m.group(1)), l2)
        l2 = re.sub(r"\bProgrammableWaveData_(\w+)", lambda m: map_pw(srcname, m.group(1)), l2)
        body.append(l2)
    nt = norm_vg(body)
    if nt in fr_vg:
        notes["reused_vg"] += 1
        res = fr_vg[nt]
    elif nt in new_vg:
        res = new_vg[nt]
    else:
        while next_vg[0] in fr_vg_ids:
            next_vg[0] += 1
        res = "voicegroup%03d" % next_vg[0]
        next_vg[0] += 1
        new_vg[nt] = res
        notes["new_vg"] += 1
        new_vg_out.append("\t.align 2\n%s::\n%s\n" % (res, "\n".join(l for l in body if l.strip() or True)))
    vg_memo[key] = res
    return res

# ---------------------------------------------------------------- song set
groups = json.load(open(FR / "data/maps/map_groups.json"))
JOHTO_GROUPS = ["gMapGroup_JohtoHnS", "gMapGroup_JohtoHnSInterior", "gMapGroup_JohtoHnSInterior2"]
HOENN_GROUPS = ["gMapGroup_Hoenn", "gMapGroup_HoennInterior1", "gMapGroup_HoennInterior2", "gMapGroup_HoennInterior3"]

# maps with no source map of the same name -> explicit source constant
EXPLICIT = {
    "MtSilver_SuicuneGrotto": ("hns", "MUS_HG_ROUTE42"),        # calm lake theme (HnS Lake of Rage / Route 42)
    "Route43_StormPlateau": ("hns", "MUS_HG_ROCK_TUNNEL"),      # mountain/cave theme for the windswept plateau
    "MtMortar_EnteiChamber": ("hns", "MUS_HG_UNION_CAVE"),      # cave theme (HnS Mt. Mortar uses cave music)
    "MahoganyHideout_B1F": ("hns", "MUS_HG_TEAM_ROCKET_HQ"),
    "MahoganyHideout_B2F": ("hns", "MUS_HG_TEAM_ROCKET_HQ"),
    "MahoganyHideout_B3F": ("hns", "MUS_HG_TEAM_ROCKET_HQ"),
    "HoennSafariZone_North": ("el", "MUS_SAFARI_ZONE"),
    "HoennVictoryRoad_1F": ("el", "MUS_VICTORY_ROAD"),
    "CaveOfOrigin_B1F": ("el", "MUS_CAVE_OF_ORIGIN"),            # EL leaves B1F silent; keep the cave theme
    "SpaceAsteroid": ("el", "MUS_SEALED_CHAMBER"),              # mysterious ruin theme for the asteroid
    "JohtoSafariGate": ("hns", "MUS_HG_SAFARI_ZONE_GATE"),
    "JohtoSafariGate_Lobby": ("hns", "MUS_HG_SAFARI_ZONE_GATE"),
    "JohtoSafariGate_PokemonCenter": ("hns", "MUS_HG_POKE_CENTER"),
    "JohtoSafari_Entrance": ("hns", "MUS_HG_SAFARI_ZONE_GATE"),
    "JohtoSafari_Low_Left": ("hns", "MUS_HG_SAFARI_ZONE"),
    "JohtoSafari_Low_Mid": ("hns", "MUS_HG_SAFARI_ZONE"),
    "JohtoSafari_Low_Right": ("hns", "MUS_HG_SAFARI_ZONE"),
    "JohtoSafari_Top_Left": ("hns", "MUS_HG_SAFARI_ZONE"),
    "JohtoSafari_Top_Mid": ("hns", "MUS_HG_SAFARI_ZONE"),
    "JohtoSafari_Top_Right": ("hns", "MUS_HG_SAFARI_ZONE"),
}
SKIP_MAPS = {"JohtoOutOfRegionStub", "HoennOutOfRegionStub"}

# battle themes (wired by region in C)
BATTLE_SONGS = [
    ("hns", "MUS_HG_VS_WILD"), ("hns", "MUS_HG_VS_TRAINER"), ("hns", "MUS_HG_VS_GYM_LEADER"),
    ("hns", "MUS_HG_VICTORY_WILD"), ("hns", "MUS_HG_VICTORY_TRAINER"), ("hns", "MUS_HG_VICTORY_GYM_LEADER"),
    ("hns", "MUS_HG_VS_ROCKET"), ("hns", "MUS_HG_VS_CHAMPION"),
    ("el", "MUS_VS_WILD"), ("el", "MUS_VS_TRAINER"), ("el", "MUS_VS_GYM_LEADER"),
    ("el", "MUS_VICTORY_WILD"), ("el", "MUS_VICTORY_TRAINER"), ("el", "MUS_VICTORY_GYM_LEADER"),
    ("el", "MUS_VS_CHAMPION"),
]

def src_map_music(srcname, mapname):
    root = SOURCES[srcname]["root"]
    p = root / "data/maps" / mapname / "map.json"
    if not p.exists():
        return None
    return json.load(open(p))["music"]

assign = {}     # map -> (src, srcconst)
for grp, srcname in [(g, "hns") for g in JOHTO_GROUPS + ["gMapGroup_JohtoSafari"]] + [(g, "el") for g in HOENN_GROUPS]:
    for m in groups[grp]:
        if m in SKIP_MAPS:
            continue
        if m in EXPLICIT:
            assign[m] = EXPLICIT[m]
            continue
        c = src_map_music(srcname, m)
        if c is None:
            print("NO SOURCE MAP", m); continue
        if c == "MUS_ROUTE118":   # Emerald splits Route 118 between two themes in code; use the Route 110 one
            c = "MUS_ROUTE110"
        assign[m] = (srcname, c)

def local_const(srcname, c):
    s = SOURCES[srcname]
    if c == "MUS_NONE":
        return "MUS_NONE"
    if srcname == "hns":
        return c
    return "MUS_" + s["const_prefix"] + c[4:]

needed = []  # ordered unique (src, srcconst)
for m in sorted(assign):
    k = assign[m]
    if k[1] != "MUS_NONE" and k not in needed:
        needed.append(k)
for k in BATTLE_SONGS:
    if k not in needed:
        needed.append(k)

# midi flags from songs.mk
def parse_flags(srcname):
    txt = rd(SOURCES[srcname]["mk"])
    res = {}
    for m in re.finditer(r"\$\(MID_SUBDIR\)/(\w+)\.s: %\.s: %\.mid\n\t\$\(MID\) \$< \$@ ([^\n]*)", txt):
        res[m.group(1)] = m.group(2).replace("$(STD_REVERB)", "50")
    return res
FLAGS = {k: parse_flags(k) for k in SOURCES}

def local_song(srcname, c):
    base = c[4:].lower()
    return "mus_" + SOURCES[srcname]["prefix"] + base

songs = []
for srcname, c in needed:
    base = "mus_" + c[4:].lower()
    mid = SOURCES[srcname]["root"] / "sound/songs/midi" / (base + ".mid")
    if not mid.exists():
        print("MISSING MIDI", srcname, c); sys.exit(1)
    flags = FLAGS[srcname][base]
    gm = re.search(r"-G(\d+)", flags)
    g = resolve_vg(srcname, int(gm.group(1)))
    newflags = flags.replace(gm.group(0), "-G%s" % g[10:])
    songs.append(dict(src=srcname, const=c, base=base, local=local_song(srcname, c), lconst=local_const(srcname, c).upper(), mid=mid, flags=newflags))

print("songs:", len(songs), "(johto %d, hoenn %d)" % (sum(1 for s in songs if s["src"] == "hns"), sum(1 for s in songs if s["src"] == "el")))
print(notes)
tot = 0
for src, dst in new_samples:
    pass
if DRY:
    sys.exit(0)

# ---------------------------------------------------------------- write
def append_marked(path, orig, extra):
    Path(path).write_text(orig.rstrip("\n") + "\n\n" + MARK + "\n" + extra)

append_marked(FR / "sound/voice_groups.inc", fr_vg_text, "\n".join(new_vg_out))
append_marked(FR / "sound/keysplit_tables.inc", ks_text, "\n".join(new_ks_out))
append_marked(FR / "sound/programmable_wave_data.inc", pw_text, "\n".join(new_pw_out))
append_marked(FR / "sound/direct_sound_data.inc", ds_text, "\n".join(new_ds_out))
for src, dst in new_samples:
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, dst)

# midi + cfg
cfg_path = FR / "sound/songs/midi/midi.cfg"
cfg = rd(cfg_path)
cfg = "".join(l for l in cfg.splitlines(True) if not re.match(r"mus_(hg|hoenn)_", l) and not l.startswith("# ---- ported"))
cfg_new = []
for s in songs:
    shutil.copyfile(s["mid"], FR / "sound/songs/midi" / (s["local"] + ".mid"))
    cfg_new.append("%s.mid: %s" % (s["local"], s["flags"]))
cfg_path.write_text(cfg + "\n".join(cfg_new) + "\n")

# song table + constants
st_path = FR / "sound/song_table.inc"
st = rd(st_path)
if MARK in st:
    st = st.split(MARK)[0]
anchor = "\nwdummy_song_header"
head, sep, tail = st.partition("\ndummy_song_header:")
head = head.rstrip("\n") + "\n" + MARK + "\n" + "".join("\tsong %s, 0, 0\n" % s["local"] for s in songs)
st_path.write_text(head + sep + tail)

sh_path = FR / "include/constants/songs.h"
sh = rd(sh_path)
if "PORTED MUSIC BEGIN" in sh:
    sh = re.sub(r"// PORTED MUSIC BEGIN.*?// PORTED MUSIC END\n", "", sh, flags=re.S)
last = max(int(x) for x in re.findall(r"#define MUS_\w+\s+(\d+)", sh))
block = "// PORTED MUSIC BEGIN (tools_hns/music/port_music.py)\n"
for i, s in enumerate(songs):
    block += "#define %-34s %d // %s\n" % (s["lconst"], last + 1 + i, s["base"] + (" (HnS)" if s["src"] == "hns" else " (Emerald Legacy)"))
block += "// PORTED MUSIC END\n\n"
sh = sh.replace("#define MUS_NONE", block + "#define MUS_NONE", 1)
sh_path.write_text(sh)

# ld_script (non-modern) entries
for ld in ["ld_script.ld", "ld_script_rev10.ld"]:
    p = FR / ld
    t = rd(p)
    t = re.sub(r"        // ported music begin\n.*?        // ported music end\n", "", t, flags=re.S)
    anchor = "        sound/songs/midi/mus_teachy_tv_menu.o(.rodata);\n"
    if anchor in t:
        t = t.replace(anchor, anchor + "        /* ported music begin */\n" + "".join("        sound/songs/midi/%s.o(.rodata);\n" % s["local"] for s in songs) + "        /* ported music end */\n")
        t = t.replace("        // ported music begin\n", "")
    p.write_text(t)

# map assignment
nmaps = 0
for m, (srcname, c) in sorted(assign.items()):
    p = FR / "data/maps" / m / "map.json"
    j = json.load(open(p))
    new = local_const(srcname, c)
    if j["music"] != new:
        # keep formatting: textual replace
        t = rd(p)
        t = re.sub(r'("music":\s*")%s(")' % re.escape(j["music"]), r"\g<1>%s\g<2>" % new, t, count=1)
        p.write_text(t)
        nmaps += 1
print("maps changed:", nmaps)
json.dump({"assign": {m: local_const(*v) for m, v in assign.items()}, "songs": [{k: str(v) for k, v in s.items()} for s in songs]}, open(FR / "tools_hns/music/port_result.json", "w"), indent=1)
