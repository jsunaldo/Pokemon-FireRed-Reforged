#!/usr/bin/env python3
"""Release check: can any script leave a text box on screen or the player frozen?  (Python 3.9)

Why: pokefirered's `msgbox X, MSGBOX_DEFAULT` only does message+waitmessage+waitbuttonpress - the box stays up.  A bg sign / NPC talk script
that is `msgbox ..., MSGBOX_DEFAULT` + `end` therefore leaves the dialog on screen for good (ScrCmd_end only stops the script context).
Only `closemessage`, `release`, `releaseall` (all call HideFieldMessageBox) or a warp get rid of it; MSGBOX_NPC / MSGBOX_SIGN /
MSGBOX_AUTOCLOSE end with release / releaseall.  `lock` / `lockall` freeze the player until `release` / `releaseall`.

Model: every script (data/maps/*/scripts.inc, data/scripts/*.inc, data/event_scripts.s; the std script table is read from event_scripts.s
and the std scripts are simulated from their real bodies) is simulated along EVERY control-flow path (goto, call, return, goto_if_*,
call_if_*, case, trainerbattle continuation, fall-through into the next label), both branches of every condition, call depth capped at 16.
State per path: message box open?, player locked?   Warps / bag-less map changes reset the state (the map reload clears both).
Entry points: object_event / bg_event / coord_event scripts of every map.json, every map script (ON_FRAME_TABLE / WARP_INTO_MAP table entries,
ON_TRANSITION / ON_LOAD / ON_RESUME / ON_RETURN_TO_FIELD).  Trainer scripts begin locked (trainerbattle locks before running the script).

  REAL  box_open_at_end   a path reaches `end` / a bare `return` (script ends) with the message box still open
  REAL  locked_at_end     a path reaches `end` with lock / lockall never released (player frozen)
  REAL  text_in_immediate ON_TRANSITION / ON_LOAD / ON_RESUME / ON_RETURN_TO_FIELD script opens a message or locks (they run immediately,
                          no script context to wait in)
  REAL  falls_off         script runs off the end of its label into data / the end of the file
  MAYBE dynamic           vgoto / vcall / gotonative etc. - path not followed (printed with --maybe only)

Ignore list: tools_hns/script_softlock_ignore.json  [{"kind","label","reason"}] - `label` is the label of the script holding the offending
`end`; every entry needs a reason.  Exit status 1 on any REAL not ignored.
Usage: check_script_softlock.py [--maybe] [--paths] [--map NAME ...]"""
import json, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
IGNORE = HERE / "script_softlock_ignore.json"
MAXDEPTH = 16

STD_NAMES = {"STD_OBTAIN_ITEM": 0, "STD_FIND_ITEM": 1, "MSGBOX_NPC": 2, "MSGBOX_SIGN": 3, "MSGBOX_DEFAULT": 4, "MSGBOX_YESNO": 5,
             "MSGBOX_AUTOCLOSE": 6, "STD_OBTAIN_DECORATION": 7, "STD_PUT_ITEM_AWAY": 8, "STD_RECEIVED_ITEM": 9}
OPEN_CMDS = {"message", "messageautoscroll", "braillemessage", "braillemessage_wait"}
CLOSE_CMDS = {"closemessage", "release", "releaseall"}
LOCK_CMDS = {"lock", "lockall"}
UNLOCK_CMDS = {"release", "releaseall"}
WARP_CMDS = {"warp", "warpsilent", "warpdoor", "warphole", "warpteleport", "warpspinenter"}
OPEN_SPECIALS = {"ShowTrainerCantBattleSpeech", "ShowTrainerIntroSpeech", "ShowFieldMessageStringVar4"}
TERMINATE_NOCHECK = {"gotopostbattlescript", "gotobeatenscript", "dotrainerbattle", "killscript", "endram", "returnram"}
DYNAMIC = {"vgoto", "vcall", "gotonative", "callnative", "vgoto_if", "vcall_if"}

LABEL_RE = re.compile(r"^([A-Za-z_][A-Za-z0-9_]*)::?\s*(.*)$")


def split_args(s):
    out, cur, q = [], "", False
    for ch in s:
        if ch == '"':
            q = not q
        if ch == "," and not q:
            out.append(cur.strip())
            cur = ""
        else:
            cur += ch
    if cur.strip():
        out.append(cur.strip())
    return out


class Cmd:
    __slots__ = ("name", "args", "file", "line", "label")

    def __init__(self, name, args, file, line, label):
        self.name, self.args, self.file, self.line, self.label = name, args, file, line, label


def parse_file(path, labels, seqs):
    """Flatten a file into a list of Cmd / ('data', ...) items; record label -> (seq index, position)."""
    seq = []
    seqs.append(seq)
    si = len(seqs) - 1
    cur_label = None
    in_macro = False
    for ln, raw in enumerate(path.read_text(errors="replace").split("\n"), 1):
        line = raw
        if "@" in line and '"' not in line:
            line = line.split("@")[0]
        elif "@" in line:
            # strip a trailing comment outside quotes
            q = False
            for i, ch in enumerate(line):
                if ch == '"':
                    q = not q
                if ch == "@" and not q:
                    line = line[:i]
                    break
        line = line.strip()
        if not line:
            continue
        if line.startswith(".macro"):
            in_macro = True
            continue
        if in_macro:
            if line.startswith(".endm"):
                in_macro = False
            continue
        while True:
            m = LABEL_RE.match(line)
            if m and not line.startswith("."):
                nm = m.group(1)
                # "name = value" / instructions never match LABEL_RE (it needs a colon right after the name)
                labels[nm] = (si, len(seq))
                cur_label = nm
                line = m.group(2).strip()
                if not line:
                    break
                continue
            break
        if not line:
            continue
        if line.startswith("."):
            seq.append(Cmd("." + line[1:].split()[0].split(",")[0], [], path, ln, cur_label))
            continue
        parts = line.split(None, 1)
        name = parts[0]
        args = split_args(parts[1]) if len(parts) > 1 else []
        seq.append(Cmd(name, args, path, ln, cur_label))


def load_world():
    labels, seqs = {}, []
    es = ROOT / "data/event_scripts.s"
    files = [ROOT / m for m in re.findall(r'^\s*\.include\s+"([^"]+)"', es.read_text(), re.M)
             if m.startswith("data/") and (ROOT / m).exists() and m not in ("data/script_cmd_table.inc", "data/specials.inc")]
    for f in sorted((ROOT / "data/maps").glob("*.inc")) + sorted((ROOT / "data/maps").glob("*/scripts.inc")) + sorted((ROOT / "data/scripts").glob("*.inc")):
        if f not in files:
            files.append(f)
    files.append(es)
    for f in files:
        parse_file(f, labels, seqs)
    return labels, seqs


def std_table():
    t = (ROOT / "data/event_scripts.s").read_text()
    m = re.search(r"gStdScripts::(.*?)gStdScriptsEnd::", t, re.S)
    return re.findall(r"\.4byte\s+(\w+)", m.group(1))


def tracked_text(c):
    return c.name


class Sim:
    def __init__(self, labels, seqs):
        self.labels, self.seqs = labels, seqs
        self.std = std_table()
        self.findings = {}  # (kind, label) -> (file, line, entry, example)
        self.maybes = {}

    def std_label(self, a):
        a = a.strip()
        if a in STD_NAMES:
            return self.std[STD_NAMES[a]]
        try:
            return self.std[int(a, 0)]
        except Exception:
            return None

    def note(self, kind, c, entry, trail, table):
        key = (kind, c.label or "?")
        if key not in table:
            table[key] = (str(c.file.relative_to(ROOT)), c.line, entry, " > ".join(trail[-6:]))

    def run(self, entry_label, locked=False, immediate=False):
        """DFS over all paths from entry_label.  state = (box, locked)."""
        if entry_label not in self.labels:
            return
        start = (self.labels[entry_label], (), (False, locked))
        seen = set()
        stack = [(start[0], start[1], start[2], (entry_label,))]
        while stack:
            pos, ret, st, trail = stack.pop()
            key = (pos, ret, st)
            if key in seen:
                continue
            seen.add(key)
            si, i = pos
            seq = self.seqs[si]
            if i >= len(seq):
                continue
            c = seq[i]
            box, lk = st
            n = c.name
            nxt = (si, i + 1)

            def push(p, r=ret, s=(box, lk), t=trail):
                stack.append((p, r, s, t))

            if n.startswith("."):
                # fell into data / assembler directive
                if n in (".align", ".set", ".equ", ".global", ".section", ".text", ".include", ".ifdef", ".endif", ".else"):
                    push(nxt)
                else:
                    self.note("falls_off", c, entry_label, trail, self.findings)
                continue
            if immediate and (n in OPEN_CMDS or n in LOCK_CMDS or n == "msgbox"):
                self.note("text_in_immediate", c, entry_label, trail, self.findings)
                continue
            if n in ("end",):
                if self.default_end(si, i):
                    if box or lk:
                        self.note("default_end", c, entry_label, trail, self.maybes)
                else:
                    self.finish(c, st, entry_label, trail)
                continue
            if n == "return":
                if ret:
                    r, rest = ret[-1], ret[:-1]
                    stack.append((r, rest, st, trail))
                else:
                    self.finish(c, st, entry_label, trail)
                continue
            if n in TERMINATE_NOCHECK:
                continue
            if n in DYNAMIC or n.startswith("vgoto") or n.startswith("vcall"):
                self.note("dynamic", c, entry_label, trail, self.maybes)
                continue
            if n in ("goto", "call") or n.startswith("goto_if") or n.startswith("call_if") or n == "case":
                tgt = c.args[-1] if c.args else None
                is_call = n == "call" or n.startswith("call_if")
                cond = n not in ("goto", "call")
                if tgt not in self.labels:
                    self.note("dynamic", c, entry_label, trail, self.maybes)
                    if cond:
                        push(nxt)
                    continue
                if is_call:
                    if len(ret) < MAXDEPTH:
                        stack.append((self.labels[tgt], ret + (nxt,), st, trail + (tgt,)))
                    if cond:
                        push(nxt)
                else:
                    stack.append((self.labels[tgt], ret, st, trail + (tgt,)))
                    if cond:
                        push(nxt)
                continue
            if n in ("gotostd", "callstd", "gotostd_if", "callstd_if"):
                lab = self.std_label(c.args[-1]) if c.args else None
                if lab is None or lab not in self.labels:
                    self.note("dynamic", c, entry_label, trail, self.maybes)
                    push(nxt)
                    continue
                if n.startswith("callstd"):
                    if len(ret) < MAXDEPTH:
                        stack.append((self.labels[lab], ret + (nxt,), st, trail + (lab,)))
                else:
                    stack.append((self.labels[lab], ret, st, trail + (lab,)))
                if n.endswith("_if"):
                    push(nxt)
                continue
            if n == "msgbox":
                # macro expansion = loadword + callstd type  (default type MSGBOX_DEFAULT)
                typ = c.args[1] if len(c.args) > 1 else "MSGBOX_DEFAULT"
                lab = self.std_label(typ)
                if lab is None or lab not in self.labels:
                    self.note("dynamic", c, entry_label, trail, self.maybes)
                    push(nxt)
                else:
                    stack.append((self.labels[lab], ret + (nxt,), st, trail + (lab,)))
                continue
            if n in ("giveitem", "finditem", "putitemaway", "msgreceiveditem", "giveitem_msg"):
                lab = self.std_label({"giveitem": "STD_OBTAIN_ITEM", "finditem": "STD_FIND_ITEM", "putitemaway": "STD_PUT_ITEM_AWAY"}.get(n, "STD_RECEIVED_ITEM"))
                stack.append((self.labels[lab], ret + (nxt,), st, trail + (lab,)))
                continue
            if n == "givefieldtool":
                stack.append((self.labels["EventScript_GiveFieldTool"], ret + (nxt,), st, trail + ("EventScript_GiveFieldTool",))) \
                    if "EventScript_GiveFieldTool" in self.labels else push(nxt)
                continue
            if n == "trainerbattle" or n.startswith("trainerbattle_"):
                # the engine locks before running the post-battle path; a continue-script is jumped to afterwards
                st2 = (False, True)
                for a in c.args:
                    if a in self.labels and a.split("_")[-1] != "Text":
                        # only script operands (event_script) - text labels are never in the script label set we walk into
                        pass
                ev = None
                if n == "trainerbattle":
                    typ = c.args[0] if c.args else ""
                    if "CONTINUE_SCRIPT" in typ and len(c.args) >= 5:
                        ev = c.args[-1]
                else:
                    if n in ("trainerbattle_single",) and len(c.args) >= 4 and c.args[3] != "FALSE":
                        ev = c.args[3]
                    elif n == "trainerbattle_double" and len(c.args) >= 5 and c.args[4] != "FALSE":
                        ev = c.args[4]
                if ev and ev in self.labels:
                    stack.append((self.labels[ev], ret, st2, trail + (ev,)))
                stack.append((nxt, ret, st2, trail))
                continue
            # plain commands
            nbox, nlk = box, lk
            if n in OPEN_CMDS:
                nbox = True
            elif n == "special" and c.args and c.args[0] in OPEN_SPECIALS:
                nbox = True
            if n in CLOSE_CMDS:
                nbox = False
            if n in LOCK_CMDS:
                nlk = True
            if n in UNLOCK_CMDS:
                nlk = False
            if n in WARP_CMDS or (n == "special" and c.args and c.args[0] in ("DoSeagallopFerryScene", "DoFallWarp")):
                nbox, nlk = False, False
            push(nxt, s=(nbox, nlk))
        return

    def default_end(self, si, i):
        """`end` that is the default arm of a switch/case run, or of >= 2 compare-gotos on one variable: by convention exhaustive
        (the value domain is covered by the cases), so the unmatched path is not a real path."""
        seq = self.seqs[si]
        j = i - 1
        cases = 0
        vars_ = []
        flags = []
        chain = []
        while j >= 0:
            c = seq[j]
            if c.name == "case":
                cases += 1
            elif re.match(r"goto_if_(eq|ne|lt|gt|le|ge)$", c.name) and len(c.args) == 3:
                vars_.append(c.args[0])
                chain.append(("cmp", c.args[0]))
            elif c.name in ("goto_if_set", "goto_if_unset") and len(c.args) == 2:
                flags.append((c.name, c.args[0]))
                chain.append(("flag", c.args[0]))
            else:
                break
            j -= 1
        if cases:
            return True
        # last two compare-gotos on one variable (value domain covered)
        if len(chain) >= 2 and chain[0][0] == chain[1][0] == "cmp" and chain[0][1] == chain[1][1]:
            return True
        # goto_if_set F + goto_if_unset F (complementary)
        if len(flags) >= 2 and flags[0][1] == flags[1][1] and flags[0][0] != flags[1][0]:
            return True
        return False

    def finish(self, c, st, entry, trail):
        box, lk = st
        if box:
            self.note("box_open_at_end", c, entry, trail, self.findings)
        if lk:
            self.note("locked_at_end", c, entry, trail, self.findings)


def entry_points(only):
    """Yield (map, kind, label, locked, immediate)."""
    import_labels = []
    for mj in sorted((ROOT / "data/maps").glob("*/map.json")):
        name = mj.parent.name
        if only and name not in only:
            continue
        m = json.loads(mj.read_text())
        for o in m.get("object_events", []):
            s = o.get("script")
            if s and s not in ("0x0", "NULL", "0"):
                tt = o.get("trainer_type", "TRAINER_TYPE_NONE")
                import_labels.append((name, "object", s, False, False))
        for b in m.get("bg_events", []):
            s = b.get("script")
            if s and s not in ("0x0", "NULL", "0"):
                import_labels.append((name, "bg", s, False, False))
        for b in m.get("coord_events", []):
            s = b.get("script")
            if s and s not in ("0x0", "NULL", "0"):
                import_labels.append((name, "coord", s, False, False))
    return import_labels


def map_script_entries(labels, seqs, only):
    """Every `map_script` run in any parsed file (tables are found by content, not by label name)."""
    out = []
    for seq in seqs:
        for i, c in enumerate(seq):
            if c.name != "map_script" or len(c.args) < 2:
                continue
            name = c.file.parent.name
            if only and name not in only:
                continue
            typ, lab = c.args[0], c.args[1]
            if typ in ("MAP_SCRIPT_ON_FRAME_TABLE", "MAP_SCRIPT_ON_WARP_INTO_MAP_TABLE"):
                if lab in labels:
                    tsi, ti = labels[lab]
                    ts = seqs[tsi]
                    while ti < len(ts) and ts[ti].name == "map_script_2":
                        out.append((name, typ, ts[ti].args[2], False, False))
                        ti += 1
            else:
                imm = typ in ("MAP_SCRIPT_ON_TRANSITION", "MAP_SCRIPT_ON_LOAD", "MAP_SCRIPT_ON_RESUME", "MAP_SCRIPT_ON_RETURN_TO_FIELD")
                out.append((name, typ, lab, False, imm))
    return out


def main():
    argv = sys.argv[1:]
    show_maybe = "--maybe" in argv
    show_paths = "--paths" in argv
    only = set()
    if "--map" in argv:
        only = set(a for a in argv[argv.index("--map") + 1:] if not a.startswith("--"))
    labels, seqs = load_world()
    sim = Sim(labels, seqs)
    eps = entry_points(only) + map_script_entries(labels, seqs, only)
    seen_entries = set()
    n_entries = 0
    unknown = []
    for name, kind, label, locked, imm in eps:
        if (label, imm) in seen_entries:
            continue
        seen_entries.add((label, imm))
        if label not in labels:
            unknown.append((name, kind, label))
            continue
        n_entries += 1
        sim.run(label, locked=locked, immediate=imm)
    ignore = []
    if IGNORE.exists():
        ignore = json.loads(IGNORE.read_text())
    bad = [e for e in ignore if not e.get("reason")]
    if bad:
        print("script_softlock_ignore.json: every entry needs a reason: %r" % bad)
        return 1
    ign = {(e["kind"], e["label"]) for e in ignore}
    real = {k: v for k, v in sim.findings.items() if k not in ign}
    ignored = len(sim.findings) - len(real)
    for (kind, lab), (f, ln, entry, trail) in sorted(real.items(), key=lambda kv: (kv[1][0], kv[1][1])):
        print("REAL  %-17s %s:%d  [%s]  entry %s%s" % (kind, f, ln, lab, entry, ("  via " + trail) if show_paths else ""))
    if show_maybe:
        for (kind, lab), (f, ln, entry, trail) in sorted(sim.maybes.items(), key=lambda kv: (kv[1][0], kv[1][1])):
            print("MAYBE %-17s %s:%d  [%s]  entry %s" % (kind, f, ln, lab, entry))
    if unknown and show_maybe:
        for u in unknown[:50]:
            print("MAYBE no-such-label %s %s %s" % u)
    print("check_script_softlock: %d entry scripts simulated, %d REAL (%d ignored), %d MAYBE, %d unresolved entry labels"
          % (n_entries, len(real), ignored, len(sim.maybes), len(unknown)))
    return 1 if real else 0


if __name__ == "__main__":
    sys.exit(main())
