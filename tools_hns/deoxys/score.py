import sys, json; sys.path.insert(0,'.')
import actx
for f in sys.argv[1:]:
    try: ids={tuple(map(int,k.split(','))):v for k,v in json.load(open(f)).items()}
    except Exception: print(f,'missing'); continue
    walk={c for c,v in ids.items() if actx.cls(v) in '.=,'}
    void={c for c,v in ids.items() if actx.cls(v)=='~'}
    def d(c,S):
        x,y=c; return min([max(abs(a-x),abs(b-y)) for (a,b) in S if abs(a-x)<=2 and abs(b-y)<=2]+[9])
    stray=[c for c,v in ids.items() if actx.cls(v)=='#' and v!=0x71 and d(c,walk)>=2 and d(c,void)>=2]
    print(f,'stray',len(stray),'walk',len(walk))
