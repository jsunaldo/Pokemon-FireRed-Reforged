import json,sys,collections
d=json.load(open(sys.argv[1]))
un=set(d['maps_unreached']); print('UNREACHED MAPS',sorted(un))
for w in d['warps']:
    if w['map'] not in un: print('warp',w['map'],w['warp'],(w['x'],w['y']),'->',w['dest'])
c=collections.defaultdict(list)
for o in d['objects']:
    if o['map'] not in un: c[o['map']].append((o['kind'],o['x'],o['y'],o['script'][-22:]))
for k,v in c.items(): print('obj',k,v)
print('HIDDEN',[(h['map'],h['x'],h['y']) for h in d['hidden'] if h['map'] not in un])
print('SIGNS',[(h['map'],h['x'],h['y']) for h in d['signs'] if h['map'] not in un])
