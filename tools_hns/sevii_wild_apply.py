#!/usr/bin/env python3
"""Apply the Sevii wild-encounter revamp (Jason 2026-12-07) to src/data/wild_encounters.json, FireRed + LeafGreen tables.
Plan source: ../planning/sevii_wild_data.py (ISLANDS). Each proposed (species, chance, lo, hi) list is split into FireRed's
fixed slot rates by exact subset sums."""
import json, os, re, sys, itertools
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PLAN = os.path.join(ROOT, '..', 'planning', 'sevii_wild_data.py')
src = open(PLAN).read().split('out = []')[0]
ns = {'__file__': PLAN}; exec(src, ns); ISLANDS = ns['ISLANDS']
J = os.path.join(ROOT, 'src/data/wild_encounters.json'); d = json.load(open(J)); g = d['wild_encounter_groups'][0]
F = {f['type']: f for f in g['fields']}
names = {}
for l in open(os.path.join(ROOT, 'include/constants/species.h')):
    m = re.match(r'#define (SPECIES_\w+)\s+\d+', l)
    if m: names[m.group(1)] = 1
def const(s):
    c = 'SPECIES_' + s.upper().replace(' ♂', '_M').replace(' ♀', '_F').replace('.', '').replace("'", '').replace(' ', '_')
    assert c in names, c; return c
def split(rows, rates):
    """assign slot indices to species so each species' slot rates sum to its chance"""
    idx = list(range(len(rates))); out = [None] * len(rates)
    rows = sorted(rows, key=lambda r: -r[1])
    def rec(k, free):
        if k == len(rows): return not free
        sp, pct = rows[k][0], rows[k][1]
        for n in range(1, len(free) + 1):
            for combo in itertools.combinations(free, n):
                if sum(rates[i] for i in combo) == pct:
                    for i in combo: out[i] = rows[k]
                    if rec(k + 1, [i for i in free if i not in combo]): return True
        return False
    assert rec(0, idx), ('no slot split', rows, rates)
    return [{'min_level': r[2], 'max_level': r[3], 'species': const(r[0])} for r in out]
ROD = {'Old Rod': 'old_rod', 'Good Rod': 'good_rod', 'Super Rod': 'super_rod'}
DEF_RATE = {'land_mons': 21, 'water_mons': 4, 'rock_smash_mons': 20, 'fishing_mons': 10}
EXPAND = {'FIVE_ISLAND_LOST_CAVE_ROOM1': ['FIVE_ISLAND_LOST_CAVE_ROOM%d' % i for i in range(1, 15)],
          'SEVEN_ISLAND_TANOBY_RUINS_MONEAN_CHAMBER': ['SEVEN_ISLAND_TANOBY_RUINS_%s_CHAMBER' % c for c in ('MONEAN', 'LIPTOO', 'WEEPTH', 'DILFORD', 'SCUFIB', 'RIXY', 'VIAPOIS')]}
SKIP = {'FIVE_ISLAND_LOST_CAVE_ROOM2', 'FIVE_ISLAND_LOST_CAVE_ROOM11'}
dropped = []; touched = 0
for isl, when, areas in ISLANDS:
    for name, maps, cave, prop, note in areas:
        ms = []
        for m in maps:
            if m in SKIP: continue
            ms += EXPAND.get(m, [m])
        for m in ms:
            ents = [e for e in g['encounters'] if e['map'] == 'MAP_' + m]
            assert ents, m
            if m == 'SIX_ISLAND_ALTERING_CAVE':   # 9 rotating tables: keep species, set levels
                for e in ents:
                    for x in e['land_mons']['mons']: x['min_level'], x['max_level'] = 44, 48
                    touched += 1
                continue
            for e in ents:
                newkeys = set()
                land = prop.get('Grass') or prop.get('Cave')
                if land: e.setdefault('land_mons', {'encounter_rate': DEF_RATE['land_mons']})['mons'] = split(land, F['land_mons']['encounter_rates']); newkeys.add('land_mons')
                if 'Surf' in prop: e.setdefault('water_mons', {'encounter_rate': DEF_RATE['water_mons']})['mons'] = split(prop['Surf'], F['water_mons']['encounter_rates']); newkeys.add('water_mons')
                if 'Rock Smash' in prop: e.setdefault('rock_smash_mons', {'encounter_rate': DEF_RATE['rock_smash_mons']})['mons'] = split(prop['Rock Smash'], F['rock_smash_mons']['encounter_rates']); newkeys.add('rock_smash_mons')
                if any(k in prop for k in ROD):
                    f = F['fishing_mons']; mons = [None] * len(f['encounter_rates'])
                    for rn, key in ROD.items():
                        ix = f['groups'][key]
                        for i, slot in zip(ix, split(prop[rn], [f['encounter_rates'][i] for i in ix])): mons[i] = slot
                    e.setdefault('fishing_mons', {'encounter_rate': DEF_RATE['fishing_mons']})['mons'] = mons; newkeys.add('fishing_mons')
                for k in ('land_mons', 'water_mons', 'rock_smash_mons', 'fishing_mons'):
                    if k in e and k not in newkeys: dropped.append((e['base_label'], k))
                touched += 1
json.dump(d, open(J, 'w'), indent=2, ensure_ascii=False); open(J, 'a').write('\n')
print('tables written:', touched); print('methods present now but not in plan (left unchanged):', dropped)
