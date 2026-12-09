#!/usr/bin/env python3
"""Fail if every key item could not be held at once. Counts items in src/data/items.json whose pocket is
POCKET_KEY_ITEMS, minus the 7 retired HM tools (ITEM_LANTERN..ITEM_ASCENDER; the TOOL CASE replaces them and is
itself a key item, so it is already in the count). Compares with BAG_KEYITEMS_COUNT. Run from the repo root:
    python3 tools_hns/check_key_pocket.py"""
import json, re, sys
RETIRED = {'ITEM_LANTERN', 'ITEM_MACHETE', 'ITEM_FLY_WHISTLE', 'ITEM_PUSH_BRACE', 'ITEM_RAFT', 'ITEM_PICKAXE', 'ITEM_ASCENDER'}
d = json.load(open('src/data/items.json'))
keys = [i['itemId'] for i in d['items'] if i['pocket'] == 'POCKET_KEY_ITEMS']
live = [k for k in keys if k not in RETIRED]
size = int(re.search(r'#define\s+BAG_KEYITEMS_COUNT\s+(\d+)', open('include/constants/global.h').read()).group(1))
print('key items %d (%d defined - %d retired tools), pocket %d: %d/%d, headroom %d' % (len(live), len(keys), len(keys) - len(live), size, len(live), size, size - len(live)))
if len(live) > size:
    print('FAIL: %d key items cannot all fit in %d slots' % (len(live), size)); sys.exit(1)
print('OK')
