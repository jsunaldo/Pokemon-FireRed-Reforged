"""Emerald Legacy data readers for the Hoenn trainers job (read-only)."""
import os, re, json, glob
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
FRL = os.path.dirname(ROOT)
EL = FRL + "/Pokemon_Emerald_Legacy"
RENAMED = {"HoennVictoryRoad_1F": "VictoryRoad_1F", "HoennSafariZone_North": "SafariZone_North"}

def elmap(frmap):
    return RENAMED.get(frmap, frmap)

_trainers = None
def trainers():
    """TRAINER_X -> dict(class,pic,music,name,items,double,ai,party)"""
    global _trainers
    if _trainers is not None:
        return _trainers
    pt = open(EL + "/src/data/trainer_parties.h", encoding="utf-8").read()
    parties = {}
    for m in re.finditer(r"static const struct TrainerMon (sParty_\w+)\[\] = \{", pt):
        i = m.end(); depth = 1; start = i; mons_src = []
        mon_start = None
        while depth > 0:
            c = pt[i]
            if c == "{":
                depth += 1
                if depth == 2:
                    mon_start = i + 1
            elif c == "}":
                depth -= 1
                if depth == 1:
                    mons_src.append(pt[mon_start:i])
            i += 1
        mons = []
        for body in mons_src:
            g = lambda k: (re.search(r"\.%s = ([^,\n]+)" % k, body) or [None, None])[1]
            mv = re.search(r"\.moves = \{([^}]*)\}", body)
            iv = g("iv")
            if iv is None and g("ivs") is not None:
                iv = 255 if "BEST" in g("ivs") else 0
            mons.append({"iv": int(iv or 0), "lvl": int(g("lvl")), "species": g("species"), "item": g("heldItem"),
                         "moves": [x.strip() for x in mv.group(1).split(",") if x.strip() and x.strip() != "MOVE_NONE"] if mv else None})
        parties[m.group(1)] = mons
    tr = open(EL + "/src/data/trainers.h", encoding="utf-8").read()
    out = {}
    for m in re.finditer(r"\[(TRAINER_\w+)\] =\s*\{(.*?)\n    \},", tr, re.S):
        b = m.group(2)
        g = lambda k: (re.search(r"\.%s = ([^\n]+?),\s*$" % k, b, re.M) or [None, None])[1]
        pa = re.search(r"TRAINER_MON\((sParty_\w+)\)", b)
        nm = re.search(r'trainerName = _\("([^"]*)"\)', b)
        it = re.search(r"\.items = \{([^}]*)\}", b)
        out[m.group(1)] = {"class": g("trainerClass").replace("TRAINER_CLASS_", ""), "pic": g("trainerPic").replace("TRAINER_PIC_", ""),
                           "music": g("encounterMusic_gender"), "name": nm.group(1) if nm else "",
                           "items": [x.strip() for x in it.group(1).split(",") if x.strip()] if it else [],
                           "double": g("doubleBattle") == "TRUE", "ai": g("aiFlags"),
                           "party": parties.get(pa.group(1), []) if pa else [], "party_sym": pa.group(1) if pa else None}
    _trainers = out
    return out

_all = None
def labels(elmapname=None):
    """label -> list of body lines, over EVERY EL map scripts.inc (EL files a few labels under the wrong map)"""
    global _all
    if _all is None:
        _all = {}
        for p in sorted(glob.glob(EL + "/data/maps/*/scripts.inc")) + sorted(glob.glob(EL + "/data/text/*.inc")) + sorted(glob.glob(EL + "/data/scripts/*.inc")):
            cur = None
            for line in open(p, encoding="utf-8"):
                l = line.rstrip("\n")
                m = re.match(r"^(\w+)::?\s*$", l)
                if m:
                    cur = m.group(1); _all[cur] = []; continue
                if cur is not None:
                    _all[cur].append(l)
    return _all

def text_lines(elmapname, label):
    b = labels().get(label)
    if not b:
        return None
    out = [x.strip() for x in b if re.match(r"^\s*\.string\b", x)]
    return out or None

def clean_text(s):
    # no ellipsis / dash characters in v3 text; the charmap keeps curly quotes and apostrophes
    return s.replace("{KUN}", "").replace("\u2026", "...").replace("\u2014", ", ").replace("\u2013", "-")

# ------------------------------------------------------------------ layouts / metatile id mapping (EL id -> FR id)
import struct
def _layout(repo, mapname):
    m = json.load(open("%s/data/maps/%s/map.json" % (repo, mapname)))
    lid = m["layout"]
    for l in json.load(open("%s/data/layouts/layouts.json" % repo))["layouts"]:
        if l.get("id") == lid:
            data = open("%s/%s" % (repo, l["blockdata_filepath"]), "rb").read()
            return l["width"], l["height"], struct.unpack("<%dH" % (len(data) // 2), data), l
    raise KeyError(lid)

def metatile_map(frmap):
    """EL metatile id -> FR metatile id for one map (derived by comparing the two layouts block by block)"""
    w1, h1, a, _ = _layout(EL, elmap(frmap))
    w2, h2, b, _ = _layout(ROOT, frmap)
    assert (w1, h1) == (w2, h2), (w1, h1, w2, h2)
    out = {}
    for x, y in zip(a, b):
        out.setdefault(x & 0x3FF, set()).add(y & 0x3FF)
    return out

def el_metatile_consts():
    d = {}
    for m in re.finditer(r"#define (METATILE_\w+)\s+(0x[0-9A-Fa-f]+|\d+)", open(EL + "/include/constants/metatile_labels.h").read()):
        d[m.group(1)] = int(m.group(2), 0)
    return d

# ------------------------------------------------------------------ text blocks
_ov = None
def text_block(label, overrides=None):
    global _ov
    if _ov is None:
        p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "text_overrides.json")
        _ov = json.load(open(p)) if os.path.exists(p) else {}
    lines = (overrides or {}).get(label) or _ov.get(label) or text_lines(None, label)
    if not lines:
        raise SystemExit("no EL text " + label)
    out = []
    for l in lines:
        m = re.match(r'^\.string\s+"(.*)"\s*$', l)
        if not m:
            raise SystemExit("odd string line in %s: %s" % (label, l))
        out.append('\t.string "%s"' % clean_text(m.group(1)))
    return "%s:\n%s\n" % (label, "\n".join(out))
