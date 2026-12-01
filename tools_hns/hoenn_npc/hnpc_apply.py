#!/usr/bin/env python3
"""Apply decisions/*.txt to data/maps/*/scripts.inc (replaces the shared stub scripts).  Python 3.9.
Entry grammar (blank lines/#comments ignored):
  == Map:ScriptLabelSuffix          key as printed by hnpc_dump2.py (script label after _EventScript_)
  T <src>                          msgbox with one text
  G ITEM QTY | <intro> | <done> [| <noroom>]    one-time gift (flag auto-allocated 1900..2047), after-give text = none
  S <reason> | <src>               skipped (engine feature missing): neutral text, logged
  M <reason>                       ASM: following lines (indented) are raw asm appended instead (custom); use rarely
<src> = @TextLabelSuffix [;; old => new ...]   (EL text, cleaned)   |   =raw text, '|' = new page, auto-wrapped   (use '/' for forced line break)
"""
import re, sys, json, textwrap
from pathlib import Path
from hnpc_enum import *
import hnpc_enum as E
HERE = Path(__file__).resolve().parent
FLAGS_H = WT / "include/constants/flags_hoenn_npcs.h"
ITEMS = (WT / "include/constants/items.h").read_text()

def fr_item(n):
    if re.search(r"#define %s\b" % n, ITEMS): return n
    m = re.match(r"ITEM_(TM|HM)_(\w+)$", n)
    if m:
        c = re.findall(r"#define (ITEM_%s\d+_%s)\b" % (m.group(1), m.group(2)), ITEMS)
        if len(c) == 1: return c[0]
    raise SystemExit("unknown item " + n)

def clean(t):
    t = t.replace("…", "...").replace("—", ", ").replace("–", "-")
    t = t.replace("’", "'").replace("‘", "'")
    return t

def wrap_par(s, width=36):
    s = s.replace("/", "\x00")
    lines = []
    for chunk in s.split("\x00"):
        lines += textwrap.wrap(chunk.strip(), width) or [""]
    return lines

def raw_to_text(raw):
    pages = []
    for para in raw.split("|"):
        para = para.strip()
        if not para: continue
        ls = wrap_par(para)
        out = ls[0]
        for i, l in enumerate(ls[1:], 1):
            out += ("\\n" if i == 1 else "\\l") + l
        pages.append(out)
    return "\\p".join(pages) + "$"

def fix_width(txt):
    """EL text -> keep as is if every segment <= 36, else rewrap that page"""
    out = []
    for page in txt.rstrip("$").split("\\p"):
        segs = re.split(r"\\[nl]", page)
        vis = [re.sub(r"\{[A-Z_0-9 ]+\}", "XXXXXXX", s) for s in segs]
        if all(len(v) <= 36 for v in vis): out.append(page); continue
        flat = " ".join(segs)
        ls = wrap_par(flat)
        o = ls[0]
        for i, l in enumerate(ls[1:], 1): o += ("\\n" if i == 1 else "\\l") + l
        out.append(o)
    return "\\p".join(out) + "$"

def el_text(allb, suffix, edits):
    cands = [k for k in allb if k.endswith("_Text_" + suffix) or k == suffix]
    cands = [c for c in cands if any(l.startswith(".string") for l in allb[c])]
    if not cands: raise SystemExit("EL text not found: " + suffix)
    s = ""
    for l in allb[cands[0]]:
        m = re.match(r'\.string "(.*)"$', l)
        if m: s += m.group(1)
    s = clean(s)
    for e in edits:
        a, b = e.split("=>"); s = s.replace(a.strip(), b.strip())
    s = s.rstrip("$")
    return fix_width(s + "$")

def parse_decisions(only=None):
    ent, cur = {}, None
    files = [Path(only)] if only else sorted((HERE / "decisions").glob("*.txt"))
    for p in files:
        for ln in p.read_text().splitlines():
            if not ln.strip() or ln.lstrip().startswith("#"): continue
            if ln.startswith("== "):
                cur = ln[3:].strip(); ent[cur] = []; continue
            ent[cur].append(ln.rstrip())
    return ent

def alloc_flags(names_needed, existing):
    used = set(existing.values())
    nxt = 1900
    for n in names_needed:
        if n in existing: continue
        while nxt in used: nxt += 1
        assert nxt <= 2047, "out of flags"
        existing[n] = nxt; used.add(nxt)
    return existing

def main():
    dry = None
    if "--dry" in sys.argv: dry = sys.argv[sys.argv.index("--dry") + 1]
    ent = parse_decisions(dry)
    allstubs = {}
    for s in stubs():
        allstubs["%s:%s" % (s["map"], s["label"].split("_EventScript_")[-1])] = s
    missing = [k for k in allstubs if k not in ent]
    bad = [k for k in ent if k not in allstubs]
    if bad: raise SystemExit("unknown keys: %s" % bad)
    flagfile = HERE / "flags_alloc.json"
    flags = json.loads(flagfile.read_text()) if flagfile.exists() else {}
    log = {"restored": [], "skipped": [], "gifts": []}
    newfiles = {}
    for key, lines in ent.items():
        s = allstubs[key]
        fm = s["map"]; ellab = s["label"]
        en, ellab, body, allb = el_source(s)
        who = key.split(":")[1]
        slab = s["label"]
        tbase = fm + "_Text_" + who
        mtype = "MSGBOX_NPC" if s["kind"] == "npc" else "MSGBOX_SIGN"
        def src(spec, name):
            spec = spec.strip()
            if spec.startswith("="): return raw_to_text(spec[1:])
            parts = spec.split(";;")
            return el_text(allb, parts[0].strip().lstrip("@"), parts[1:])
        cmd = lines[0]
        texts = []   # (label, text)
        asm = None
        if cmd.startswith("T "):
            txt = src(cmd[2:], "")
            texts.append((tbase, txt))
            asm = "%s::\n\tmsgbox %s, %s\n\tend\n" % (slab, tbase, mtype)
            log["restored"].append((fm, who, s["kind"]))
        elif cmd.startswith("S "):
            reason, spec = [x.strip() for x in cmd[2:].split("|", 1)]
            txt = src(spec, "")
            texts.append((tbase, txt))
            asm = "%s::\n\tmsgbox %s, %s\n\tend\n" % (slab, tbase, mtype)
            log["skipped"].append((fm, who, s["kind"], reason))
        elif cmd.startswith("G "):
            head, *rest = [x.strip() for x in cmd[2:].split("|")]
            item, qty = head.split()
            item = fr_item(item)
            fname = "FLAG_HNPC_" + re.sub(r"[^A-Z0-9]+", "_", (fm + "_" + who).upper())
            flags = alloc_flags([fname], flags)
            intro = src(rest[0], ""); done = src(rest[1], "")
            noroom = src(rest[2], "") if len(rest) > 2 else raw_to_text("Oh, your BAG is full.|Come back when you have room.")
            texts += [(tbase + "Intro", intro), (tbase + "Done", done), (tbase + "NoRoom", noroom)]
            asm = ("%s::\n\tlock\n\tfaceplayer\n\tgoto_if_set %s, %s_Done\n\tmsgbox %sIntro, MSGBOX_DEFAULT\n\tcheckitemspace %s, %s\n\tgoto_if_eq VAR_RESULT, FALSE, %s_NoRoom\n\tgiveitem %s, %s\n\tsetflag %s\n\trelease\n\tend\n\n"
                   "%s_Done::\n\tmsgbox %sDone, MSGBOX_DEFAULT\n\trelease\n\tend\n\n%s_NoRoom::\n\tmsgbox %sNoRoom, MSGBOX_DEFAULT\n\trelease\n\tend\n") % (
                   slab, fname, slab, tbase, item, qty, slab, item, qty, fname, slab, tbase, slab, tbase)
            log["gifts"].append((fm, who, item, qty, fname))
            log["restored"].append((fm, who, s["kind"]))
        elif cmd.startswith("A"):
            # raw asm block: lines until end; first line "A reason" ; labels given by author; stub label is replaced by block starting with it
            body_lines = lines[1:]
            asm = "\n".join((l.strip() if re.match(r"^\s*\w+::?\s*$", l) else ("\t" + l.strip() if l.strip() else "")) for l in body_lines) + "\n"
            for l in lines[1:]: pass
            log["restored"].append((fm, who, s["kind"]))
            texts = []
        else:
            raise SystemExit("bad command in %s: %s" % (key, cmd))
        newfiles.setdefault(fm, []).append((slab, s["mtype"], asm, texts))
    if dry:
        import hnpc_validate as V
        errs = []
        for fm, items in newfiles.items():
            for slab, mt, asm, texts in items:
                for lab, tx in texts: errs += V.check_text("%s" % lab, tx)
        print("dry run: %d entries, %d errors" % (len(ent), len(errs)))
        for e in errs: print("ERR", e)
        for k in missing: pass
        return
    # write files
    for fm, items in newfiles.items():
        p = WT / "data/maps" / fm / "scripts.inc"
        t = p.read_text()
        add = []
        for slab, mt, asm, texts in items:
            pat = re.compile(r"^%s::\n\tmsgbox Hoenn_Text_(?:Npc|Sign)Stub, \w+\n\tend\n" % re.escape(slab), re.M)
            if not pat.search(t):
                raise SystemExit("stub not found (already applied?): %s %s" % (fm, slab))
            t = pat.sub(lambda m: asm, t, count=1)
            for lab, tx in texts:
                add.append("%s:\n%s" % (lab, "".join('\t.string "%s"\n' % x for x in to_string_lines(tx))))
        t = t.rstrip("\n") + "\n\n" + "\n".join(add)
        p.write_text(t)
    # flags header
    out = ["// v3.0 Hoenn townsfolk gifts (branch v3-hoenn-npcs). FLAG_EXT_GENERAL(1900..2047) only. Generated by tools_hns/hoenn_npc/hnpc_apply.py\n"]
    for n, v in sorted(flags.items(), key=lambda x: x[1]):
        out.append("#define %-48s FLAG_EXT_GENERAL(%d)\n" % (n, v))
    FLAGS_H.write_text("".join(out))
    flagfile.write_text(json.dumps(flags, indent=1))
    json.dump(log, open(HERE / "apply_log.json", "w"), indent=1)
    print("applied", sum(len(v) for v in newfiles.values()), "entries;", "not covered:", len(missing))
    for k in missing[:400]: print("  MISSING", k)

def curl(tx):
    out, open_ = "", True
    for ch in tx:
        if ch == '"': out += "\u201c" if open_ else "\u201d"; open_ = not open_
        else: out += ch
    return out

def to_string_lines(tx):
    tx = curl(tx)
    """split a text into .string lines at each \\n / \\l boundary like the rest of the repo"""
    parts = re.split(r"(?<=\\n)|(?<=\\l)|(?<=\\p)", tx)
    return [p for p in parts if p]

if __name__ == "__main__":
    main()
