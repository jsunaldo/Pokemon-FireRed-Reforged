#!/usr/bin/env python3
import re, sys, json
from hnpc_enum import *

def dec(lines):
    s = ""
    for l in lines:
        m = re.match(r'\.string "(.*)"$', l)
        if m: s += m.group(1)
    return s

def expand(lab, allb, seen, depth=0, out=None):
    if out is None: out = []
    if lab in seen or lab not in allb or depth > 6: return out
    seen.add(lab)
    body = allb[lab]
    if any(l.startswith(".string") for l in body):
        out.append("  TEXT %s: %s" % (lab, dec(body))); return out
    out.append("  [%s] %s" % (lab, " ; ".join(body)))
    for l in body:
        for r in re.findall(r"\b(\w+_(?:Text|EventScript)_\w+|EventScript_\w+|Text_\w+)\b", l):
            expand(r, allb, seen, depth + 1, out)
    return out

if __name__ == "__main__":
    allm = None
    for s in stubs():
        en, lab, body, allb = el_source(s)
        if body is None:
            print("## %s %s %s NOSRC %s" % (s["map"], s["label"], s["kind"], s.get("elobj"))); continue
        print("## %s %s %s EL=%s" % (s["map"], s["label"], s["kind"], lab))
        for l in expand(lab, allb, set()): print(l)
