#!/usr/bin/env python3
"""Validate NPC specs (works before and after apply).  usage: validate.py [specs/X.json ...]  (default: all)
Checks: tile walkable + elevation, no overlap w/ objects/warps/bg/coord events, script+text labels defined, 16-object cap,
text width, forbidden characters/words, Gen 4+ species, flags in range."""
import json, re, sys, glob
from common import *

SPECIES_H = (WT / "include/constants/species.h").read_text()
GEN4 = set()
for n, v in re.findall(r"#define SPECIES_(\w+)\s+(\d+)", SPECIES_H):
    if int(v) > 386 and n not in ("EGG",) and not n.startswith("OLD_UNOWN") and not n.startswith("UNOWN_"):
        GEN4.add(n.replace("_", " "))
GEN4 -= {"NONE"}
BAD_WORDS = ["POKéGEAR", "POKEGEAR", "PHONE", "MOM", "MOTHER", "RADIO CARD", "TEACH CUT", "TEACH FLASH", "TEACH SURF",
             "TEACH STRENGTH", "TEACH FLY", "TEACH WATERFALL", "ROCK SMASH", "HEADBUTT", "BUG-CATCHING CONTEST", "BUG CATCHING CONTEST",
             "DAY-CARE", "DAYCARE", "DAY CARE", "{PLAYER}'S HOUSE", "your first POKéMON", "starter"]
OK_CONTEXT = ["closed", "closes", "no longer", "shut", "before", "used to", "disband", "gone", "was", "ended", "called off", "scrapped"]

OBJ_CAP = 16   # templates per map; v3-johto-items raises it (windowed visible-object check lives in tools_hns/items/validate_items.py)
_SYMS = None
def known_symbols():
    global _SYMS
    if _SYMS is None:
        _SYMS = set()
        for p in (WT / "include/constants").glob("*.h"):
            _SYMS.update(re.findall(r"\b[A-Z][A-Z0-9_]{2,}\b", p.read_text(errors="replace")))
        _SYMS.update(re.findall(r"\b[A-Z][A-Z0-9_]{2,}\b", (WT / "asm/macros/event.inc").read_text()))
    return _SYMS

def all_defined_labels():
    s = set()
    for p in (WT / "data").rglob("*.inc"):
        s.update(re.findall(r"^(\w+)::?\s*$", p.read_text(errors="replace"), re.M))
    for p in (WT / "data").glob("*.s"):
        s.update(re.findall(r"^(\w+)::?\s*$", p.read_text(errors="replace"), re.M))
    return s

def text_lines(asm):
    cur = None
    for ln in asm.splitlines():
        m = re.match(r"^(\w+):{1,2}\s*$", ln)
        if m: cur = [m.group(1), ""]; blocks.append(cur); continue
        if cur is not None:
            m = re.match(r'\s*\.string "(.*)"\s*$', ln)
            if m: cur[1] += m.group(1)
blocks = []

def check_spec(path, defined, errs, warns):
    sp = json.loads(Path(path).read_text())
    mn = sp["map"]; mj = load_map(mn)
    asm = sp.get("asm", "")
    mine = {o["script"] for o in sp["objects"]}
    existing = [o for o in mj.get("object_events", []) if o["script"] not in mine]
    occ = {(o["x"], o["y"]): "object " + o["script"] for o in existing}
    for w in mj.get("warp_events", []): occ[(w["x"], w["y"])] = "warp"
    for b in mj.get("bg_events", []): occ[(b["x"], b["y"])] = "bg_event"
    for c in mj.get("coord_events", []): occ[(c["x"], c["y"])] = "coord_event"
    if len(existing) + len(sp["objects"]) > OBJ_CAP:
        errs.append("%s: %d objects > %d" % (mn, len(existing) + len(sp["objects"]), OBJ_CAP))
    locally = set(re.findall(r"^(\w+)::?\s*$", asm, re.M))
    for o in sp["objects"]:
        k = "%s %s(%d,%d)" % (mn, o["script"], o["x"], o["y"])
        t = tile(mn, o["x"], o["y"])
        if t is None: errs.append(k + ": out of bounds"); continue
        if t[1] != 0: errs.append(k + ": tile blocked (collision %d)" % t[1])
        el = o.get("elevation", t[2])
        if t[2] not in (0, 15) and el != t[2]: errs.append(k + ": elevation %s != tile %s" % (el, t[2]))
        if (o["x"], o["y"]) in occ: errs.append(k + ": overlaps " + occ[(o["x"], o["y"])])
        occ[(o["x"], o["y"])] = "object " + o["script"]
        if o["script"] not in locally and o["script"] not in defined: errs.append(k + ": script label undefined")
        if not o["gfx"].startswith("OBJ_EVENT_GFX_") or o["gfx"] not in (WT / "include/constants/event_objects.h").read_text(): errs.append(k + ": bad gfx " + o["gfx"])
        if o.get("movement", "MOVEMENT_TYPE_FACE_DOWN") not in (WT / "include/constants/event_object_movement.h").read_text(): errs.append(k + ": bad movement")
    # references
    refs = set(re.findall(r"\b(\w+_(?:Text|EventScript|Movement)_\w+)\b", asm))
    for r in refs:
        if r not in locally and r not in defined: errs.append("%s: undefined label %s" % (mn, r))
    asm_code = "\n".join(l for l in asm.splitlines() if '.string' not in l)
    for sym in set(re.findall(r"\b((?:ITEM|FLAG|VAR|SPECIES|MOVE|MUS|SE|NPC_TEXT_COLOR|MSGBOX|MOVEMENT_TYPE|OBJ_EVENT_GFX|TRUE|FALSE|YES|NO)_?\w*)\b", asm_code)):
        if sym.startswith("FLAG_JNPC_") or sym in locally or sym in defined: continue
        if sym not in known_symbols() and sym not in ("TRUE", "FALSE", "YES", "NO"):
            errs.append("%s: unknown symbol %s" % (mn, sym))
    for f in set(re.findall(r"\b(FLAG_JNPC_\w+)", asm)):
        if not re.match(r"FLAG_JNPC_[A-Z0-9_]+$", f): errs.append("%s: bad flag name %s" % (mn, f))
    # text
    global blocks; blocks = []
    text_lines(asm)
    for lab, txt in blocks:
        if not txt: continue
        for ch in ("—", "–", "…"):
            if ch in txt: errs.append("%s %s: forbidden char %r" % (mn, lab, ch))
        for seg in re.split(r"\\[nlp]", txt):
            seg2 = re.sub(r"\{[A-Z_0-9 ]+\}", "XXXXXXX", seg.replace("$", ""))
            if len(seg2) > 36: errs.append("%s %s: line >36 chars (%d): %s" % (mn, lab, len(seg2), seg2))
        if not txt.rstrip().endswith("$"): errs.append("%s %s: text missing $" % (mn, lab))
        up = txt.upper()
        for w in GEN4:
            if re.search(r"\b%s\b" % re.escape(w), up): errs.append("%s %s: Gen4+ species %s" % (mn, lab, w))
        for w in BAD_WORDS:
            if re.search(r"\b%s\b" % re.escape(w.upper()), up):
                errs.append("%s %s: story-rule word %r in: %s" % (mn, lab, w, txt[:70]))
    return sp

def main():
    files = sys.argv[1:] or sorted(glob.glob(str(HERE / "specs/*.json")))
    defined = all_defined_labels()
    errs, warns, n = [], [], 0
    for f in files:
        sp = check_spec(f, defined, errs, warns); n += len(sp["objects"])
    for e in errs: print("ERR ", e)
    print("%d specs, %d objects, %d errors" % (len(files), n, len(errs)))
    sys.exit(1 if errs else 0)
if __name__ == "__main__":
    main()
