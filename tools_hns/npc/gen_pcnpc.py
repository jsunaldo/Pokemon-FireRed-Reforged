#!/usr/bin/env python3
"""v3-pcnpc: port Crystal Legacy's Pokemon Center / mart / house / gate NPCs into the ambient-NPC specs.  Python 3.9.
Writes (or merges into) tools_hns/npc/specs/<Map>.json.  Idempotent: our additions sit between '@ pcnpc BEGIN' / '@ pcnpc END'
in the spec asm and are replaced on every run; objects are matched by script label.  Then run `python3 apply.py specs/<Map>.json`
for the maps this touches (NOT the whole tree, see BRIEF.md) and `python3 validate.py`.
Text is written as plain paragraphs; wrap() makes <=36-char lines with FR control codes."""
import json, textwrap, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
SPECS = HERE / "specs"

def wrap(paras):
    """paragraph strings -> .string lines (\\n first break, \\l later breaks, \\p between paragraphs, $ at end)"""
    out = []
    for pi, p in enumerate(paras):
        lines = textwrap.wrap(p, 36, break_long_words=False, break_on_hyphens=False)
        for li, ln in enumerate(lines):
            last_line = li == len(lines) - 1
            if last_line:
                end = "$" if pi == len(paras) - 1 else "\\p"
            else:
                end = "\\n" if li == 0 else "\\l"
            out.append('\t.string "%s%s"' % (ln, end))
    return "\n".join(out)

def text(label, paras):
    return "%s:\n%s\n" % (label, wrap(paras))

MV = {"down": "MOVEMENT_TYPE_FACE_DOWN", "up": "MOVEMENT_TYPE_FACE_UP", "left": "MOVEMENT_TYPE_FACE_LEFT", "right": "MOVEMENT_TYPE_FACE_RIGHT",
      "look": "MOVEMENT_TYPE_LOOK_AROUND", "wander": "MOVEMENT_TYPE_WANDER_AROUND", "lr": "MOVEMENT_TYPE_WALK_LEFT_AND_RIGHT",
      "ud": "MOVEMENT_TYPE_WALK_UP_AND_DOWN"}

class N:
    def __init__(self, who, gfx, x, y, mv, paras=None, rx=0, ry=0, kind="plain", **kw):
        self.who, self.gfx, self.x, self.y, self.mv, self.rx, self.ry, self.kind = who, gfx, x, y, mv, rx, ry, kind
        self.paras, self.kw = paras, kw

    def asm(self, M):
        s = "%s_EventScript_%s" % (M, self.who); t = "%s_Text_%s" % (M, self.who)
        k = self.kw
        if self.kind == "plain":
            return "%s::\n\tmsgbox %s, MSGBOX_NPC\n\tend\n\n%s" % (s, t, text(t, self.paras))
        if self.kind == "flag":     # k: cond = ("set", FLAG) | ("ge", VAR, n); paras = default, k['alt'] = text when cond true
            c = k["cond"]
            jump = "goto_if_set %s, %s_Alt" % (c[1], s) if c[0] == "set" else "goto_if_ge %s, %d, %s_Alt" % (c[1], c[2], s)
            return ("%s::\n\tlock\n\tfaceplayer\n\t%s\n\tmsgbox %s, MSGBOX_DEFAULT\n\trelease\n\tend\n\n%s_Alt:\n\tmsgbox %s_Alt, MSGBOX_DEFAULT\n\trelease\n\tend\n\n%s\n%s"
                    % (s, jump, t, s, t, text(t, self.paras), text(t + "_Alt", k["alt"])))
        if self.kind == "mon":
            return ("%s::\n\tlock\n\tfaceplayer\n\twaitse\n\tplaymoncry %s, CRY_MODE_NORMAL\n\tmsgbox %s, MSGBOX_DEFAULT\n\twaitmoncry\n\trelease\n\tend\n\n%s"
                    % (s, k["species"], t, text(t, self.paras)))
        if self.kind == "friend3":  # k: low/mid/high paragraph lists  (CL HappinessCheckScript buckets: <50, <150, else)
            return ("%s::\n\tlock\n\tfaceplayer\n\tspecialvar VAR_RESULT, GetLeadMonFriendship\n\tgoto_if_lt VAR_RESULT, 2, %s_Low\n\tgoto_if_lt VAR_RESULT, 4, %s_Mid\n"
                    "\tmsgbox %s_High, MSGBOX_DEFAULT\n\trelease\n\tend\n\n%s_Low:\n\tmsgbox %s_Low, MSGBOX_DEFAULT\n\trelease\n\tend\n\n%s_Mid:\n\tmsgbox %s_Mid, MSGBOX_DEFAULT\n\trelease\n\tend\n\n%s\n%s\n%s"
                    % (s, s, s, t, s, t, s, t, text(t + "_Low", k["low"]), text(t + "_Mid", k["mid"]), text(t + "_High", k["high"])))
        if self.kind == "friend7":  # k: intro paras, levels = 7 paragraph-lists
            lv = k["levels"]
            sw = "".join("\tcase %d, %s_L%d\n" % (i, s, i) for i in range(7))
            body = "".join("%s_L%d:\n\tmsgbox %s_L%d, MSGBOX_DEFAULT\n\trelease\n\tend\n\n" % (s, i, t, i) for i in range(7))
            texts = "".join(text("%s_L%d" % (t, i), lv[i]) + "\n" for i in range(7))
            return ("%s::\n\tlock\n\tfaceplayer\n\tmsgbox %s_Intro, MSGBOX_DEFAULT\n\tspecialvar VAR_RESULT, GetLeadMonFriendship\n\tswitch VAR_RESULT\n%s\tend\n\n%s%s%s"
                    % (s, t, sw, body, text(t + "_Intro", self.paras) + "\n", texts))
        if self.kind == "gift":     # k: item, intro (paras when lacking, with yes/no question), yes, after, noroom
            it = k["item"]
            return ("%s::\n\tlock\n\tfaceplayer\n\tcheckitem %s, 1\n\tgoto_if_eq VAR_RESULT, TRUE, %s_Have\n"
                    "\tmsgbox %s_Ask, MSGBOX_YESNO\n\tgoto_if_eq VAR_RESULT, NO, %s_No\n"
                    "\tcheckitemspace %s, 1\n\tgoto_if_eq VAR_RESULT, FALSE, %s_NoRoom\n\tmsgbox %s_Yes, MSGBOX_DEFAULT\n\tgiveitem %s, 1\n\tmsgbox %s_Gave, MSGBOX_DEFAULT\n\trelease\n\tend\n\n"
                    "%s_Have:\n\tmsgbox %s, MSGBOX_DEFAULT\n\trelease\n\tend\n\n%s_No:\n\tmsgbox %s_Refused, MSGBOX_DEFAULT\n\trelease\n\tend\n\n%s_NoRoom:\n\tmsgbox %s_NoRoomText, MSGBOX_DEFAULT\n\trelease\n\tend\n\n%s\n%s\n%s\n%s\n%s\n%s"
                    % (s, it, s, t, s, it, s, t, it, t, s, t, s, t, s, t,
                       text(t, self.paras), text(t + "_Ask", k["ask"]), text(t + "_Yes", k["yes"]), text(t + "_Gave", k["gave"]),
                       text(t + "_Refused", k["refused"]), text(t + "_NoRoomText", k["noroom"])))
        if self.kind == "raw":      # k: raw = asm template with {s} {t}; raw_paras = {suffix: paras} -> text labels {t}_<suffix>
            body = k["raw"].format(s=s, t=t)
            return "%s::\n%s\n\n%s" % (s, body.strip("\n"), "\n".join(text("%s_%s" % (t, a), pp) for a, pp in k["raw_paras"].items()))
        raise SystemExit("bad kind " + self.kind)

    def obj(self, M):
        return {"gfx": "OBJ_EVENT_GFX_" + self.gfx, "x": self.x, "y": self.y, "movement": MV[self.mv], "rx": self.rx, "ry": self.ry,
                "script": "%s_EventScript_%s" % (M, self.who)}

MAPS = {}
exec(open(HERE / "pcnpc_data.py").read())

BEGIN, END = "@ pcnpc BEGIN", "@ pcnpc END"
def merge(M, npcs):
    p = SPECS / (M + ".json")
    sp = json.loads(p.read_text()) if p.exists() else {"map": M, "objects": [], "asm": "", "gifts": [], "skips": []}
    mine = {n.obj(M)["script"] for n in npcs}
    # drop previous pcnpc objects + block
    sp["objects"] = [o for o in sp["objects"] if o["script"] not in mine]
    asm = sp.get("asm", "")
    if BEGIN in asm:
        a = asm.index(BEGIN); b = asm.index(END) + len(END)
        asm = asm[:a].rstrip() + "\n" + asm[b:].lstrip("\n")
    block = BEGIN + "\n\n" + "\n".join(n.asm(M) for n in npcs).rstrip() + "\n" + END + "\n"
    sp["asm"] = asm.rstrip() + "\n\n" + block if asm.strip() else "\n" + block
    sp["objects"] += [n.obj(M) for n in npcs]
    p.write_text(json.dumps(sp, indent=1, ensure_ascii=False) + "\n")
    print("wrote", p.name, len(npcs), "npcs")

for M, npcs in MAPS.items():
    merge(M, npcs)
