"""Add FLAMETHROWER / THUNDERBOLT / ICE_BEAM tutor bits to src/data/pokemon/tutor_learnsets.h.
Rule: species can learn it if its Gen 3 TM table has the matching TM (TM35 / TM24 / TM13) OR its level-up list has the move."""
import re
NEW = [('MOVE_FLAMETHROWER','TM35_FLAMETHROWER'),('MOVE_THUNDERBOLT','TM24_THUNDERBOLT'),('MOVE_ICE_BEAM','TM13_ICE_BEAM')]
tm = open('src/data/pokemon/tmhm_learnsets.h').read()
tmsp = {}
for m in re.finditer(r'\[(SPECIES_\w+)\]\s*=\s*TMHM_LEARNSET\((.*?)\)\s*,\s*\n', tm, re.S):
    tmsp[m.group(1)] = set(re.findall(r'TMHM\((\w+)\)', m.group(2)))
ptr = open('src/data/pokemon/level_up_learnset_pointers.h').read()
lu = open('src/data/pokemon/level_up_learnsets.h').read()
labels = {}
for m in re.finditer(r'static const u16 (\w+)\[\] = \{(.*?)\};', lu, re.S):
    labels[m.group(1)] = set(re.findall(r'MOVE_\w+', m.group(2)))
lusp = {s: labels.get(l, set()) for s, l in re.findall(r'\[(SPECIES_\w+)\] = (\w+),', ptr)}
sp = open('include/constants/species.h').read()
ids = {n: int(v) for n, v in re.findall(r'#define (SPECIES_\w+)\s+(\d+)\s*$', sp, re.M)}
src = open('src/data/pokemon/tutor_learnsets.h').read()
head, body = src.split('static const u16 sTutorLearnsets[] =\n{\n', 1)
entries = {}
order = []
body = body.rsplit('};', 1)[0]
for chunk in re.split(r'\n\s*\[(?=SPECIES_)', '\n' + body):
    m = re.match(r'(SPECIES_\w+)\]\s*=\s*(.*)', chunk, re.S)
    if not m or m.group(1) == 'SPECIES_NONE': continue
    entries[m.group(1)] = re.findall(r'TUTOR\((\w+)\)', m.group(2)); order.append(m.group(1))
print('existing entries', len(entries))
added = {mv: 0 for mv, _ in NEW}
for name in sorted(set(tmsp) | set(lusp), key=lambda n: ids.get(n, 9999)):
    if name not in ids or ids[name] > 411 or name == 'SPECIES_NONE': continue
    for mv, tmn in NEW:
        if tmn in tmsp.get(name, set()) or mv in lusp.get(name, set()):
            if name not in entries: entries[name] = []; order.append(name)
            if mv not in entries[name]: entries[name].append(mv); added[mv] += 1
print(added)
order = sorted(set(order), key=lambda n: ids[n])
out = head.replace('static const u16 sTutorMoves', 'static const u16 sTutorMoves') + 'static const u32 sTutorLearnsets[] =\n{\n    [SPECIES_NONE] = 0,\n\n'
for n in order:
    mvs = entries[n]
    pre = '    [%s] = ' % n
    pad = ' ' * (len(pre) - 2)
    if not mvs:
        out += pre + '0,\n\n'; continue
    out += pre + 'TUTOR(%s)' % mvs[0]
    for mv in mvs[1:]: out += '\n' + pad + '| TUTOR(%s)' % mv
    out += ',\n\n'
out = out.rstrip('\n') + '\n};\n'
open('src/data/pokemon/tutor_learnsets.h', 'w').write(out)
