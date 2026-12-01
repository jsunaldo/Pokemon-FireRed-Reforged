"""diff.py DESIGN IDS.json : class map of the solution; cells whose class differs from the design in lower case
(f = floor where rock was designed, r = rock where floor was designed)."""
import sys, json
import solve as S, actx
rows = S.load(sys.argv[1]); C, deb = S.classes(rows)
ids = {tuple(map(int, k.split(','))): v for k, v in json.load(open(sys.argv[2])).items()}
n = 0
for y in range(len(C)):
    o = ''
    for x in range(len(C[0])):
        c = actx.cls(ids[(x, y)]); d = C[y][x]
        if c == '?': c = '?'
        if c != d and not (d == '~' and c == '~'):
            o += {'.': 'f', '#': 'r'}.get(c, c.lower()); n += 1
        else:
            o += {'~': ' '}.get(c, c)
    print('%2d|%s|' % (y, o))
print('changed', n)
