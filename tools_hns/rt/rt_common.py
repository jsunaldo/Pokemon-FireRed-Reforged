"""Shared loaders for the v3 route-trainer generator (HnS data + Crystal Legacy teams)."""
import json, os, re, sys, collections
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
FRL = os.path.dirname(ROOT)
HNS = FRL + "/pokemonHnS"
HNSMAPS = HNS + "/data/maps"
DROPPED = json.load(open(FRL + "/hns_johto/dropped_scripts.json"))

# --- reuse the Crystal Legacy parser/emitter from the Johto-core generator (exec it minus its main() call) ---
_src = open(ROOT + "/tools_hns/jcore/jcore_trainers.py").read().replace("\nmain()\n", "\n")
JC = {"__file__": ROOT + "/tools_hns/jcore/jcore_trainers.py", "__name__": "jcore_trainers"}
exec(compile(_src, "jcore_trainers.py", "exec"), JC)
norm = JC["norm"]

def parse_hns_trainers():
    t = open(HNS + "/src/data/trainers.h").read()
    parties = {}
    pt = open(HNS + "/src/data/trainer_parties.h").read()
    for m in re.finditer(r"static const struct (\w+) (sParty_\w+)\[\] = \{(.*?)\n\};", pt, re.S):
        mons = []
        for b in re.finditer(r"\{\s*(\.iv.*?)\n\s*\},", m.group(3), re.S):
            body = b.group(1)
            g = lambda k: (re.search(r"\.%s = ([^,\n]+)" % k, body) or [None, None])[1]
            mv = re.search(r"\.moves = \{([^}]*)\}", body)
            mons.append({"lvl": int(g("lvl")), "species": g("species"), "item": g("heldItem"),
                         "moves": [x.strip() for x in mv.group(1).split(",") if x.strip() and x.strip() != "MOVE_NONE"] if mv else []})
        parties[m.group(2)] = mons
    out = {}
    for m in re.finditer(r"\[(TRAINER_\w+)\]\s*=\s*\{(.*?)\n    \},", t, re.S):
        b = m.group(2)
        g = lambda k: (re.search(r"\.%s = ([^,\n]+)" % k, b) or [None, None])[1]
        pa = re.search(r"\((sParty_\w+)\)", b)
        nm = re.search(r'trainerName = _\("([^"]*)"\)', b)
        out[m.group(1)] = {"class": g("trainerClass").replace("TRAINER_CLASS_", ""), "pic": g("trainerPic").replace("TRAINER_PIC_", ""),
                           "music": g("encounterMusic_gender"), "name": nm.group(1) if nm else "",
                           "double": g("doubleBattle") == "TRUE", "ai": g("aiFlags"),
                           "party": parties.get(pa.group(1), []) if pa else []}
    return out

_labels = None
def hns_labels():
    """label -> list of body lines, across every HnS map scripts.inc"""
    global _labels
    if _labels is not None:
        return _labels
    _labels = {}
    import glob
    for p in glob.glob(HNSMAPS + "/*/scripts.inc"):
        cur = None
        for line in open(p, encoding="utf-8"):
            l = line.rstrip("\n")
            m = re.match(r"^(\w+)::?\s*$", l)
            if m:
                cur = m.group(1); _labels[cur] = []; continue
            if cur is not None:
                _labels[cur].append(l)
    return _labels

def text_block(label):
    b = hns_labels().get(label)
    if not b:
        raise KeyError(label)
    out = [x for x in b if re.match(r"^\s*\.string\b", x)]
    if not out:
        raise KeyError("no .string in " + label)
    return "%s:\n%s\n" % (label, "\n".join("\t" + x.strip() for x in out))
