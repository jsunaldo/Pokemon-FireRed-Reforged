import sys;sys.path.insert(0,'.');sys.path.insert(0,'raikou_v4')
import ev,ctxdom as C
ids=ev.load(sys.argv[1]); a=int(sys.argv[2]) if len(sys.argv)>2 else 0; b=int(sys.argv[3]) if len(sys.argv)>3 else 48
print('   '+''.join(str(x%10) for x in range(50)))
for y in range(a,b): print(f'{y:2} '+''.join((',' if ids[(x,y)] in C.GREEN else C.cls(ids[(x,y)])) for x in range(50)))
