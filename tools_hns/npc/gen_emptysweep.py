#!/usr/bin/env python3
"""v3-emptysweep: fill enterable interiors that had nobody inside (see planning/empty_interiors_audit.md).  Python 3.9.
Reuses the N helper from gen_pcnpc.py, writes tools_hns/npc/specs/<Map>.json (block '@ pcnpc BEGIN/END' is reused by merge(); our NPCs
are keyed by script label so re-running is idempotent).  Then run `python3 apply.py specs/<Map>.json` for each map listed and validate.py.
usage: gen_emptysweep.py            (writes specs)"""
import json, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
src = (HERE / "gen_pcnpc.py").read_text()
head = src[:src.index("MAPS = {}")]
exec(head)
_obj = N.obj
def obj_with_hide(self, M):
    o = _obj(self, M)
    if self.kw.get("hide"): o["hide_flag"] = self.kw["hide"]
    return o
N.obj = obj_with_hide
MAPS = {}
exec(open(HERE / "emptysweep_data.py").read())
BEGIN, END = "@ pcnpc BEGIN", "@ pcnpc END"
def merge(M, npcs):
    p = SPECS / (M + ".json")
    sp = json.loads(p.read_text()) if p.exists() else {"map": M, "objects": [], "asm": "", "gifts": [], "skips": []}
    mine = {n.obj(M)["script"] for n in npcs}
    sp["objects"] = [o for o in sp["objects"] if o["script"] not in mine]
    asm = sp.get("asm", "")
    marker_b, marker_e = "@ emptysweep BEGIN", "@ emptysweep END"
    if marker_b in asm:
        a = asm.index(marker_b); b = asm.index(marker_e) + len(marker_e)
        asm = asm[:a].rstrip() + "\n" + asm[b:].lstrip("\n")
    block = marker_b + "\n\n" + "\n".join(n.asm(M) for n in npcs).rstrip() + "\n" + marker_e + "\n"
    sp["asm"] = asm.rstrip() + "\n\n" + block if asm.strip() else "\n" + block
    sp["objects"] += [n.obj(M) for n in npcs]
    p.write_text(json.dumps(sp, indent=1, ensure_ascii=False) + "\n")
    print("wrote", p.name, len(npcs), "npcs")
for M, npcs in MAPS.items():
    merge(M, npcs)
(HERE / "emptysweep_maps.txt").write_text("\n".join(MAPS) + "\n")
