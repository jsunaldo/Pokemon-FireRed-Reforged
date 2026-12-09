#!/usr/bin/env python3
"""Fail if two different names share a FLAG_EXT_GENERAL(n) or VAR_EXT(n) number.
Aliases that are documented on purpose go in ALLOWED. Run before every v3 release:
    python3 tools_hns/check_ext_ids.py"""
import re, glob, collections, sys
ALLOWED = {('FLAG_EXT_GENERAL', 72)}  # FLAG_TIER_BASE is an alias of FLAG_TIER_KANTO_1_G12
bad = 0
for kind in ('FLAG_EXT_GENERAL', 'VAR_EXT'):
    m = collections.defaultdict(set)
    for f in glob.glob('include/constants/*.h'):
        for name, n in re.findall(r'#define\s+(\w+)\s+' + kind + r'\(\s*(\d+)\s*\)', open(f).read()):
            m[int(n)].add(name)
    lim = {'FLAG_EXT_GENERAL': 2047, 'VAR_EXT': 255}[kind]  # FLAGS_EXT_GENERAL_COUNT 2048; VAR_EXT n = 0..255
    for n, names in sorted(m.items()):
        if n > lim:
            print('OUT OF RANGE %s(%d) > %d: %s' % (kind, n, lim, ', '.join(sorted(names)))); bad += 1
        if len(names) > 1 and (kind, n) not in ALLOWED:
            print('COLLISION %s(%d): %s' % (kind, n, ', '.join(sorted(names)))); bad += 1
print('OK' if not bad else '%d collisions' % bad)
sys.exit(1 if bad else 0)
