import sys; sys.path.insert(0,'.')
import actx
rows=[r.ljust(36).replace(' ','~') for r in open('asteroid_mask.txt').read().splitlines()]
print('cw',actx.check2(rows))
dom,bad=actx.domains(rows)
B=set(bad)
print('    '+''.join(str(x%10) for x in range(len(rows[0]))))
for y,r in enumerate(rows):
    print('%2d  '%y+''.join('@' if (x,y) in B else (c if c!='~' else ' ') for x,c in enumerate(r))+'|')
