#!/usr/bin/env python3
"""Trainer id sanity gate. Run from the repo root before every release:
    python3 tools_hns/check_trainer_ids.py
Fails (exit 1) if
  * a gTrainers entry or a trainerbattle_* script uses a SPECIAL trainer id (every `Special Trainer Ids` define in
    include/constants/trainers.h: TRAINER_SECRET_BASE 0x400, TRAINER_LINK_OPPONENT 0x800, TRAINER_UNION_ROOM 0xC00 ...).
    The battle code special-cases those ids (no party, secret-base intro, defeated flag never set), which is how Route 34's
    Camper TODD (id 1024 == TRAINER_SECRET_BASE) showed a 0-HP foe and re-challenged forever (beta 72).
  * two gTrainers entries resolve to the same numeric id, or an id is >= MAX_TRAINERS_COUNT (past the table / flag room),
  * a trainerbattle references a trainer that has no gTrainers entry."""
import re, glob, sys, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
defs = {}
for f in glob.glob('include/constants/*.h'):
    for name, val in re.findall(r'^#define\s+(TRAINER_\w+|MAX_TRAINERS_COUNT)\s+(.+?)\s*(?://.*)?$', open(f, errors='replace').read(), re.M):
        defs.setdefault(name, val.strip())

def ev(expr, depth=0):
    expr = expr.strip().strip('()')
    if depth > 20: return None
    m = re.fullmatch(r'(0x[0-9a-fA-F]+|\d+)', expr)
    if m: return int(expr, 0)
    m = re.fullmatch(r'(\w+)\s*([+-])\s*(\d+)', expr)
    if m:
        b = ev(m.group(1), depth + 1)
        return None if b is None else b + (int(m.group(3)) if m.group(2) == '+' else -int(m.group(3)))
    if re.fullmatch(r'\w+', expr) and expr in defs:
        return ev(defs[expr], depth + 1)
    return None

# special ids = the block under "Special Trainer Ids." in trainers.h
txt = open('include/constants/trainers.h').read()
blk = txt.split('Special Trainer Ids.')[1].split('\n\n')[0]
special = {n: ev(n) for n in re.findall(r'#define\s+(TRAINER_\w+)', blk)}
special_vals = {v: n for n, v in special.items()}
maxc = ev('MAX_TRAINERS_COUNT')
bad = 0
def fail(msg):
    global bad; bad += 1; print('FAIL', msg)

keys = {}
for f in sorted(glob.glob('src/data/trainers*.h')):
    for name in re.findall(r'^\s*\[(TRAINER_\w+)\]\s*=', open(f, errors='replace').read(), re.M):
        v = ev(name)
        if v is None: fail('%s: cannot resolve %s' % (f, name)); continue
        if v in keys and keys[v] != name: fail('duplicate id %d: %s and %s (gTrainers)' % (v, keys[v], name))
        keys.setdefault(v, name)
        if v in special_vals: fail('%s (%d) in gTrainers collides with special id %s' % (name, v, special_vals[v]))
        if maxc and v >= maxc: fail('%s (%d) >= MAX_TRAINERS_COUNT %d' % (name, v, maxc))
refs = 0
for f in glob.glob('data/**/*.inc', recursive=True) + glob.glob('data/**/*.s', recursive=True):
    for m in re.finditer(r'^\s*trainerbattle_\w+\s+(TRAINER_\w+|\d+)', open(f, errors='replace').read(), re.M):
        refs += 1
        v = ev(m.group(1))
        if v is None: fail('%s: cannot resolve %s' % (f, m.group(1))); continue
        if v in special_vals: fail('%s: trainerbattle %s (%d) is special id %s' % (f, m.group(1), v, special_vals[v]))
        if v not in keys: fail('%s: trainerbattle %s (%d) has no gTrainers entry' % (f, m.group(1), v))
print('checked %d gTrainers ids, %d trainerbattle refs, special ids %s' % (len(keys), refs, {n: hex(v) for n, v in special.items()}))
print('OK' if not bad else '%d problems' % bad)
sys.exit(1 if bad else 0)
