"""Shared helpers for the Trick House port (v3 Hoenn Trick House job).  Python 3.9."""
import os, re, sys, json, struct
from pathlib import Path
HERE = Path(__file__).resolve().parent
WT = HERE.parent.parent
os.environ["HOENN_FR"] = str(WT)
sys.path.insert(0, str(HERE.parent)); sys.path.insert(0, str(HERE.parent / "htrain"))
import el

EL = Path(el.EL)
SHIFT = 128            # EL secondary metatile id + 128 = FR id (tileset_step.py)
STAIRS = 523 + SHIFT   # METATILE_TrickHousePuzzle_Stairs_Down
PUZ_ITEMS = {  # level (puzzles completed) -> prize item (Emerald Legacy's, all Gen 1-3)
    1: "ITEM_RARE_CANDY", 2: "ITEM_TIMER_BALL", 3: "ITEM_HARD_STONE", 4: "ITEM_SMOKE_BALL",
    5: "ITEM_TM12_TAUNT", 6: "ITEM_MAGNET", 7: "ITEM_PP_MAX"}
# trainers per puzzle (EL consts TRAINER_<NAME>); FR consts TRAINER_HTRICK_<NAME>
PUZ_TRAINERS = {2: ["TED", "PAUL", "GEORGIA"], 3: ["JUSTIN", "MARTHA", "ALAN"], 4: ["CORA", "PAULA", "YUJI"],
                6: ["SOPHIA", "BENNY", "SEBASTIAN"], 7: ["JOSHUA", "PATRICIA", "ALEXIS", "MARIELA", "ALVARO", "EVERETT"],
                8: ["VINCENT", "KEIRA", "LEROY"]}
TRAINER_FIRST = 2160


def clean(s):
    return el.clean_text(s)


def wrap_para(txt, width=34):
    """Greedy re-wrap of one paragraph (no \\p) to <= width chars per line; returns [(line)]"""
    words = txt.split(" ")
    lines, cur = [], ""
    for w in words:
        if not cur:
            cur = w
        elif len(cur) + 1 + len(w) <= width:
            cur += " " + w
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def parse_string_lines(lines):
    """['.string "abc\\n"', ...] -> single raw string (EL escapes kept, '$' stripped)"""
    out = ""
    for l in lines:
        m = re.match(r'^\s*\.string\s+"(.*)"\s*$', l)
        assert m, l
        out += m.group(1)
    assert out.endswith("$"), out
    return out[:-1]


def disp_len(l):
    return len(l.replace("{PLAYER}", "XXXXXXX").replace("{STR_VAR_1}", "XXXXXXXX"))


def reflow(raw, width=34):
    """EL string (with \\n \\l \\p, {PLAYER}) -> FR .string lines.  A paragraph keeps Emerald's own line breaks when every line already fits
    (<= width chars, {PLAYER} counted as 7); otherwise it is re-wrapped greedily."""
    raw = clean(raw)
    if raw.endswith("$"):
        raw = raw[:-1]
    paras = raw.split("\\p")
    out = []
    for pi, p in enumerate(paras):
        parts = re.split(r"(\\n|\\l)", p)
        lines = parts[0::2]
        if max(disp_len(l) for l in lines) <= width:
            s = p
        else:
            flat = re.sub(r"\s+", " ", re.sub(r"\\[nl]", " ", p)).strip()
            ls = wrap_para(flat, width)
            s = ""
            for i, l in enumerate(ls):
                s += l if i == 0 else ("\\n" if i == 1 else "\\l") + l
        out.append(s + ("\\p" if pi < len(paras) - 1 else "$"))
    lines = []
    for o in out:
        for part in re.split(r"(?<=\\n)|(?<=\\l)", o):
            lines.append(part)
    return "\n".join('\t.string "%s"' % l for l in lines)


def el_text_blocks(path):
    """label -> raw string for every text label of an EL scripts.inc"""
    t = Path(path).read_text()
    d = {}
    for m in re.finditer(r"^(\w+)::?\n((?:\t\.string.*\n)+)", t, re.M):
        d[m.group(1)] = parse_string_lines(m.group(2).splitlines())
    return d


def text_def(label, raw):
    return "%s:\n%s\n" % (label, reflow(raw))


def el_blocks(path):
    """label -> body text, for every '::' script label of an EL scripts.inc (in file order)"""
    t = Path(path).read_text()
    out = []
    for m in re.finditer(r"^(\w+)::\n((?:(?:[ \t]+.*)?\n)*)", t, re.M):
        out.append((m.group(1), m.group(2)))
    return out


def mt_names():
    d = el.el_metatile_consts()
    return {k: v + SHIFT for k, v in d.items() if k.startswith("METATILE_TrickHousePuzzle_")}


def subst_metatiles(body):
    names = mt_names()
    return re.sub(r"METATILE_TrickHousePuzzle_\w+", lambda m: str(names[m.group(0)]), body)
