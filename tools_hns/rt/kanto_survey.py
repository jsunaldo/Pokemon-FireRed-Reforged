import re,json,glob,os,collections
T=open('src/data/trainers.h').read()
P=open('src/data/trainer_parties.h').read()
parties={}
for m in re.finditer(r'static const struct \w+ (sParty_\w+)\[\] = \{(.*?)\n\};',P,re.S):
    parties[m.group(1)]=[int(x) for x in re.findall(r'\.lvl = (\d+)',m.group(2))]
tr={}
for m in re.finditer(r'\[(TRAINER_\w+)\] = \{(.*?)\n    \},',T,re.S):
    b=m.group(2)
    cl=re.search(r'trainerClass = TRAINER_CLASS_(\w+)',b); pa=re.search(r'\((sParty_\w+)\)',b)
    if pa and pa.group(1) in parties: tr[m.group(1)]=(cl.group(1) if cl else '?',parties[pa.group(1)])
lab={}
txt=open('data/scripts/trainers.inc').read()
for m in re.finditer(r'^(\w+)::\n\s*trainerbattle_\w+\s+(TRAINER_\w+)',txt,re.M): lab[m.group(1)]=m.group(2)
for p in glob.glob('data/maps/*/scripts.inc'):
    for m in re.finditer(r'^(\w+)::\n\s*trainerbattle_\w+\s+(TRAINER_\w+)',open(p).read(),re.M): lab[m.group(1)]=m.group(2)
loc=collections.defaultdict(list)
for p in glob.glob('data/maps/*/map.json'):
    d=json.load(open(p))
    for o in d.get('object_events',[]):
        if o.get('script') in lab: loc[d['name']].append(lab[o['script']])
if __name__=='__main__':
    for k in sorted(loc):
        print(k,[(t[8:],max(tr[t][1]) if t in tr else None) for t in loc[k]])
