#!/usr/bin/env python3
"""Compact review dump: id, script outline, reachable texts."""
import re, sys
from hnpc_enum import *
import hnpc_enum as E

def dec(lines):
    s = ""
    for l in lines:
        m = re.match(r'\.string "(.*)"$', l)
        if m: s += m.group(1)
    return s

def walk(lab, allb, glob, seen, out, depth=0):
    if lab in seen or depth > 5: return
    seen.add(lab)
    body = allb.get(lab)
    if body is None:
        out.append(("G", lab, None)); return
    if lab in glob and lab not in out_local(allb):
        pass
    if any(l.startswith(".string") for l in body):
        out.append(("T", lab, dec(body))); return
    cmds = [l for l in body if l.split()[0] not in ("lock", "faceplayer", "release", "end", "lockall", "releaseall", "closemessage", "waitmovement", "waitstate")]
    out.append(("S", lab, "; ".join(cmds)))
    for l in body:
        for r in re.findall(r"[ ,](\w+)(?:,|$)", " " + l.replace(", ", ",")):
            if r in allb and r != lab: walk(r, allb, glob, seen, out, depth + 1)
def out_local(allb): return allb

if __name__ == "__main__":
    only_flags = [a for a in sys.argv[1:] if a.startswith('-')]
    only = [a for a in sys.argv[1:] if not a.startswith('-')]
    keyset = None
    for o in list(only):
        if o.endswith('.txt'):
            keyset = set(l.strip() for l in open(o) if l.strip()); only.remove(o)
    glob = E.GLOBAL()
    for i, s in enumerate(stubs()):
        en, lab, body, allb = el_source(s)
        key = "%s:%s" % (s["map"], s["label"].split("_EventScript_")[-1])
        if keyset is not None and key not in keyset: continue
        if only and not any(o in key for o in only): continue
        if body is None:
            print("## %s %s NOSRC %s" % (key, s["kind"], s.get("elobj", {}).get("script"))); continue
        out = []
        walk(lab, allb, glob, set(), out)
        blob = " ".join(str(x[2]) for x in out)
        tag = None
        for rx, tg in ((r"POKEBLOCK|BLENDER|Blender|pokeblock", "BLENDER"), (r"BufferTrendyPhrase|EASY_CHAT", "TREND"), (r"showcontestpainting|frontier|FRONTIER", "CONTESTSIGN"),
                       (r"playslotmachine", "SLOT"), (r"SECRET BASE|SECRET_BASE|secretbase", "SECRETBASE"), (r"_TUTOR|MoveTutor|MOVE_TUTOR", "TUTOR"), (r"IsTrendyPhrase|trendy", "TREND"),
                       (r"getpokenews|POKENAV|POKéNAV|MATCH CALL|pokenav", "POKENAV"), (r"pokemartdecoration|DECOR_", "DECOR"), (r"dotimebasedevents", "CLOCK")):
            if re.search(rx, blob): tag = tg; break
        if tag and "-t" not in only_flags: print("## %s %s TAG=%s" % (key, s["kind"], tag)); continue
        print("## %s %s (%s)" % (key, s["kind"], lab.split("_EventScript_")[-1]))
        n = 0
        for k, l, t in out:
            n += len(str(t))
            if n > 1500: print("  ...cut"); break
            if k == "T": print("  T %s: %s" % (l.split("_Text_")[-1], t))
            elif k == "G": print("  G %s" % l)
            else:
                t2 = re.sub(r"msgbox \w+_Text_(\w+), \w+", r"msgbox \1", t)
                t2 = re.sub(r"\b\w+_(EventScript|Text)_", "", t2)
                print("  S %s: %s" % (l.split("_EventScript_")[-1], t2[:230]))
