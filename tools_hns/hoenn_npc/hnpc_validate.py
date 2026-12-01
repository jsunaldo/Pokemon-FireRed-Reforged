#!/usr/bin/env python3
"""Validate the applied Hoenn NPC/sign port. Python 3.9. Exit 1 on errors."""
import re, sys, json
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from hnpc_enum import *
import hnpc_apply as A

SPECIES_H = (WT / "include/constants/species.h").read_text()
GEN4 = {n.replace("_", " ") for n, v in re.findall(r"#define SPECIES_(\w+)\s+(\d+)", SPECIES_H)
        if int(v) > 386 and n != "EGG" and not n.startswith(("OLD_UNOWN", "UNOWN_"))}
BAD = [r"\bTEACH(ES)? (CUT|FLASH|SURF|STRENGTH|FLY|WATERFALL|DIVE|ROCK SMASH)\b", r"\bHM\d*\b", r"HIDDEN MACHINE", r"POK.NAV", r"MATCH CALL", r"SECRET BASE",
       r"\bDIVE\b", r"BERRY BLENDER", r"\bPOKEBLOCK", r"\{POKEBLOCK\}", r"\{STR_VAR", r"\{KUN\}", r"\{RIVAL\}", r"\bBATTLE FRONTIER\b", r"BATTLE TENT",
       r"\bMOM\b", r"\bGAME ?CUBE\b", r"CHAMPION-bound", r"\bTEAM (MAGMA|AQUA)\b", r"\bMAGMA (thugs|GRUNT)", r"BRENDAN", r"\bMAY\b"]
BAD_OK = re.compile(r"disband|no longer|gone|used to|was |were |old |ex-|ended|finished|hiatus|closed|long ago|in the past|history|rival|past", re.I)

def check_text(l, txt):
    errs = []
    if not txt.endswith("$"): errs.append("%s: missing $" % l)
    for ch in "—–…":
        if ch in txt: errs.append("%s: forbidden char %r" % (l, ch))
    for seg in re.split(r"\\[nlp]", txt.rstrip("$")):
        v = re.sub(r"\{[A-Z_0-9 ]+\}", "XXXXXXX", seg)
        if len(v) > 36: errs.append("%s: line >36 (%d): %s" % (l, len(v), v))
    up = txt.upper()
    for w in GEN4:
        if re.search(r"\b%s\b" % re.escape(w), up): errs.append("%s: Gen4+ species %s" % (l, w))
    for rx in BAD:
        if re.search(rx, txt, 0 if rx.startswith(("\\bTEAM", "\\{", "\\bMOM", "\\bMAY", "BRENDAN", "\\bHM", "\\bDIVE")) else re.I) and not BAD_OK.search(txt):
            errs.append("%s: story word /%s/ in: %s" % (l, rx, txt[:90]))
    return errs

def main():
    ent = A.parse_decisions()
    errs, warns = [], []
    defined = set()
    for p in (WT / "data").rglob("*.inc"):
        defined.update(re.findall(r"^(\w+)::?\s*$", p.read_text(errors="replace"), re.M))
    flags_h = (WT / "include/constants/flags_hoenn_npcs.h").read_text() if (WT / "include/constants/flags_hoenn_npcs.h").exists() else ""
    syms = set()
    for p in (WT / "include/constants").glob("*.h"): syms.update(re.findall(r"\b[A-Z][A-Z0-9_]{2,}\b", p.read_text(errors="replace")))
    syms.update(re.findall(r"\b[A-Z][A-Z0-9_]{2,}\b", (WT / "asm/macros/event.inc").read_text()))
    byfile = {}
    keys = {}
    for s in stubs():
        pass
    n = 0
    for key in ent:
        fm, who = key.split(":")
        p = WT / "data/maps" / fm / "scripts.inc"
        t = byfile.setdefault(fm, p.read_text())
        m = json.loads((WT / "data/maps" / fm / "map.json").read_text())
        labs = re.findall(r"^(\w+)::?\s*$", t, re.M)
        slab = None
        for l in labs:
            if l.endswith("_EventScript_" + who) and l.startswith(fm + "_"): slab = l
        if slab is None: errs.append("%s: script label missing" % key); continue
        n += 1
        refs = [o["script"] for o in m.get("object_events", [])] + [b.get("script") for b in m.get("bg_events", [])]
        if slab not in refs: errs.append("%s: %s not referenced by map.json" % (key, slab))
        blk = re.search(r"^%s::\n((?:(?!^\w+::).*\n?)*)" % re.escape(slab), t, re.M)
        body = blk.group(1) if blk else ""
        if "Hoenn_Text_NpcStub" in body or "Hoenn_Text_SignStub" in body: errs.append("%s: still stub" % key)
        for r in re.findall(r"\b(\w+_(?:Text|EventScript)_\w+)\b", body):
            if r not in labs and r not in defined: errs.append("%s: undefined %s" % (key, r))
        for sym in re.findall(r"\b((?:ITEM|FLAG|VAR|SPECIES|MSGBOX)_[A-Z0-9_]+)\b", body):
            if sym not in syms and sym not in flags_h and sym not in labs: errs.append("%s: unknown symbol %s" % (key, sym))
        # texts owned by this entry
        for l in labs:
            if l.startswith(fm + "_Text_" + who):
                tb = re.search(r"^%s:\n((?:\t\.string .*\n?)+)" % re.escape(l), t, re.M)
                if not tb: errs.append("%s: text %s has no string" % (key, l)); continue
                txt = "".join(re.findall(r'\.string "(.*)"', tb.group(1)))
                if not txt.endswith("$"): errs.append("%s: %s missing $" % (key, l))
                for ch in "—–…": 
                    if ch in txt: errs.append("%s: %s forbidden char %r" % (key, l, ch))
                for seg in re.split(r"\\[nlp]", txt.rstrip("$")):
                    v = re.sub(r"\{[A-Z_0-9 ]+\}", "XXXXXXX", seg)
                    if len(v) > 36: errs.append("%s: %s line >36 (%d): %s" % (key, l, len(v), v))
                pages = txt.split("\\p")
                up = txt.upper()
                for w in GEN4:
                    if re.search(r"\b%s\b" % re.escape(w), up): errs.append("%s: Gen4+ species %s" % (key, w))
                for rx in BAD:
                    mm = re.search(rx, txt, re.I if rx.startswith(r"\b(MOM") is False and not rx.startswith(("\\bTEAM","\\{")) else 0)
                    if mm and not BAD_OK.search(txt): errs.append("%s: story word /%s/ in: %s" % (key, rx, txt[:90]))
    print("%d entries checked, %d errors" % (n, len(errs)))
    for e in errs: print("ERR", e)
    sys.exit(1 if errs else 0)
if __name__ == "__main__": main()
