#!/usr/bin/env python3
"""Enumerate stub NPC/sign scripts in data/maps and pair each with its Emerald Legacy source. Python 3.9."""
import re, json, sys
from pathlib import Path
WT = Path(__file__).resolve().parent.parent.parent
EL = WT.parent / "Pokemon_Emerald_Legacy" / "data" / "maps"

def blocks(text):
    """label -> list of body lines (comments stripped, .string lines kept raw)"""
    out, cur = {}, None
    for ln in text.splitlines():
        m = re.match(r"^(\w+)::?\s*$", ln)
        if m:
            cur = m.group(1); out[cur] = []; continue
        if cur is None: continue
        s = ln.rstrip() if ".string" in ln else ln.split("@")[0].strip()
        if s.strip(): out[cur].append(s.strip())
    return out

def elname(frmap):
    if frmap.startswith("Hoenn") and (EL / frmap[5:]).is_dir() and not (EL / frmap).is_dir():
        return frmap[5:]
    return frmap

def stubs():
    res = []
    for d in sorted((WT / "data/maps").iterdir()):
        p = d / "scripts.inc"
        if not p.exists(): continue
        t = p.read_text()
        for m in re.finditer(r"^(\w+)::\n\tmsgbox (Hoenn_Text_(Npc|Sign)Stub), (\w+)", t, re.M):
            res.append({"map": d.name, "label": m.group(1), "kind": "npc" if m.group(3) == "Npc" else "sign", "mtype": m.group(4)})
    return res

def el_source(s):
    en = elname(s["map"])
    lab = s["label"]
    if en != s["map"]: lab = lab.replace(s["map"] + "_", en + "_", 1)
    p = EL / en / "scripts.inc"
    if not p.exists(): return en, lab, None, {}
    m = re.search(r"_EventScript_(Npc|Sign)Stub(\d+)$", s["label"])
    if m:
        j = json.loads((EL / en / "map.json").read_text())
        arr = j["object_events"] if m.group(1) == "Npc" else j["bg_events"]
        o = arr[int(m.group(2))]
        lab = o["script"]; s["elobj"] = o
    b = blocks(p.read_text())
    tp = EL / en / "text.inc"
    if tp.exists(): b.update({k: v for k, v in blocks(tp.read_text()).items() if k not in b})
    if lab not in b: b.update(GLOBAL())
    return en, lab, b.get(lab), b

_G = None
def GLOBAL():
    global _G
    if _G is None:
        _G = {}
        for q in (EL.parent / "scripts").glob("*.inc"): _G.update(blocks(q.read_text()))
        for q in EL.parent.glob("*.inc"): _G.update(blocks(q.read_text()))
        for q in EL.parent.glob("text/*.inc"): _G.update(blocks(q.read_text()))
    return _G

if __name__ == "__main__":
    out = []
    for s in stubs():
        en, lab, body, allb = el_source(s)
        s2 = dict(s, elmap=en, ellabel=lab, body=body)
        out.append(s2)
    json.dump(out, open(sys.argv[1], "w"), indent=1)
    print(len(out), sum(1 for o in out if o["body"] is None), "missing")
